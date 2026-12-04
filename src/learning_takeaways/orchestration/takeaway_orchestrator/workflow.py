"""Standalone orchestration while reusing the skill's deterministic core."""
from __future__ import annotations

import json
import threading
import uuid
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from copy import deepcopy
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from learning_takeaways.extraction import extract_qa
from learning_takeaways.extraction import extraction_io
from learning_takeaways.generation import finalize_takeaway as finalizer

from learning_takeaways.extraction.question_links import extract_file
from learning_takeaways.generation.semantic_contract import STAGE_ORDER, stage_schema, stage_prompt, CONCEPT_DEFINITIONS
from learning_takeaways.generation.stage_execution import StageExecution, apply_reviews, SEQUENCE_VERSION
from .config import OrchestratorConfig
from .contracts import FIELDS, GENERATOR_SCHEMA, VERIFIER_SCHEMA, normalize_generated_draft
from .matrix import write_csv
from .prompts import VERIFIER_SYSTEM_PROMPT
from .providers import ModelProvider, provider_from_config


@dataclass(frozen=True)
class RunResult:
    run_id: str
    completed: tuple[int, ...]
    failed: dict[int, str]
    output_root: Path
    state_dir: Path


def _write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def _read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def load_source(path: str | Path, question_numbers: list[int]) -> list[dict[str, Any]]:
    source = Path(path)
    suffix = source.suffix.casefold()
    if suffix in {".html", ".htm", ".mhtml", ".mht"}:
        records = extract_qa.extract_qa(source, question_numbers)
    elif suffix in {".md", ".markdown"}:
        records = extraction_io.parse_markdown(source.read_text(encoding="utf-8"))
    elif suffix == ".json":
        data = _read_json(source)
        records = data if isinstance(data, list) else [data]
    else:
        raise ValueError(f"Unsupported source type: {source.suffix or '<none>'}")
    by_number = {item.get("question_number"): item for item in records if isinstance(item, dict)}
    missing = [number for number in question_numbers if number not in by_number]
    if missing:
        raise ValueError(f"Requested question(s) not found in source: {missing}")
    selected = [deepcopy(by_number[number]) for number in question_numbers]
    for question in selected:
        question["_link_source_path"] = str(source.resolve())
        finalizer.validate_extraction_question(question)
    return selected


def _chunks(values: list[int], size: int) -> Iterable[list[int]]:
    for index in range(0, len(values), size):
        yield values[index:index + size]


class Orchestrator:
    def __init__(self, config: OrchestratorConfig, *, generator: ModelProvider | None = None,
                 verifier: ModelProvider | None = None) -> None:
        config.validate()
        self.config = config
        self.generator = generator or provider_from_config(config.generator)
        self.verifier = verifier or provider_from_config(config.verifier)
        self._manifest_lock = threading.Lock()

    def _generate_and_review(self, source, state_dir, job_range):
        sequence = StageExecution(
            state_dir / "semantic_stages.json", source,
            {"generator":self.config.generator.public_dict(),
             "verifier":self.config.verifier.public_dict(),"job_range":job_range},
            max_attempts=self.config.max_attempts,
        )

        def generate(field, accepted, outcomes, error):
            return self.generator.generate_json(
                system_prompt=stage_prompt(source['question_number'],source,field,accepted,error,
                                           review_outcomes=outcomes),
                payload={"job_range":job_range,"current_field":field},
                schema=stage_schema(GENERATOR_SCHEMA,field),
            )

        def review(field, generated, accepted, outcomes, error):
            partial = {"takeaway":{**accepted,field.split('.')[1]:generated['value']},
                       "evidence":generated['evidence']}
            payload = self._verification_payload(source,partial,field,job_range,error)
            payload['reviewed_values'] = accepted
            payload['prior_review_outcomes'] = outcomes
            return self.verifier.generate_json(
                system_prompt=VERIFIER_SYSTEM_PROMPT + "\n" + CONCEPT_DEFINITIONS,
                payload=payload,schema=VERIFIER_SCHEMA,
            )

        accepted,records,reviews = sequence.run(generate,review,GENERATOR_SCHEMA)
        links,metadata = extract_file(source['_link_source_path'],source['question_number'])
        accepted['links'] = links
        source['links'],source['link_extraction'] = links,metadata
        draft = normalize_generated_draft({"question_number":source['question_number'],
                                          "takeaway":accepted,"evidence":records},source['question_number'])
        draft['link_extraction'] = metadata
        draft['retry_log'] = sequence.output_retry_log
        apply_reviews(draft,reviews,source)
        errors = finalizer.coverage_errors(draft,source)
        if errors: raise ValueError('; '.join(errors))
        return draft

    @staticmethod
    def _verification_payload(source: dict[str, Any], draft: dict[str, Any], field_path: str,
                              job_range: list[int], prior_error: str | None = None) -> dict[str, Any]:
        key = field_path.removeprefix("takeaway.")
        payload: dict[str, Any] = {
            "orchestration_context": {"job_range": job_range, "current_question": source["question_number"]},
            "source": source,
            "accepted_concepts": {key: draft["takeaway"][key] for key in ("agentic_engineering_concepts","cs_concepts") if key in draft["takeaway"]},
            "field_path": field_path,
            "field_value": deepcopy(draft["takeaway"][key]),
            "evidence": [
                {name: deepcopy(item[name]) for name in (
                    "claim_id", "field_path", "claim_type", "claim_text", "quotation", "quotation_source",
                    "recommendation_classification",
                ) if name in item}
                for item in draft["evidence"] if item["field_path"] == field_path
            ],
        }
        if prior_error:
            payload["previous_response_error"] = prior_error
        return payload

    def _process_question(self, run_id: str, source: dict[str, Any], run_dir: Path,
                          job_range: list[int]) -> dict[str, Any]:
        number = source["question_number"]
        state_dir = run_dir / f"question_{number}"
        output_dir = self.config.output_root / f"question_{number}"
        state_dir.mkdir(parents=True, exist_ok=True)
        _write_json(state_dir / "source.json", [source])
        draft = self._generate_and_review(source, state_dir, job_range)
        _write_json(state_dir / "generated_draft.json", draft)
        _write_json(state_dir / "source.json", [source])
        execution_mode = "INDEPENDENT_AGENT"  # Every immediate review completed; otherwise sequence raises.
        _write_json(state_dir / "verified_draft.json", draft)
        final = finalizer.finalize_document(draft, source, execution_mode)
        finalizer.validate_final_document(final, Path(finalizer.__file__).with_name("takeaway_output_schema.json"))
        output_dir.mkdir(parents=True, exist_ok=True)
        evidence_json = output_dir / f"question_{number}_evidence.json"
        takeaways_md = output_dir / f"question_{number}_takeaways.md"
        evidence_md = output_dir / f"question_{number}_evidence.md"
        _write_json(evidence_json, final)
        takeaways_md.write_text(finalizer.render_takeaways_md(final), encoding="utf-8")
        evidence_md.write_text(finalizer.render_evidence_md(final), encoding="utf-8")
        return {
            "run_id": run_id, "question_number": number,
            "execution_sequence": SEQUENCE_VERSION,
            "overall_verification": final["overall_verification"],
            "execution_mode": execution_mode,
            "artifacts": [str(evidence_json), str(takeaways_md), str(evidence_md)],
        }

    def _write_manifest(self, path: Path, manifest: dict[str, Any]) -> None:
        with self._manifest_lock:
            _write_json(path, manifest)

    def run(self, source_path: str | Path, question_numbers: list[int], *, run_id: str | None = None,
            resume_completed: list[int] | None = None) -> RunResult:
        if not question_numbers or len(set(question_numbers)) != len(question_numbers):
            raise ValueError("question_numbers must be a non-empty list of unique integers.")
        run_id = run_id or datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ-") + uuid.uuid4().hex[:8]
        run_dir = self.config.state_root / run_id
        manifest_path = run_dir / "manifest.json"
        records = load_source(source_path, question_numbers)
        by_number = {item["question_number"]: item for item in records}
        completed = set(resume_completed or [])
        failed: dict[int, str] = {}
        manifest = {
            "run_id": run_id, "source": str(Path(source_path).resolve()), "questions": question_numbers,
            "completed": sorted(completed), "failed": {},
            "generator": self.config.generator.public_dict(), "verifier": self.config.verifier.public_dict(),
            "output_root": str(self.config.output_root), "state_root": str(self.config.state_root),
        }
        self._write_manifest(manifest_path, manifest)

        def process_group(group: list[int]) -> list[tuple[int, str | None]]:
            results: list[tuple[int, str | None]] = []
            for number in group:
                if number in completed:
                    continue
                try:
                    result = self._process_question(run_id, by_number[number], run_dir, group)
                    _write_json(run_dir / f"question_{number}" / "result.json", result)
                    results.append((number, None))
                except Exception as exc:
                    results.append((number, str(exc)))
            return results

        pending = [number for number in question_numbers if number not in completed]
        groups = list(_chunks(pending, self.config.group_size))
        with ThreadPoolExecutor(max_workers=min(self.config.max_workers, max(1, len(groups)))) as pool:
            futures = [pool.submit(process_group, group) for group in groups]
            for future in as_completed(futures):
                for number, error in future.result():
                    if error is None:
                        completed.add(number)
                        failed.pop(number, None)
                    else:
                        failed[number] = error
                    manifest["completed"] = sorted(completed)
                    manifest["failed"] = {str(k): v for k, v in sorted(failed.items())}
                    self._write_manifest(manifest_path, manifest)
        self.write_matrices(sorted(completed), run_dir)
        return RunResult(run_id, tuple(sorted(completed)), failed, self.config.output_root, run_dir)

    def write_matrices(self, question_numbers: list[int], run_dir: Path) -> Path | None:
        documents = []
        evidence_paths = []
        for number in question_numbers:
            path = self.config.output_root / f"question_{number}" / f"question_{number}_evidence.json"
            if path.exists():
                evidence_paths.append(path)
                documents.append(_read_json(path))
        if not documents:
            return None
        finalizer.write_execution_matrix(documents, run_dir / "execution_matrix.json")
        matrix_path = self.config.output_root / "execution_matrix.csv"
        write_csv(evidence_paths, matrix_path, expected_count=53 if question_numbers == list(range(1, 54)) else None)
        return matrix_path


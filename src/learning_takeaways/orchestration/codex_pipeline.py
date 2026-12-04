from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.parse
from contextlib import contextmanager
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable

import jsonschema


ROOT = Path(os.environ.get("LEARNING_TAKEAWAYS_PROJECT", str(Path(__file__).resolve().parents[3]))).resolve()
INPUTS = ROOT / "Inputs"
SOURCE_INPUTS = INPUTS / "MD_Questions"
RUNTIME = ROOT / "Runtime"
SKILL = RUNTIME / "Skill"
QUESTION_RANGES = RUNTIME / "Question_ranges"
PILOT_DIR = RUNTIME / "Pilot"
TELEMETRY_DIR = RUNTIME / "Telemetry"
COMPACTION_DIR = RUNTIME / "Compaction_summaries"
TEMP_DIR = RUNTIME / "Temporary"
ASYNC_WORK_DIR = TEMP_DIR / "Async_jobs"
AGGREGATION_WORK_DIR = TEMP_DIR / "Aggregation"
QUARANTINE = RUNTIME / "Quarantine"
OUTPUTS = ROOT / "Outputs"
STATE = ROOT / "State"
LOGS = ROOT / "Logs"
SOURCE = ROOT / "Source"
SETTINGS_PATH = ROOT / "settings.json"
MANIFEST_PATH = STATE / "manifest.json"
PROGRESS_PATH = STATE / "progress.json"
CONTEXT_PATH = STATE / "context_budget.json"
PILOT_RESULTS_PATH = STATE / "pilot_results.json"
JOB_CHECKPOINT_DIR = STATE / "Job_checkpoints"
THREAD_REGISTRY_DIR = STATE / "Thread_registry"
CLEANUP_RECEIPT_DIR = STATE / "cleanup_receipts"
RULES_PATH = INPUTS / "RULES.md"
CHANGELOG_PATH = INPUTS / "RULE_CHANGELOG.md"

SOURCE_DIR = Path.home() / "Downloads" / "MD_Questions"
SKILL_ZIP_SOURCE = Path.home() / "Downloads" / "Learning Skills" / "extract_qa_and_create_lessons_v1.5.0.zip"
SKILL_ZIP_COPY = INPUTS / "extract_qa_and_create_lessons_v1.5.0.zip"
PROMPT_COPY = INPUTS / "PROMPT.md"

QUESTION_HEADING = re.compile(r"^# Question ([1-9][0-9]*)\s*$", re.MULTILINE)
ANY_QUESTION_HEADING = re.compile(r"^# Question\b.*$", re.MULTILINE)
LINK_PATTERN = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
sys.path.insert(0, str(ROOT / 'src'))
sys.path.insert(0, str(SKILL))
from learning_takeaways.generation.semantic_contract import STAGE_ORDER, CONCEPT_DEFINITIONS, stage_schema, stage_prompt
from learning_takeaways.generation.stage_execution import StageExecution, StageUncertainDelivery, apply_reviews, SEQUENCE_VERSION
from learning_takeaways.extraction.question_links import extract_file
FIELDS = STAGE_ORDER
SEMANTIC_TURN_LOCK = TEMP_DIR / "semantic_turn.lock"


class PipelineError(RuntimeError):
    pass


def provider_operation(operation, description):
    """Stop retries when a provider operation has an unknown delivery outcome."""
    try:
        return operation()
    except Exception as exc:
        raise StageUncertainDelivery(f"Unable to confirm {description}: {exc}") from exc


@dataclass(frozen=True)
class QuestionBlock:
    number: int
    text: str
    start_line: int
    end_line: int


def now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def atomic_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    handle, temporary_name = tempfile.mkstemp(prefix=f".{path.name}.", suffix=".tmp", dir=path.parent)
    temporary = Path(temporary_name)
    try:
        with os.fdopen(handle, "w", encoding="utf-8", newline="\n") as stream:
            stream.write(text)
            stream.flush()
            os.fsync(stream.fileno())
        for attempt in range(8):
            try:
                os.replace(temporary, path)
                break
            except PermissionError:
                if attempt == 7:
                    raise
                time.sleep(0.25 * (attempt + 1))
    finally:
        if temporary.exists():
            temporary.unlink()


def atomic_json(path: Path, payload: Any) -> None:
    atomic_text(path, json.dumps(payload, indent=2, ensure_ascii=False) + "\n")


@contextmanager
def semantic_turn_slot() -> Iterable[None]:
    SEMANTIC_TURN_LOCK.parent.mkdir(parents=True, exist_ok=True)
    stream = SEMANTIC_TURN_LOCK.open("a+b")
    if SEMANTIC_TURN_LOCK.stat().st_size == 0:
        stream.write(b"0")
        stream.flush()
    acquired = False
    try:
        if os.name == "nt":
            import msvcrt

            while not acquired:
                stream.seek(0)
                try:
                    msvcrt.locking(stream.fileno(), msvcrt.LK_NBLCK, 1)
                    acquired = True
                except OSError:
                    time.sleep(0.25)
        else:
            import fcntl

            fcntl.flock(stream.fileno(), fcntl.LOCK_EX)
            acquired = True
        yield
    finally:
        if acquired:
            stream.seek(0)
            if os.name == "nt":
                import msvcrt

                msvcrt.locking(stream.fileno(), msvcrt.LK_UNLCK, 1)
            else:
                import fcntl

                fcntl.flock(stream.fileno(), fcntl.LOCK_UN)
        stream.close()


def read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def append_log(category: str, event: str, **fields: Any) -> None:
    LOGS.mkdir(parents=True, exist_ok=True)
    record = {"timestamp": now(), "category": category, "event": event, **fields}
    with (LOGS / f"{category}.jsonl").open("a", encoding="utf-8", newline="\n") as stream:
        stream.write(json.dumps(record, ensure_ascii=False) + "\n")


def settings() -> dict[str, Any]:
    if not SETTINGS_PATH.exists():
        raise PipelineError(f"Missing required settings file: {SETTINGS_PATH}")
    value = read_json(SETTINGS_PATH)
    actual = (
        value.get("default_model"),
        value.get("reasoning", {}).get("mode"),
        value.get("reasoning", {}).get("effort"),
    )
    allowed_efforts = {"low", "medium", "high", "xhigh", "max", "ultra"}
    if actual[0] != "gpt-6.1-terra" or actual[1] != "standard" or actual[2] not in allowed_efforts:
        raise PipelineError(f"Unsupported runtime configuration {actual}; expected gpt-6.1-terra / standard and one of {sorted(allowed_efforts)}")
    return value


def ensure_directories() -> None:
    for path in (
        SOURCE_INPUTS,
        RUNTIME,
        SKILL,
        QUESTION_RANGES,
        PILOT_DIR,
        TELEMETRY_DIR,
        COMPACTION_DIR,
        TEMP_DIR,
        QUARANTINE,
        OUTPUTS,
        STATE,
        LOGS,
        SOURCE,
    ):
        path.mkdir(parents=True, exist_ok=True)


def file_record(original: Path, copied: Path) -> dict[str, Any]:
    stat = copied.stat()
    return {
        "original_path": str(original.resolve()),
        "copied_path": str(copied.resolve()),
        "sha256": sha256(copied),
        "bytes": stat.st_size,
        "modified_utc": datetime.fromtimestamp(stat.st_mtime, timezone.utc).isoformat(timespec="seconds"),
    }


def normalize_exam_name(filename: str) -> str:
    value = urllib.parse.unquote(filename)
    if value.lower().endswith(".md"):
        value = value[:-3]
    value = re.sub(r"_extracted_questions$", "", value, flags=re.IGNORECASE)
    value = re.sub(r"\s+", "_", value)
    value = re.sub(r'[<>:"/\\|?*]', "_", value)
    value = re.sub(r"_+", "_", value).strip(" ._")
    if not value:
        raise PipelineError(f"Source filename normalizes to empty: {filename}")
    return value


def parse_source(path: Path) -> tuple[list[QuestionBlock], list[str]]:
    raw = path.read_text(encoding="utf-8-sig")
    exact = list(QUESTION_HEADING.finditer(raw))
    all_candidates = list(ANY_QUESTION_HEADING.finditer(raw))
    errors: list[str] = []
    if len(exact) != len(all_candidates):
        malformed = [match.group(0) for match in all_candidates if not QUESTION_HEADING.fullmatch(match.group(0))]
        errors.append(f"Ambiguous or malformed question headings: {malformed}")
    if not exact:
        return [], errors + ["No headings matching '# Question <positive integer>'"]
    newline_offsets = [0] + [match.end() for match in re.finditer(r"\n", raw)]

    def line_of(offset: int) -> int:
        import bisect

        return bisect.bisect_right(newline_offsets, offset)

    blocks: list[QuestionBlock] = []
    seen: dict[int, list[int]] = {}
    for index, match in enumerate(exact):
        start = match.start()
        end = exact[index + 1].start() if index + 1 < len(exact) else len(raw)
        text = raw[start:end]
        number = int(match.group(1))
        start_line = line_of(start)
        end_line = line_of(max(start, end - 1))
        blocks.append(QuestionBlock(number, text, start_line, end_line))
        seen.setdefault(number, []).append(start_line)
        required = ["## Correct answer(s)", "## Explanation", "## Links"]
        positions: list[int] = []
        for heading in required:
            matches = list(re.finditer(rf"^{re.escape(heading)}\s*$", text, re.MULTILINE))
            if len(matches) != 1:
                errors.append(f"Question {number} lines {start_line}-{end_line} has {len(matches)} occurrences of {heading}")
                positions.append(-1)
            else:
                positions.append(matches[0].start())
        if any(position < 0 for position in positions):
            continue
        if positions != sorted(positions):
            errors.append(f"Question {number} lines {start_line}-{end_line} has ambiguous section order")
            continue
        heading_end = text.find("\n", match.end() - match.start())
        question_text = text[heading_end + 1 : positions[0]].strip() if heading_end >= 0 else ""
        answer_start = re.search(r"^## Correct answer\(s\)\s*$", text, re.MULTILINE)
        explanation_start = re.search(r"^## Explanation\s*$", text, re.MULTILINE)
        links_start = re.search(r"^## Links\s*$", text, re.MULTILINE)
        assert answer_start and explanation_start and links_start
        answer_text = text[answer_start.end() : explanation_start.start()].strip()
        explanation_text = text[explanation_start.end() : links_start.start()].strip()
        links_text = text[links_start.end() :].strip()
        for label, value in (
            ("question text", question_text),
            ("correct answer(s)", answer_text),
            ("explanation", explanation_text),
            ("links", links_text),
        ):
            if not value:
                errors.append(f"Question {number} lines {start_line}-{end_line} has empty {label}")
    for number, lines in seen.items():
        if len(lines) > 1:
            errors.append(f"Repeated question {number} at lines {', '.join(map(str, lines))}")
    numbers = [block.number for block in blocks]
    if numbers != list(range(1, len(numbers) + 1)):
        errors.append(f"Question numbers must be unique and contiguous from 1; found {numbers}")
    return blocks, errors


def copy_input(source: Path, destination: Path) -> None:
    if destination.exists():
        if sha256(source) != sha256(destination):
            raise PipelineError(f"Input changed at {destination}; preserve and review before replacement")
        return
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source, destination)


def write_rule_files() -> None:
    """The versioned Inputs files are authoritative; never regenerate stale copies."""
    for path in (RULES_PATH, CHANGELOG_PATH):
        if not path.is_file():
            raise PipelineError(f"Missing canonical rule document: {path}")


def setup_project() -> None:
    config = settings()
    ensure_directories()
    if not SKILL_ZIP_SOURCE.exists():
        raise PipelineError(f"Skill ZIP not found: {SKILL_ZIP_SOURCE}")
    copy_input(SKILL_ZIP_SOURCE, SKILL_ZIP_COPY)
    sources = sorted(SOURCE_DIR.glob("*.md"), key=lambda path: path.name.casefold())
    if not sources:
        raise PipelineError(f"No Markdown sources found in {SOURCE_DIR}")
    for source in sources:
        copy_input(source, SOURCE_INPUTS / source.name)
    write_rule_files()

    hash_groups: dict[str, list[Path]] = {}
    for source in sorted(SOURCE_INPUTS.glob("*.md"), key=lambda path: str(path).casefold()):
        hash_groups.setdefault(sha256(source), []).append(source)
    canonical_paths = {paths[0] for paths in hash_groups.values()}
    normalized_used: dict[str, str] = {}
    source_records: list[dict[str, Any]] = []
    repeated: dict[str, list[dict[str, Any]]] = {}
    for copied in sorted(SOURCE_INPUTS.glob("*.md"), key=lambda path: str(path).casefold()):
        original = SOURCE_DIR / copied.name
        digest = sha256(copied)
        canonical = copied in canonical_paths
        blocks, errors = parse_source(copied)
        normalized = normalize_exam_name(copied.name)
        if normalized in normalized_used and normalized_used[normalized] != digest:
            normalized = f"{normalized}_{digest[:8]}"
        normalized_used[normalized] = digest
        duplicate_of = None
        if not canonical:
            duplicate_of = str(hash_groups[digest][0].resolve())
        status = "VALID" if canonical and not errors else ("DUPLICATE" if not canonical else "INVALID")
        record = {
            "source_id": f"src-{digest[:16]}",
            **file_record(original, copied),
            "filename": copied.name,
            "normalized_exam_name": normalized,
            "status": status,
            "duplicate_of": duplicate_of,
            "validation_errors": errors,
            "question_count": len(blocks),
            "line_boundaries": [
                {"question": block.number, "start": block.start_line, "end": block.end_line} for block in blocks
            ],
        }
        source_records.append(record)
        if status == "VALID":
            for block in blocks:
                body = QUESTION_HEADING.sub("", block.text, count=1)
                body_key = hashlib.sha256(re.sub(r"\s+", " ", body).strip().casefold().encode()).hexdigest()
                repeated.setdefault(body_key, []).append(
                    {"source_id": record["source_id"], "exam": normalized, "question": block.number}
                )
        append_log("source_validation", "validated", source_id=record["source_id"], status=status, errors=errors)
    repeated_groups = [group for group in repeated.values() if len(group) > 1]
    previous_manifest = None
    if MANIFEST_PATH.exists():
        previous_manifest = read_json(MANIFEST_PATH)
        historical = SOURCE / "Historical" / f"manifest_before_codex_{now().replace(':', '-')}.json"
        atomic_json(historical, previous_manifest)
    manifest = {
        "schema_version": "2.0.0",
        "created_at": previous_manifest.get("created_at", now()) if isinstance(previous_manifest, dict) else now(),
        "updated_at": now(),
        "project_root": str(ROOT),
        "settings_sha256": sha256(SETTINGS_PATH),
        "skill_zip": file_record(SKILL_ZIP_SOURCE, SKILL_ZIP_COPY),
        "prompt": {"copied_path": str(PROMPT_COPY), "sha256": sha256(PROMPT_COPY), "bytes": PROMPT_COPY.stat().st_size},
        "sources": source_records,
        "repeated_question_content": repeated_groups,
        "ranges": [],
        "pipeline_status": "READY",
        "errors": [],
    }
    atomic_json(MANIFEST_PATH, manifest)
    effective_window = 258400
    hard = math.floor(effective_window * config["context_management"]["hard_max_fraction"]) - 1
    target = math.floor(effective_window * config["context_management"]["planning_target_fraction"])
    atomic_json(
        CONTEXT_PATH,
        {
            "schema_version": "1.0.0",
            "updated_at": now(),
            "model_context_window": effective_window,
            "window_source": "Codex app-server token telemetry probe",
            "hard_ceiling_tokens": hard,
            "planning_target_tokens": target,
            "fixed_overhead_tokens": None,
            "safe_per_question_tokens": None,
            "selected_next_range_size": 2,
            "observations": [],
        },
    )
    atomic_json(PILOT_RESULTS_PATH, {"schema_version": "1.0.0", "updated_at": now(), "ranges": [], "status": "PENDING"})
    update_progress(manifest)
    append_log("setup", "codex_only_setup_complete", model=config["default_model"], effort=config["reasoning"]["effort"])


def valid_sources(manifest: dict[str, Any]) -> list[dict[str, Any]]:
    return [source for source in manifest["sources"] if source["status"] == "VALID"]


def range_name(lower: int, upper: int) -> str:
    return f"Question_{lower:03d}" if lower == upper else f"Question_{lower:03d}_{upper:03d}"


def create_range_record(source: dict[str, Any], lower: int, upper: int, phase: str) -> dict[str, Any]:
    key = f"{source['source_id']}:{lower:03d}:{upper:03d}"
    identifier = "range-" + hashlib.sha256(key.encode()).hexdigest()[:16]
    return {
        "range_id": identifier,
        "source_id": source["source_id"],
        "exam": source["normalized_exam_name"],
        "lower": lower,
        "upper": upper,
        "name": range_name(lower, upper),
        "phase": phase,
        "status": "PLANNED",
        "attempt_count": 0,
        "thread_id": None,
        "questions": {str(number): {"status": "PLANNED", "attempts": 0} for number in range(lower, upper + 1)},
        "artifacts": {},
        "telemetry_path": None,
        "compaction_summary_path": None,
        "compaction_event": None,
        "errors": [],
        "created_at": now(),
        "updated_at": now(),
    }


def completed_questions(manifest: dict[str, Any], source_id: str) -> set[int]:
    result: set[int] = set()
    for item in manifest["ranges"]:
        if item["source_id"] != source_id or item["status"] != "COMPLETED":
            continue
        result.update(range(item["lower"], item["upper"] + 1))
    return result


def retryable_block(item: dict[str, Any]) -> bool:
    if item.get("status") != "BLOCKED":
        return False
    serialized = "\n".join(
        json.dumps(error, ensure_ascii=False) for error in item.get("errors", [])
    )
    return any(
        marker in serialized
        for marker in (
            "usageLimitExceeded",
            "unable to open database file",
            "Timed out waiting for turn",
            "waiting for app-server",
            "Finalization failed",
        )
    )


def next_range(manifest: dict[str, Any]) -> dict[str, Any] | None:
    for item in manifest["ranges"]:
        if item["status"] in {"PLANNED", "RUNNING", "RETRY_PENDING", "VALIDATED_PENDING_COMPACTION"}:
            return item
        if retryable_block(item):
            return item
    sources = valid_sources(manifest)
    if not sources:
        return None
    first = sources[0]
    first_done = completed_questions(manifest, first["source_id"])
    if len(first_done.intersection(range(1, 11))) < min(10, first["question_count"]):
        lower = min(number for number in range(1, min(10, first["question_count"]) + 1) if number not in first_done)
        upper = min(lower + 1, first["question_count"])
        record = create_range_record(first, lower, upper, "PILOT")
        manifest["ranges"].append(record)
        save_manifest(manifest)
        return record
    context = read_json(CONTEXT_PATH)
    range_size = 15
    for source in sources:
        done = completed_questions(manifest, source["source_id"])
        incomplete = [number for number in range(1, source["question_count"] + 1) if number not in done]
        if not incomplete:
            continue
        lower = incomplete[0]
        upper = min(source["question_count"], lower + range_size - 1)
        record = create_range_record(source, lower, upper, "PRODUCTION")
        manifest["ranges"].append(record)
        save_manifest(manifest)
        return record
    return None


def save_manifest(manifest: dict[str, Any]) -> None:
    manifest["updated_at"] = now()
    atomic_json(MANIFEST_PATH, manifest)
    update_progress(manifest)


def update_progress(manifest: dict[str, Any]) -> None:
    ranges = manifest.get("ranges", [])
    counts: dict[str, int] = {}
    for item in ranges:
        counts[item["status"]] = counts.get(item["status"], 0) + 1
    questions_complete = len({
        (item["source_id"], number)
        for item in ranges if item["status"] == "COMPLETED"
        for number in range(item["lower"], item["upper"] + 1)
    })
    atomic_json(
        PROGRESS_PATH,
        {
            "updated_at": now(),
            "pipeline_status": manifest.get("pipeline_status"),
            "range_status_counts": counts,
            "completed_questions": questions_complete,
            "total_valid_questions": sum(source["question_count"] for source in valid_sources(manifest)),
        },
    )


def source_by_id(manifest: dict[str, Any], source_id: str) -> dict[str, Any]:
    for source in manifest["sources"]:
        if source["source_id"] == source_id:
            return source
    raise PipelineError(f"Unknown source id {source_id}")


def prepare_range(manifest: dict[str, Any], item: dict[str, Any]) -> tuple[Path, Path, dict[int, Path]]:
    source = source_by_id(manifest, item["source_id"])
    source_path = Path(source["copied_path"])
    if sha256(source_path) != source["sha256"]:
        raise PipelineError(f"Source hash changed: {source_path}")
    blocks, errors = parse_source(source_path)
    if errors:
        raise PipelineError(f"Source no longer validates: {errors}")
    selected = [block for block in blocks if item["lower"] <= block.number <= item["upper"]]
    expected = item["upper"] - item["lower"] + 1
    if len(selected) != expected:
        raise PipelineError(f"Range slice count {len(selected)} != {expected}")
    range_dir = QUESTION_RANGES / item["exam"]
    range_dir.mkdir(parents=True, exist_ok=True)
    markdown_path = range_dir / f"{item['name']}.md"
    atomic_text(markdown_path, "".join(block.text for block in selected))
    extraction_path = range_dir / f"{item['name']}_extraction.json"
    command = [sys.executable, str(ROOT / "src" / "learning_takeaways" / "extraction" / "extraction_io.py"), str(markdown_path), "--output", str(extraction_path)]
    completed = subprocess.run(command, cwd=SKILL, text=True, capture_output=True)
    if completed.returncode != 0:
        raise PipelineError(f"Extraction conversion failed: {completed.stdout}\n{completed.stderr}")
    payload = read_json(extraction_path)
    records = payload.get("questions", payload) if isinstance(payload, dict) else payload
    if isinstance(records, dict):
        records = [records]
    if not isinstance(records, list) or len(records) != expected:
        raise PipelineError("Unexpected extraction JSON shape or count")
    question_paths: dict[int, Path] = {}
    output_range = OUTPUTS / item["exam"] / "Question_output" / item["name"]
    output_range.mkdir(parents=True, exist_ok=True)
    work_range = ASYNC_WORK_DIR / item["range_id"]
    work_range.mkdir(parents=True, exist_ok=True)
    for record in records:
        number = int(record["question_number"])
        question_dir = output_range / f"Question_{number:03d}"
        question_dir.mkdir(parents=True, exist_ok=True)
        work_dir = work_range / f"Question_{number:03d}"
        work_dir.mkdir(parents=True, exist_ok=True)
        extraction = work_dir / f"Question_{number:03d}_extraction.json"
        record["_link_source_path"] = str(source_path.resolve())
        atomic_json(extraction, record)
        source_markdown = work_dir / f"Question_{number:03d}_source.md"
        atomic_text(source_markdown, next(block.text for block in selected if block.number == number))
        question_paths[number] = extraction
    item["range_input_path"] = str(markdown_path)
    item["range_input_sha256"] = sha256(markdown_path)
    item["range_extraction_path"] = str(extraction_path)
    item["range_extraction_sha256"] = sha256(extraction_path)
    save_manifest(manifest)
    return output_range, work_range, question_paths


def generation_schema() -> dict[str, Any]:
    link = {
        "type": "object",
        "additionalProperties": False,
        "properties": {
            "title": {"type": "string"},
            "url": {"type": "string"},
            "source_sections": {"type": "array", "items": {"type": "string"}},
        },
        "required": ["title", "url", "source_sections"],
    }
    evidence = {
        "type": "object",
        "additionalProperties": False,
        "properties": {
            "claim_id": {"type": "string"},
            "field_path": {"type": "string", "enum": list(FIELDS)},
            "claim_type": {"type": "string", "enum": ["fact", "inference", "recommendation"]},
            "claim_text": {"type": "string"},
            "quotation": {"type": "string"},
            "quotation_source": {
                "type": "string",
                "enum": ["question", "correct_answer", "explanation", "references"],
            },
            "recommendation_classification": {
                "type": ["string", "null"],
                "enum": [
                    "ANTHROPIC_RECOMMENDATION",
                    "DOCUMENTATION_GUIDANCE",
                    "DOCUMENTATION_GUIDANCE_AND_ANTHROPIC_RECOMMENDATION",
                    "DOCUMENTATION_BASED_PRACTICE",
                    "PRACTICAL_GUIDANCE",
                    None,
                ],
            },
        },
        "required": [
            "claim_id",
            "field_path",
            "claim_type",
            "claim_text",
            "quotation",
            "quotation_source",
            "recommendation_classification",
        ],
    }
    return {
        "type": "object",
        "additionalProperties": False,
        "properties": {
            "question_number": {"type": "integer"},
            "takeaway": {
                "type": "object",
                "additionalProperties": False,
                "properties": {
                    "situation": {"type": "string"},
                    "solution": {"type": "string"},
                    "cs_concepts": {"type": "array", "items": {"type": "string"}},
                    "agentic_engineering_concepts": {"type": "array", "items": {"type": "string"}},
                    "recommendations": {"type": "array", "items": {"type": "string"}},
                    "links": {"type": "array", "items": link},
                },
                "required": [
                    "situation",
                    "solution",
                    "cs_concepts",
                    "agentic_engineering_concepts",
                    "recommendations",
                    "links",
                ],
            },
            "evidence": {"type": "array", "items": evidence},
        },
        "required": ["question_number", "takeaway", "evidence"],
    }


def verifier_schema() -> dict[str, Any]:
    return {
        "type": "object",
        "additionalProperties": False,
        "properties": {
            "field_path": {"type": "string", "enum": list(FIELDS)},
            "issues": {"type": "array", "items": {"type": "string"}},
            "claim_results": {
                "type": "array",
                "items": {
                    "type": "object",
                    "additionalProperties": False,
                    "properties": {
                        "claim_id": {"type": "string"},
                        "semantic_status": {"type": "string", "enum": ["EXECUTED", "NOT_EXECUTED"]},
                        "relevance_score": {"type": ["integer", "null"], "minimum": 0, "maximum": 100},
                        "relevance_explanation": {"type": "string"},
                    },
                    "required": ["claim_id", "semantic_status", "relevance_score", "relevance_explanation"],
                },
            },
        },
        "required": ["field_path", "issues", "claim_results"],
    }


def build_draft(model_output: dict[str, Any], number: int) -> dict[str, Any]:
    if model_output.get("question_number") != number:
        raise PipelineError(f"Model returned question {model_output.get('question_number')} for Question {number}")
    evidence: list[dict[str, Any]] = []
    for record in model_output.get("evidence", []):
        value = dict(record)
        if value.get("field_path") == "takeaway.recommendations":
            value["claim_type"] = "recommendation"
        else:
            if value.get("claim_type") == "recommendation":
                value["claim_type"] = "inference"
            value.pop("recommendation_classification", None)
        value["verification"] = {
            "verdict": "NEEDS_HUMAN_REVIEW",
            "score": 0,
            "explanation": "Deterministic finalization has not run.",
        }
        value["verification_details"] = {
            "text_match_verdict": "NOT_EXECUTED",
            "relevance_score": None,
            "relevance_explanation": "Semantic relevance assessment has not run.",
            "semantic_status": "NOT_EXECUTED",
        }
        evidence.append(value)
    field_results: list[dict[str, Any]] = []
    for field in FIELDS:
        result: dict[str, Any] = {
            "field_path": field,
            "verdict": "NEEDS_HUMAN_REVIEW",
            "score": 0,
            "explanation": "Sequential semantic review has not run.",
            "issues": [],
        }
        if field == "takeaway.recommendations":
            result["assessment_status"] = "NOT_ASSESSED"
        field_results.append(result)
    return {
        "schema_version": "3.0.0",
        "link_extraction": model_output["link_extraction"],
        "question_number": number,
        "takeaway": model_output["takeaway"],
        "evidence": evidence,
        "independent_verification": {
            "executed": False,
            "status": "NOT_EXECUTED",
            "field_results": field_results,
            "execution_mode": "NOT_EXECUTED",
        },
        "retry_log": [],
        "overall_verification": {
            "verdict": "NEEDS_HUMAN_REVIEW",
            "score": 0,
            "human_review_required": True,
            "summary": "Deterministic finalization has not run.",
        },
    }


def stage_generation_prompt(number, extraction, field, accepted, error, outcomes, job_lower, job_upper):
    return (f"Asynchronous job scope: Questions {job_lower}-{job_upper}; sequential within job.\n" +
            stage_prompt(number, extraction, field, accepted, error, review_outcomes=outcomes))


def semantic_verifier_prompt(
    number: int,
    extraction: dict[str, Any],
    field: str,
    field_value: Any,
    records: list[dict[str, Any]],
    attempt: int,
    error: str | None,
    job_lower: int,
    job_upper: int,
) -> str:
    correction = f"\nThe previous response was malformed: {error}\nReturn complete corrected JSON." if error else ""
    extra = ""
    if field == "takeaway.recommendations":
        extra = " Check explanation-only provenance, classification and attribution, mandatory/conditional inclusion, duplication, concept preservation, and contradictions."
    return f"""Asynchronous job scope: Questions {job_lower}-{job_upper}. This job processes its questions sequentially. Current question: {number}.

Perform the sequential same-model semantic audit for one field of Question {number}.
{CONCEPT_DEFINITIONS}

Return only JSON matching the supplied output schema. Do not call tools, read files, browse, calculate composite scores, or claim independent verification.{extra}

Review this field immediately after generation, including an empty array. An empty category
is valid when there are genuinely no relevant source concepts; do not force entries or invent evidence.
Check omissions even when there are no claim IDs. Earlier reviewed values and their flags
are context, not permission to change them. Later fields have not yet been generated.
Audit every supplied claim ID exactly once and return no extras. For exact source support, use semantic_status EXECUTED, a 0–100 relevance score, and a specific one-sentence explanation of at most 25 words. Use NOT_EXECUTED with null only when semantic checking genuinely cannot run. A valid low score is not an error. Report material omissions, overstatements, attribution issues, duplication, or contradictions in `issues`; an honestly complete empty field uses `issues: []`.

Field path: {field}
Field value: {json.dumps(field_value, ensure_ascii=False)}
Evidence records: {json.dumps(records, ensure_ascii=False)}
Question extraction: {json.dumps(extraction, ensure_ascii=False)}

Verifier attempt {attempt} of 4.{correction}"""


def expected_question_files(question_dir: Path, number: int) -> list[Path]:
    return [
        question_dir / f"Question_{number:03d}_evidence.json",
        question_dir / f"Question_{number:03d}_takeaways.md",
        question_dir / f"Question_{number:03d}_evidence.md",
    ]


def validate_question(
    question_dir: Path,
    number: int,
    *,
    draft_path: Path | None = None,
    extraction_path: Path | None = None,
    matrix_path: Path | None = None,
) -> list[str]:
    errors: list[str] = []
    expected = expected_question_files(question_dir, number)
    for path in expected:
        if not path.exists() or path.stat().st_size == 0:
            errors.append(f"missing or empty {path.name}")
    if question_dir.exists():
        allowed = {path.name for path in expected}
        extras = sorted(path.name for path in question_dir.iterdir() if path.name not in allowed)
        if extras:
            errors.append(f"unexpected output artifacts: {extras}")
    if errors:
        return errors
    evidence_path = question_dir / f"Question_{number:03d}_evidence.json"
    try:
        evidence = read_json(evidence_path)
        from learning_takeaways.generation.finalize_takeaway import validate_final_document
        validate_final_document(evidence, SKILL / "takeaway_output_schema.json")
        if evidence.get("question_number") != number:
            errors.append("evidence question number mismatch")
        mode = evidence.get("independent_verification", {}).get("execution_mode")
        if mode != "SEQUENTIAL_SAME_MODEL":
            errors.append(f"execution mode is {mode}, expected SEQUENTIAL_SAME_MODEL")
        if evidence.get("overall_verification", {}).get("verdict") == "PASS":
            errors.append("SEQUENTIAL_SAME_MODEL output incorrectly claims PASS")
        for record in evidence.get("evidence", []):
            details = record.get("verification_details", {})
            for key in ("text_match_verdict", "relevance_score", "relevance_explanation", "semantic_status"):
                if key not in details:
                    errors.append(f"claim {record.get('claim_id')} missing verification_details.{key}")
    except Exception as exc:
        errors.append(f"evidence schema validation failed: {exc}")
    if matrix_path is not None:
        try:
            jsonschema.Draft202012Validator(read_json(SKILL / "execution_matrix.schema.json")).validate(
                read_json(matrix_path)
            )
        except Exception as exc:
            errors.append(f"execution matrix schema validation failed: {exc}")
    if draft_path is not None and extraction_path is not None:
        audit = subprocess.run(
            [
                sys.executable,
                str(ROOT / "src" / "learning_takeaways" / "generation" / "finalize_takeaway.py"),
                "audit",
                "--input",
                str(draft_path),
                "--source",
                str(extraction_path),
            ],
            cwd=SKILL,
            text=True,
            capture_output=True,
        )
        if audit.returncode != 0:
            errors.append(f"deterministic post-audit failed: {audit.stdout} {audit.stderr}".strip())
    return errors


def token_snapshot(result: Any) -> dict[str, Any]:
    peaks = {"input_tokens": 0, "output_tokens": 0, "reasoning_tokens": 0, "live_context_tokens": 0}
    window = None
    for message in result.notifications:
        if message.get("method") != "thread/tokenUsage/updated":
            continue
        usage = message.get("params", {}).get("tokenUsage", {})
        window = usage.get("modelContextWindow") or window
        last = usage.get("last", {})
        input_tokens = int(last.get("inputTokens", 0))
        output_tokens = int(last.get("outputTokens", 0))
        reasoning_tokens = int(last.get("reasoningOutputTokens", 0))
        peaks["input_tokens"] = max(peaks["input_tokens"], input_tokens)
        peaks["output_tokens"] = max(peaks["output_tokens"], output_tokens)
        peaks["reasoning_tokens"] = max(peaks["reasoning_tokens"], reasoning_tokens)
        peaks["live_context_tokens"] = max(peaks["live_context_tokens"], input_tokens + output_tokens)
    peaks["model_context_window"] = window
    peaks["final_usage"] = result.token_usage
    return peaks


def all_artifact_hashes(root: Path) -> dict[str, dict[str, Any]]:
    result: dict[str, dict[str, Any]] = {}
    for path in sorted((path for path in root.rglob("*") if path.is_file()), key=lambda path: str(path).casefold()):
        relative = path.relative_to(root).as_posix()
        result[relative] = {"sha256": sha256(path), "bytes": path.stat().st_size, "estimated_tokens": math.ceil(path.stat().st_size / 4)}
    return result


def run_deterministic(command: list[str], *, cwd: Path = SKILL) -> tuple[int, str, str]:
    result = subprocess.run(command, cwd=cwd, text=True, capture_output=True)
    return result.returncode, result.stdout, result.stderr


def json_output(text: str, label: str) -> dict[str, Any]:
    try:
        value = json.loads(text)
    except json.JSONDecodeError as exc:
        raise PipelineError(f"{label} did not return valid JSON: {exc}") from exc
    if not isinstance(value, dict):
        raise PipelineError(f"{label} returned {type(value).__name__}, expected an object")
    return value


def process_semantic_question(
    runtime: Any,
    item: dict[str, Any],
    number: int,
    extraction_path: Path,
    question_dir: Path,
    work_dir: Path,
    job_lower: int,
    job_upper: int,
) -> tuple[list[dict[str, Any]], list[str]]:
    work_dir.mkdir(parents=True, exist_ok=True)
    extraction = read_json(extraction_path)
    config = settings()
    sequence = StageExecution(
        work_dir / f"Question_{number:03d}_stages.json", extraction,
        {"model":getattr(runtime,"model",config["default_model"]),
         "effort":getattr(runtime,"effort",config["reasoning"]["effort"]),
         "reasoning_mode":config["reasoning"]["mode"],
         "job_range":[job_lower,job_upper]}, max_attempts=4,
    )
    runtime_state = sequence.state['runtime']
    telemetry = runtime_state['telemetry']
    thread_ids = runtime_state['thread_ids']
    draft_path = work_dir / f"Question_{number:03d}_draft.json"

    def model_call(field, phase, prompt, schema, timeout):
        thread_id = provider_operation(lambda: runtime.start_thread(read_only=True), "thread start")
        def persist_started_thread():
            register_job_thread(item, job_lower, job_upper, thread_id, f"{phase}:{field}")
            thread_ids.append(thread_id)
            sequence.save()
        provider_operation(persist_started_thread, "started thread checkpoint")
        started = time.monotonic()
        with semantic_turn_slot():
            result = provider_operation(
                lambda: runtime.run_turn(thread_id,prompt,output_schema=schema,timeout=timeout),
                "semantic turn outcome",
            )
        def persist_completed_turn():
            snapshot = token_snapshot(result)
            attempt = 1 + sum(x['field']==field and x['phase']==phase for x in telemetry)
            snapshot.update({"question":number,"phase":phase,"field":field,"attempt":attempt,
                             "thread_id":thread_id,"turn_id":result.turn_id,
                             "duration_seconds":round(time.monotonic()-started,3)})
            telemetry.append(snapshot)
            sequence.save()
        provider_operation(persist_completed_turn, "completed turn checkpoint")
        return json_output(result.final_message,phase)

    def generate(field, accepted, outcomes, error):
        prompt = stage_generation_prompt(number, extraction, field, accepted, error, outcomes, job_lower, job_upper)
        return model_call(field,"generation",prompt,stage_schema(generation_schema(),field),900)

    def review(field, generated, accepted, outcomes, error):
        values = {**accepted,field.split('.')[1]:generated['value']}
        source = {**extraction,
                  "accepted_concepts":{k:values[k] for k in ("agentic_engineering_concepts","cs_concepts") if k in values},
                  "reviewed_values":accepted,"prior_review_outcomes":outcomes}
        prompt = semantic_verifier_prompt(number,source,field,generated['value'],generated['evidence'],
                                          1,error,job_lower,job_upper)
        return model_call(field,"semantic_review",prompt,verifier_schema(),600)

    accepted, records, reviews = sequence.run(generate,review,generation_schema())
    # Last filling stage: all links are owned by code, never by the model.
    source_path = extraction.get("_link_source_path")
    if not source_path:
        raise PipelineError("New generation requires an indexed source path for deterministic links; prepare the range again.")
    links, metadata = extract_file(source_path, number)
    extraction["links"], extraction["link_extraction"] = links, metadata
    atomic_json(extraction_path, extraction)
    accepted["links"] = links
    draft = build_draft({"question_number":number,"takeaway":accepted,"evidence":records,
                         "link_extraction":metadata}, number)
    apply_reviews(draft,reviews,extraction)
    retry_records = sequence.output_retry_log
    draft["retry_log"] = retry_records
    atomic_json(draft_path, draft)
    all_fields_executed = True  # StageExecution blocks before any later field on unavailable review.
    audit_post_path = work_dir / f"Question_{number:03d}_audit_post.json"
    audit_code, audit_stdout, audit_stderr = run_deterministic(
        [
            sys.executable,
            str(ROOT / "src" / "learning_takeaways" / "generation" / "finalize_takeaway.py"),
            "audit",
            "--input",
            str(draft_path),
            "--source",
            str(extraction_path),
        ]
    )
    if audit_code != 0:
        raise PipelineError(f"Post-verification audit failed: {audit_stdout} {audit_stderr}")
    audit_post = json_output(audit_stdout, "post-verification audit")
    atomic_json(audit_post_path, audit_post)
    if not audit_post.get("audit_pass"):
        raise PipelineError(f"Post-verification audit did not pass: {audit_post}")

    execution_mode = "SEQUENTIAL_SAME_MODEL" if all_fields_executed else "NOT_EXECUTED"
    evidence_path = question_dir / f"Question_{number:03d}_evidence.json"
    takeaways_path = question_dir / f"Question_{number:03d}_takeaways.md"
    evidence_md_path = question_dir / f"Question_{number:03d}_evidence.md"
    matrix_path = work_dir / "execution_matrix.json"
    finalize_code, finalize_stdout, finalize_stderr = run_deterministic(
        [
            sys.executable,
            str(ROOT / "src" / "learning_takeaways" / "generation" / "finalize_takeaway.py"),
            "finalize",
            "--input",
            str(draft_path),
            "--source",
            str(extraction_path),
            "--output",
            str(evidence_path),
            "--takeaways-md",
            str(takeaways_path),
            "--evidence-md",
            str(evidence_md_path),
            "--matrix",
            str(matrix_path),
            "--execution-mode",
            execution_mode,
        ]
    )
    if finalize_code != 0:
        raise PipelineError(f"Finalization failed: {finalize_stdout} {finalize_stderr}")
    validation_errors = validate_question(
        question_dir,
        number,
        draft_path=draft_path,
        extraction_path=extraction_path,
        matrix_path=matrix_path,
    )
    validation = {
        "question_number": number,
        "stage_validation": "PASS",
        "audit_post_exit_code": audit_code,
        "finalize_exit_code": finalize_code,
        "execution_mode": execution_mode,
        "schema_validation": "PASS" if not validation_errors else "FAIL",
        "errors": validation_errors,
    }
    atomic_json(work_dir / f"Question_{number:03d}_validation.json", validation)
    atomic_json(
        work_dir / f"Question_{number:03d}_retry_log.json",
        {"question_number": number, "attempts": retry_records, "retry_count": len(retry_records)},
    )
    evidence = read_json(evidence_path)
    atomic_text(
        work_dir / f"Question_{number:03d}_report.md",
        f"""# Question {number} execution report

- Execution mode: `{execution_mode}`
- Overall verdict: `{evidence['overall_verification']['verdict']}`
- Semantic malformed/incomplete retries: `{len(retry_records)}`
- Deterministic audit: `PASS`
- Schema validation: `{'PASS' if not validation_errors else 'FAIL'}`
""",
    )
    if validation_errors:
        raise PipelineError(f"Question {number} finalized validation failed: {validation_errors}")
    return telemetry, thread_ids


def preflight(item: dict[str, Any]) -> None:
    context = read_json(CONTEXT_PATH)
    if item["phase"] == "PILOT" or context.get("safe_per_question_tokens") is None:
        projected = context["planning_target_tokens"] - 1
    else:
        questions_in_job = min(3, item["upper"] - item["lower"] + 1)
        projected = int(
            context["fixed_overhead_tokens"]
            + questions_in_job * context["safe_per_question_tokens"]
        )
    item["projected_job_peak_tokens"] = projected
    if projected >= context["hard_ceiling_tokens"]:
        raise PipelineError(
            f"Per-job preflight projection {projected} is not below hard ceiling "
            f"{context['hard_ceiling_tokens']}"
        )


def compact_range_control(runtime: Any, item: dict[str, Any]) -> dict[str, Any]:
    thread_id = runtime.start_thread(read_only=True)
    control_prompt = (
        "A validated range summary has been durably saved. Do not call tools or inspect files. "
        f"Acknowledge range {item['exam']}/{item['name']} with exactly RANGE_STATE_SAVED."
    )
    turn = runtime.run_turn(thread_id, control_prompt, timeout=180)
    if turn.final_message.strip() != "RANGE_STATE_SAVED":
        raise PipelineError(f"Range control thread returned unexpected acknowledgement: {turn.final_message!r}")
    started = time.monotonic()
    messages = runtime.compact(thread_id, timeout=180)
    completed = [
        message
        for message in messages
        if message.get("method") == "item/completed"
        and message.get("params", {}).get("item", {}).get("type") == "contextCompaction"
    ]
    if not completed:
        raise PipelineError("Range control thread emitted no completed contextCompaction item")
    event = completed[-1]
    return {
        "observed_at": now(),
        "duration_seconds": round(time.monotonic() - started, 3),
        "backend": "codex_app_server_thread_compact_start",
        "sdk_equivalent": "openai_codex.Thread.compact()",
        "slash_command_equivalent": "/compact",
        "thread_id": thread_id,
        "turn_id": event.get("params", {}).get("turnId"),
        "item_id": event.get("params", {}).get("item", {}).get("id"),
        "method": event.get("method"),
        "item_type": "contextCompaction",
        "control_turn_token_usage": turn.token_usage,
    }


def _run_range_legacy(manifest: dict[str, Any], item: dict[str, Any]) -> None:
    config = settings()
    if item["status"] == "VALIDATED_PENDING_COMPACTION":
        sys.path.insert(0, str(SOURCE.resolve()))
        from learning_takeaways.adapters.codex.appserver import CodexAppServer

        with CodexAppServer(
            cwd=ROOT,
            model=config["default_model"],
            effort=config["reasoning"]["effort"],
            sandbox="read-only",
        ) as runtime:
            item["compaction_event"] = compact_range_control(runtime, item)
        item["status"] = "COMPLETED"
        item["updated_at"] = now()
        save_manifest(manifest)
        update_budget(manifest, item)
        append_log(
            "ranges",
            "range_completed_after_compaction_resume",
            range_id=item["range_id"],
            compaction=item["compaction_event"],
        )
        return
    preflight(item)
    output_range, question_paths = prepare_range(manifest, item)
    item["status"] = "RUNNING"
    item["attempt_count"] += 1
    item["updated_at"] = now()
    manifest["pipeline_status"] = "RUNNING"
    save_manifest(manifest)
    sys.path.insert(0, str(SOURCE.resolve()))
    from learning_takeaways.adapters.codex.appserver import CodexAppServer

    range_start = time.monotonic()
    question_telemetry: list[dict[str, Any]] = []
    semantic_thread_ids: list[str] = []
    with CodexAppServer(
        cwd=ROOT,
        model=config["default_model"],
        effort=config["reasoning"]["effort"],
        sandbox="read-only",
    ) as runtime:
        for number in range(item["lower"], item["upper"] + 1):
            question_dir = output_range / f"Question_{number:03d}"
            try:
                turns, thread_ids = process_semantic_question(
                    runtime,
                    item,
                    number,
                    question_paths[number],
                    question_dir,
                )
                semantic_thread_ids.extend(thread_ids)
                validation_errors = validate_question(question_dir, number)
            except Exception as exc:
                turns = []
                validation_errors = [f"{type(exc).__name__}: {exc}"]
            if validation_errors:
                item["questions"][str(number)]["status"] = "BLOCKED"
                item["status"] = "BLOCKED"
                item["errors"].append({"timestamp": now(), "question": number, "errors": validation_errors})
                manifest["pipeline_status"] = "BLOCKED"
                save_manifest(manifest)
                raise PipelineError(f"Question {number} could not be finalized: {validation_errors}")
            item["questions"][str(number)]["status"] = "COMPLETED"
            item["questions"][str(number)]["attempts"] = max(
                (int(turn.get("attempt", 1)) for turn in turns),
                default=1,
            )
            question_summary = {
                "question": number,
                "turns": turns,
                "live_context_tokens": max(turn["live_context_tokens"] for turn in turns),
                "input_tokens": min(turn["input_tokens"] for turn in turns),
                "model_context_window": next(
                    (turn["model_context_window"] for turn in reversed(turns) if turn["model_context_window"]),
                    None,
                ),
                "duration_seconds": round(sum(float(turn["duration_seconds"]) for turn in turns), 3),
            }
            question_telemetry.append(question_summary)
            append_log(
                "semantic_attempts",
                "question_completed",
                range_id=item["range_id"],
                question=number,
                turn_count=len(turns),
                validation_errors=[],
            )
            save_manifest(manifest)
        item["thread_id"] = semantic_thread_ids[0] if semantic_thread_ids else None
        item["semantic_thread_ids"] = semantic_thread_ids
        observed_peak = max(entry["live_context_tokens"] for entry in question_telemetry)
        window_values = [entry["model_context_window"] for entry in question_telemetry if entry["model_context_window"]]
        effective_window = window_values[-1] if window_values else read_json(CONTEXT_PATH)["model_context_window"]
        if observed_peak >= math.floor(effective_window * 0.5):
            item["status"] = "BUDGET_VIOLATION"
            manifest["pipeline_status"] = "BLOCKED"
            item["errors"].append({"timestamp": now(), "budget_violation_peak": observed_peak})
            save_manifest(manifest)
            raise PipelineError(f"Observed live context {observed_peak} reached the 50% ceiling")
        artifacts = all_artifact_hashes(output_range)
        telemetry = {
            "schema_version": "1.0.0",
            "range_id": item["range_id"],
            "range": item["name"],
            "model": config["default_model"],
            "reasoning_mode": config["reasoning"]["mode"],
            "reasoning_effort": config["reasoning"]["effort"],
            "service_tier": "default",
            "model_context_window": effective_window,
            "context_before_range_tokens": question_telemetry[0]["input_tokens"],
            "observed_peak_live_context_tokens": observed_peak,
            "observed_peak_fraction": observed_peak / effective_window,
            "questions": question_telemetry,
            "duration_seconds_before_compaction": round(time.monotonic() - range_start, 3),
            "artifacts": artifacts,
            "artifact_count": len(artifacts),
            "artifact_bytes": sum(value["bytes"] for value in artifacts.values()),
            "estimated_artifact_tokens": sum(value["estimated_tokens"] for value in artifacts.values()),
        }
        telemetry_path = TELEMETRY_DIR / f"{item['exam']}__{item['name']}.json"
        atomic_json(telemetry_path, telemetry)
        item["telemetry_path"] = str(telemetry_path)
        item["artifacts"] = artifacts
        item["status"] = "VALIDATED_PENDING_COMPACTION"
        save_manifest(manifest)
        summary_path = COMPACTION_DIR / f"{item['exam']}__{item['name']}.md"
        next_question = item["upper"] + 1
        summary = f"""# Resumable range summary

- Source SHA-256: `{source_by_id(manifest, item['source_id'])['sha256']}`
- Range: `{item['name']}` ({item['lower']}–{item['upper']})
- Output: `{output_range}`
- Validation: all questions and schemas validated
- Model: `{config['default_model']}`
- Reasoning: `{config['reasoning']['mode']}` / `{config['reasoning']['effort']}`
- Peak live context: `{observed_peak}` / `{effective_window}` tokens
- Telemetry: `{telemetry_path}`
- Unresolved issues: none
- Exact next question in this exam: `{next_question if next_question <= source_by_id(manifest, item['source_id'])['question_count'] else 'exam complete'}`
"""
        atomic_text(summary_path, summary)
        item["compaction_summary_path"] = str(summary_path)
        save_manifest(manifest)
        item["compaction_event"] = compact_range_control(runtime, item)
    item["status"] = "COMPLETED"
    item["updated_at"] = now()
    save_manifest(manifest)
    update_budget(manifest, item)
    append_log("ranges", "range_completed", range_id=item["range_id"], range=item["name"], compaction=item["compaction_event"])


def partition_async_jobs(lower: int, upper: int, *, job_size: int = 3) -> list[tuple[int, int]]:
    if lower < 1 or upper < lower or job_size < 1:
        raise PipelineError(f"Invalid asynchronous job bounds: {lower}-{upper}, size={job_size}")
    jobs = [
        (start, min(start + job_size - 1, upper))
        for start in range(lower, upper + 1, job_size)
    ]
    if upper - lower + 1 <= 15 and len(jobs) > 5:
        raise PipelineError(f"A 15-question batch produced more than five jobs: {jobs}")
    return jobs


def checkpoint_path(item: dict[str, Any], lower: int, upper: int) -> Path:
    return JOB_CHECKPOINT_DIR / f"{item['range_id']}__Question_{lower:03d}_{upper:03d}.json"


def thread_registry_path(item: dict[str, Any], lower: int, upper: int) -> Path:
    return THREAD_REGISTRY_DIR / f"{item['range_id']}__Question_{lower:03d}_{upper:03d}.json"


def register_job_thread(
    item: dict[str, Any],
    lower: int,
    upper: int,
    thread_id: str,
    kind: str,
    *,
    ephemeral: bool = True,
) -> None:
    path = thread_registry_path(item, lower, upper)
    payload = read_json(path) if path.exists() else {
        "schema_version": "1.0.0",
        "range_id": item["range_id"],
        "job_lower": lower,
        "job_upper": upper,
        "threads": [],
    }
    if not any(record["thread_id"] == thread_id for record in payload["threads"]):
        payload["threads"].append(
            {
                "thread_id": thread_id,
                "kind": kind,
                "ephemeral": ephemeral,
                "registered_at": now(),
            }
        )
    payload["updated_at"] = now()
    atomic_json(path, payload)


def cleanup_completed_job(
    item: dict[str, Any],
    output_range: Path,
    work_range: Path,
    lower: int,
    upper: int,
    result: dict[str, Any],
) -> dict[str, Any]:
    from learning_takeaways.hooks.cleanup import (
        cleanup_job_workspace,
        prune_question_output,
        write_cleanup_receipt,
    )

    removed: list[str] = []
    for number in range(lower, upper + 1):
        removed.extend(
            prune_question_output(
                output_range / f"Question_{number:03d}",
                number,
                OUTPUTS,
            )
        )
    removed.extend(cleanup_job_workspace(work_range, lower, upper, TEMP_DIR))
    registry = thread_registry_path(item, lower, upper)
    registered = read_json(registry).get("threads", []) if registry.exists() else []
    ephemeral_ids = [record["thread_id"] for record in registered if record.get("ephemeral")]
    receipt_path = CLEANUP_RECEIPT_DIR / f"{item['range_id']}__Question_{lower:03d}_{upper:03d}.json"
    receipt = write_cleanup_receipt(
        receipt_path,
        range_id=item["range_id"],
        lower=lower,
        upper=upper,
        removed_paths=removed,
        deleted_thread_ids=[],
        ephemeral_thread_ids=ephemeral_ids,
    )
    result["cleanup"] = {"status": "CLEANED", "receipt_path": str(receipt_path)}
    result["updated_at"] = now()
    atomic_json(checkpoint_path(item, lower, upper), result)
    return result


def compact_job_control(runtime: Any, item: dict[str, Any], lower: int, upper: int) -> dict[str, Any]:
    thread_id = runtime.start_thread(read_only=True)
    register_job_thread(item, lower, upper, thread_id, "compaction_control")
    prompt = (
        "A validated asynchronous job checkpoint has been durably saved. Do not call tools or "
        f"inspect files. Acknowledge {item['exam']}/Questions {lower}-{upper} with exactly "
        "JOB_STATE_SAVED."
    )
    with semantic_turn_slot():
        turn = runtime.run_turn(thread_id, prompt, timeout=180)
        if turn.final_message.strip() != "JOB_STATE_SAVED":
            raise PipelineError(f"Job control thread returned unexpected acknowledgement: {turn.final_message!r}")
        started = time.monotonic()
        messages = runtime.compact(thread_id, timeout=180)
    completed = [
        message
        for message in messages
        if message.get("method") == "item/completed"
        and message.get("params", {}).get("item", {}).get("type") == "contextCompaction"
    ]
    if not completed:
        raise PipelineError("Job control thread emitted no completed contextCompaction item")
    event = completed[-1]
    return {
        "observed_at": now(),
        "job_lower": lower,
        "job_upper": upper,
        "duration_seconds": round(time.monotonic() - started, 3),
        "backend": "codex_app_server_thread_compact_start",
        "sdk_equivalent": "openai_codex.Thread.compact()",
        "slash_command_equivalent": "/compact",
        "thread_id": thread_id,
        "turn_id": event.get("params", {}).get("turnId"),
        "item_id": event.get("params", {}).get("item", {}).get("id"),
        "method": event.get("method"),
        "item_type": "contextCompaction",
        "control_turn_token_usage": turn.token_usage,
    }


def rebuild_exam_matrix(exam: str, *, expected_count: int | None = None) -> list[dict[str, Any]]:
    from learning_takeaways.reporting.legacy_matrix import write_matrix

    exam_root = OUTPUTS / exam
    evidence_files = sorted(
        exam_root.glob("Question_output/*/Question_*/Question_*_evidence.json"),
        key=lambda path: str(path).casefold(),
    )
    if not evidence_files:
        return []
    return write_matrix(
        evidence_files,
        exam_root / "execution_matrix.csv",
        expected_count=expected_count,
    )


def _checkpoint_outputs_valid(output_range: Path, numbers: Iterable[int]) -> bool:
    return all(
        not validate_question(output_range / f"Question_{number:03d}", number)
        for number in numbers
    )


def run_async_job_sync(
    item: dict[str, Any],
    output_range: Path,
    work_range: Path,
    question_paths: dict[int, Path],
    lower: int,
    upper: int,
    config: dict[str, Any],
) -> dict[str, Any]:
    checkpoint = checkpoint_path(item, lower, upper)
    numbers = list(range(lower, upper + 1))
    existing = read_json(checkpoint) if checkpoint.exists() else {}
    existing_completed = {int(number) for number in existing.get("completed_questions", [])}
    manifest_completed = {
        number
        for number in numbers
        if item.get("questions", {}).get(str(number), {}).get("status") == "COMPLETED"
    }
    completed = {
        number
        for number in numbers
        if number in existing_completed.union(manifest_completed)
        and not validate_question(output_range / f"Question_{number:03d}", number)
    }
    if set(numbers) == completed and existing.get("status") == "COMPLETED":
        return existing

    result: dict[str, Any] = {
        "schema_version": "1.0.0",
        "range_id": item["range_id"],
        "exam": item["exam"],
        "job_lower": lower,
        "job_upper": upper,
        "status": "RUNNING",
        "completed_questions": sorted(completed),
        "questions": existing.get("questions", {}),
        "semantic_thread_ids": existing.get("semantic_thread_ids", []),
        "compaction_event": existing.get("compaction_event"),
        "errors": existing.get("errors", []),
        "updated_at": now(),
    }
    atomic_json(checkpoint, result)
    compaction_type = (result.get("compaction_event") or {}).get("item_type")
    needs_compaction_retry = bool(result["semantic_thread_ids"]) and compaction_type != "contextCompaction"
    if set(numbers) == completed and not needs_compaction_retry:
        result["status"] = "COMPLETED"
        result["compaction_event"] = result.get("compaction_event") or {
            "item_type": "validated_output_reuse",
            "job_lower": lower,
            "job_upper": upper,
            "observed_at": now(),
            "detail": "All question outputs validated and were reused without a model call.",
        }
        result["updated_at"] = now()
        atomic_json(checkpoint, result)
        return result
    sys.path.insert(0, str(SOURCE.resolve()))
    from learning_takeaways.adapters.codex.appserver import CodexAppServer

    executed_any = False
    try:
        with CodexAppServer(
            cwd=ROOT,
            model=config["default_model"],
            effort=config["reasoning"]["effort"],
            sandbox="read-only",
        ) as runtime:
            for number in numbers:
                if number in completed:
                    continue
                executed_any = True
                question_dir = output_range / f"Question_{number:03d}"
                work_dir = work_range / f"Question_{number:03d}"
                turns, thread_ids = process_semantic_question(
                    runtime,
                    item,
                    number,
                    question_paths[number],
                    question_dir,
                    work_dir,
                    lower,
                    upper,
                )
                validation_errors = validate_question(question_dir, number)
                if validation_errors:
                    raise PipelineError(f"Question {number} validation failed: {validation_errors}")
                result["semantic_thread_ids"].extend(thread_ids)
                result["questions"][str(number)] = {
                    "status": "COMPLETED",
                    "execution_sequence": SEQUENCE_VERSION,
                    "turns": turns,
                    "attempts": max((int(turn.get("attempt", 1)) for turn in turns), default=1),
                    "live_context_tokens": max(
                        (int(turn.get("live_context_tokens", 0)) for turn in turns), default=0
                    ),
                    "model_context_window": next(
                        (
                            turn.get("model_context_window")
                            for turn in reversed(turns)
                            if turn.get("model_context_window")
                        ),
                        None,
                    ),
                    "duration_seconds": round(
                        sum(float(turn.get("duration_seconds", 0)) for turn in turns), 3
                    ),
                }
                completed.add(number)
                result["completed_questions"] = sorted(completed)
                result["updated_at"] = now()
                atomic_json(checkpoint, result)
            if executed_any or not result.get("compaction_event"):
                result["compaction_event"] = compact_job_control(runtime, item, lower, upper)
        result["status"] = "COMPLETED"
    except Exception as exc:
        result["status"] = "BLOCKED"
        result["errors"].append({"timestamp": now(), "error": f"{type(exc).__name__}: {exc}"})
    result["updated_at"] = now()
    atomic_json(checkpoint, result)
    return result


def run_async_jobs(
    item: dict[str, Any],
    output_range: Path,
    work_range: Path,
    question_paths: dict[int, Path],
    jobs: list[tuple[int, int]],
    config: dict[str, Any],
) -> list[dict[str, Any]]:
    del output_range, work_range, question_paths, config
    processes: list[tuple[int, int, subprocess.Popen[str], Any, Path]] = []
    for lower, upper in jobs:
        log_path = ASYNC_WORK_DIR / item["range_id"] / f"Job_{lower:03d}_{upper:03d}.log"
        log_path.parent.mkdir(parents=True, exist_ok=True)
        stream = log_path.open("w", encoding="utf-8", newline="\n")
        process = subprocess.Popen(
            [
                sys.executable,
                str(Path(__file__).resolve()),
                "run-job",
                "--range-id",
                item["range_id"],
                "--lower",
                str(lower),
                "--upper",
                str(upper),
            ],
            cwd=ROOT,
            stdout=stream,
            stderr=subprocess.STDOUT,
            text=True,
        )
        processes.append((lower, upper, process, stream, log_path))

    results: list[dict[str, Any]] = []
    try:
        for lower, upper, process, stream, log_path in processes:
            return_code = process.wait()
            stream.close()
            checkpoint = checkpoint_path(item, lower, upper)
            if checkpoint.exists():
                result = read_json(checkpoint)
            else:
                log_text = log_path.read_text(encoding="utf-8", errors="replace") if log_path.exists() else ""
                result = {
                    "range_id": item["range_id"],
                    "job_lower": lower,
                    "job_upper": upper,
                    "status": "BLOCKED",
                    "completed_questions": [],
                    "questions": {},
                    "semantic_thread_ids": [],
                    "compaction_event": None,
                    "errors": [
                        {
                            "timestamp": now(),
                            "error": f"Worker exited {return_code} before checkpoint: {log_text[-2000:]}",
                        }
                    ],
                }
            if result.get("status") == "COMPLETED":
                try:
                    result = cleanup_completed_job(
                        item,
                        OUTPUTS / item["exam"] / "Question_output" / item["name"],
                        ASYNC_WORK_DIR / item["range_id"],
                        lower,
                        upper,
                        result,
                    )
                except Exception as exc:
                    result["status"] = "CLEANUP_PENDING"
                    result.setdefault("errors", []).append(
                        {
                            "timestamp": now(),
                            "error": f"CleanupError: {type(exc).__name__}: {exc}",
                        }
                    )
                    result["updated_at"] = now()
                    atomic_json(checkpoint_path(item, lower, upper), result)
            results.append(result)
    finally:
        for _, _, process, stream, _ in processes:
            if process.poll() is None:
                process.terminate()
            if not stream.closed:
                stream.close()
    return results


def run_job_command(range_id: str, lower: int, upper: int) -> dict[str, Any]:
    manifest = read_json(MANIFEST_PATH)
    item = next(
        (candidate for candidate in manifest["ranges"] if candidate["range_id"] == range_id),
        None,
    )
    if item is None:
        raise PipelineError(f"Unknown range id {range_id}")
    if (lower, upper) not in partition_async_jobs(item["lower"], item["upper"]):
        raise PipelineError(f"Job {lower}-{upper} is not part of range {item['name']}")
    output_range = OUTPUTS / item["exam"] / "Question_output" / item["name"]
    work_range = ASYNC_WORK_DIR / item["range_id"]
    question_paths = {
        number: work_range / f"Question_{number:03d}" / f"Question_{number:03d}_extraction.json"
        for number in range(item["lower"], item["upper"] + 1)
    }
    return run_async_job_sync(
        item,
        output_range,
        work_range,
        question_paths,
        lower,
        upper,
        settings(),
    )


def run_range(manifest: dict[str, Any], item: dict[str, Any]) -> None:
    preflight(item)
    config = settings()
    output_range, work_range, question_paths = prepare_range(manifest, item)
    jobs = partition_async_jobs(item["lower"], item["upper"])
    item["async_jobs"] = [
        {"lower": lower, "upper": upper, "status": "PLANNED"} for lower, upper in jobs
    ]
    item["status"] = "RUNNING"
    item["attempt_count"] += 1
    item["updated_at"] = now()
    manifest["pipeline_status"] = "RUNNING"
    save_manifest(manifest)

    started = time.monotonic()
    results = run_async_jobs(item, output_range, work_range, question_paths, jobs, config)
    result_by_bounds = {(result["job_lower"], result["job_upper"]): result for result in results}
    for job in item["async_jobs"]:
        result = result_by_bounds[(job["lower"], job["upper"])]
        job["status"] = result["status"]
        job["checkpoint_path"] = str(checkpoint_path(item, job["lower"], job["upper"]))
        for number in range(job["lower"], job["upper"] + 1):
            question = result.get("questions", {}).get(str(number), {})
            if number in result.get("completed_questions", []):
                item["questions"][str(number)]["status"] = "COMPLETED"
                item["questions"][str(number)]["attempts"] = int(question.get("attempts", 1))
            elif result["status"] == "BLOCKED":
                item["questions"][str(number)]["status"] = "BLOCKED"
        if result["status"] != "COMPLETED" and result.get("errors"):
            item["errors"].extend(
                {
                    "timestamp": error.get("timestamp", now()),
                    "job": f"{job['lower']}-{job['upper']}",
                    "errors": [error.get("error", str(error))],
                }
                for error in result["errors"][-1:]
            )

    rebuild_exam_matrix(item["exam"])
    blocked = [result for result in results if result["status"] != "COMPLETED"]
    if blocked:
        item["status"] = "BLOCKED"
        manifest["pipeline_status"] = "BLOCKED"
        item["updated_at"] = now()
        save_manifest(manifest)
        bounds = [f"{result['job_lower']}-{result['job_upper']}" for result in blocked]
        raise PipelineError(f"Asynchronous jobs blocked: {bounds}; completed checkpoints were preserved")

    questions = [
        value
        for result in results
        for value in result.get("questions", {}).values()
        if value.get("turns")
    ]
    all_turns = [turn for question in questions for turn in question["turns"]]
    context = read_json(CONTEXT_PATH)
    effective_window = next(
        (int(turn["model_context_window"]) for turn in reversed(all_turns) if turn.get("model_context_window")),
        int(context["model_context_window"]),
    )
    job_peaks = {
        f"{result['job_lower']}-{result['job_upper']}": max(
            (
                int(question.get("live_context_tokens", 0))
                for question in result.get("questions", {}).values()
            ),
            default=0,
        )
        for result in results
    }
    observed_peak = max(job_peaks.values(), default=0)
    if observed_peak >= math.floor(effective_window * 0.5):
        item["status"] = "BUDGET_VIOLATION"
        manifest["pipeline_status"] = "BLOCKED"
        item["errors"].append({"timestamp": now(), "budget_violation_peak": observed_peak})
        save_manifest(manifest)
        raise PipelineError(f"Observed per-job live context {observed_peak} reached the 50% ceiling")

    artifacts = all_artifact_hashes(output_range)
    telemetry = {
        "schema_version": "2.0.0",
        "range_id": item["range_id"],
        "range": item["name"],
        "execution": "FIVE_ASYNC_JOBS_MAX_THREE_QUESTIONS_SEQUENTIAL_WITHIN_JOB",
        "model": config["default_model"],
        "reasoning_mode": config["reasoning"]["mode"],
        "reasoning_effort": config["reasoning"]["effort"],
        "service_tier": "default",
        "model_context_window": effective_window,
        "context_before_range_tokens": min(
            (int(turn.get("input_tokens", 0)) for turn in all_turns), default=0
        ),
        "observed_peak_live_context_tokens": observed_peak,
        "observed_peak_fraction": observed_peak / effective_window,
        "job_peaks": job_peaks,
        "jobs": results,
        "questions": questions,
        "duration_seconds_before_compaction": round(time.monotonic() - started, 3),
        "artifacts": artifacts,
        "artifact_count": len(artifacts),
        "artifact_bytes": sum(value["bytes"] for value in artifacts.values()),
        "estimated_artifact_tokens": sum(value["estimated_tokens"] for value in artifacts.values()),
    }
    telemetry_path = TELEMETRY_DIR / f"{item['exam']}__{item['name']}.json"
    atomic_json(telemetry_path, telemetry)
    summary_path = COMPACTION_DIR / f"{item['exam']}__{item['name']}.md"
    atomic_text(
        summary_path,
        "\n".join(
            [
                "# Resumable asynchronous batch summary",
                "",
                f"- Range: `{item['name']}` ({item['lower']}–{item['upper']})",
                f"- Jobs: `{', '.join(f'{lower}-{upper}' for lower, upper in jobs)}`",
                "- Execution: concurrent across jobs; sequential inside each job",
                f"- Peak live context in any job: `{observed_peak}` / `{effective_window}` tokens",
                f"- Output matrix: `{OUTPUTS / item['exam'] / 'execution_matrix.csv'}`",
                "- Validation: all question outputs restricted to evidence JSON, evidence Markdown, and takeaway Markdown",
                "",
            ]
        ),
    )
    item["telemetry_path"] = str(telemetry_path)
    item["compaction_summary_path"] = str(summary_path)
    item["compaction_event"] = {
        "item_type": "contextCompaction",
        "scope": "per_async_job",
        "events": [result.get("compaction_event") for result in results],
    }
    item["semantic_thread_ids"] = [
        thread_id for result in results for thread_id in result.get("semantic_thread_ids", [])
    ]
    item["thread_id"] = item["semantic_thread_ids"][0] if item["semantic_thread_ids"] else None
    item["artifacts"] = artifacts
    item["status"] = "COMPLETED"
    item["updated_at"] = now()
    save_manifest(manifest)
    update_budget(manifest, item)
    append_log(
        "ranges",
        "range_completed_async",
        range_id=item["range_id"],
        range=item["name"],
        jobs=len(jobs),
    )


def update_budget(manifest: dict[str, Any], item: dict[str, Any]) -> None:
    context = read_json(CONTEXT_PATH)
    telemetry = read_json(Path(item["telemetry_path"]))
    context["model_context_window"] = telemetry["model_context_window"]
    context["hard_ceiling_tokens"] = math.floor(telemetry["model_context_window"] * 0.5) - 1
    context["planning_target_tokens"] = math.floor(telemetry["model_context_window"] * 0.45)
    observations = context.setdefault("observations", [])
    fixed_candidate = int(telemetry["context_before_range_tokens"])
    increments = [
        max(1, int(entry["live_context_tokens"]) - fixed_candidate)
        for entry in telemetry["questions"]
    ]
    observation = {
        "range_id": item["range_id"],
        "phase": item["phase"],
        "fixed_overhead_candidate": fixed_candidate,
        "question_increment_tokens": increments,
        "observed_peak": telemetry["observed_peak_live_context_tokens"],
    }
    observations.append(observation)
    pilot = read_json(PILOT_RESULTS_PATH)
    if item["phase"] == "PILOT":
        pilot["ranges"].append(observation)
    if len(pilot["ranges"]) >= 5:
        all_increments = [value for result in pilot["ranges"][:5] for value in result["question_increment_tokens"]]
        fixed = max(result["fixed_overhead_candidate"] for result in pilot["ranges"][:5])
        q_safe = math.ceil(1.25 * max(all_increments))
        target = context["planning_target_tokens"]
        hard = context["hard_ceiling_tokens"]
        projected_job = fixed + 3 * q_safe
        if projected_job >= hard:
            raise PipelineError(
                f"Three-question asynchronous job projection {projected_job} is not below {hard}"
            )
        context["fixed_overhead_tokens"] = fixed
        context["safe_per_question_tokens"] = q_safe
        context["selected_next_range_size"] = 15
        context["selected_async_job_size"] = 3
        context["projected_async_job_peak_tokens"] = projected_job
        pilot.update(
            {
                "status": "COMPLETED",
                "fixed_overhead_tokens": fixed,
                "question_increment_tokens": all_increments,
                "safe_per_question_tokens": q_safe,
                "formula": "Each 15-question batch is five async jobs; require B+3*Q_safe<H",
                "selected_initial_production_range_size": 15,
                "selected_async_job_size": 3,
                "hard_invariant_verified": projected_job < hard,
                "planning_target_verified": projected_job < target,
            }
        )
    elif item["phase"] == "PRODUCTION" and context.get("safe_per_question_tokens"):
        observed_q = max(increments)
        context["safe_per_question_tokens"] = max(context["safe_per_question_tokens"], math.ceil(1.25 * observed_q))
        fixed = context["fixed_overhead_tokens"]
        q_safe = context["safe_per_question_tokens"]
        projected_job = fixed + 3 * q_safe
        if projected_job >= context["hard_ceiling_tokens"]:
            raise PipelineError(
                f"Three-question asynchronous job projection {projected_job} is not below "
                f"{context['hard_ceiling_tokens']}"
            )
        context["selected_next_range_size"] = 15
        context["selected_async_job_size"] = 3
        context["projected_async_job_peak_tokens"] = projected_job
    context["updated_at"] = now()
    pilot["updated_at"] = now()
    atomic_json(CONTEXT_PATH, context)
    atomic_json(PILOT_RESULTS_PATH, pilot)


def aggregate_exam(manifest: dict[str, Any], source: dict[str, Any]) -> None:
    exam_root = OUTPUTS / source["normalized_exam_name"]
    evidence_files = sorted(exam_root.glob("Question_output/*/Question_*/Question_*_evidence.json"))
    numbers = [int(read_json(path)["question_number"]) for path in evidence_files]
    expected = list(range(1, source["question_count"] + 1))
    if sorted(numbers) != expected or len(numbers) != len(set(numbers)):
        raise PipelineError(f"Cannot aggregate {source['normalized_exam_name']}; found question numbers {numbers}")
    rebuild_exam_matrix(source["normalized_exam_name"], expected_count=source["question_count"])
    merged = [f"# Full complete takeaways — {source['normalized_exam_name']}", ""]
    for number in expected:
        question_dir_matches = list(exam_root.glob(f"Question_output/*/Question_{number:03d}"))
        if len(question_dir_matches) != 1:
            raise PipelineError(f"Expected one output directory for Question {number}, found {question_dir_matches}")
        question_dir = question_dir_matches[0]
        for artifact in expected_question_files(question_dir, number):
            if not artifact.is_file():
                raise PipelineError(f"Missing question artifact: {artifact}")
        merged.append((question_dir / f"Question_{number:03d}_takeaways.md").read_text(encoding="utf-8").rstrip())
        merged.extend(["", "### Artifacts", ""])
        for artifact in expected_question_files(question_dir, number):
            merged.append(f"- [{artifact.name}]({artifact.relative_to(exam_root).as_posix()})")
        merged.append("")
    merge_path = exam_root / f"Full_complete_takeaways_{source['normalized_exam_name']}.md"
    atomic_text(merge_path, "\n".join(merged).rstrip() + "\n")
    validate_links(exam_root, merge_path)
    append_log("aggregation", "exam_aggregated", exam=source["normalized_exam_name"], questions=len(expected), merge=str(merge_path))


def validate_links(exam_root: Path, markdown: Path) -> None:
    from markdown_it import MarkdownIt
    errors: list[str] = []
    targets = []
    for token in MarkdownIt('commonmark', {'html': True}).parse(markdown.read_text(encoding='utf-8')):
        if token.type == 'inline':
            targets.extend(child.attrGet('href') for child in (token.children or [])
                           if child.type == 'link_open' and child.attrGet('href'))
    for target in targets:
        if urllib.parse.urlparse(target).scheme in {"http", "https"}:
            continue
        resolved = (markdown.parent / urllib.parse.unquote(target)).resolve()
        try:
            resolved.relative_to(exam_root.resolve())
        except ValueError:
            errors.append(f"escaping link {target}")
            continue
        if not resolved.exists():
            errors.append(f"broken link {target}")
    if errors:
        raise PipelineError(f"Link validation failed for {markdown}: {errors}")


def migrate_legacy_outputs() -> dict[str, Any]:
    output_root = OUTPUTS.resolve()
    quarantine_root = (
        QUARANTINE / "legacy_outputs" / datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    ).resolve()
    moved: list[dict[str, Any]] = []
    question_dirs = sorted(
        (path for path in OUTPUTS.glob("*/Question_output/*/Question_*") if path.is_dir()),
        key=lambda path: str(path).casefold(),
    )
    for question_dir in question_dirs:
        match = re.fullmatch(r"Question_([0-9]{3})", question_dir.name)
        if not match:
            continue
        number = int(match.group(1))
        allowed = {path.name for path in expected_question_files(question_dir, number)}
        for source in sorted(
            (path for path in question_dir.rglob("*") if path.is_file()),
            key=lambda path: str(path).casefold(),
        ):
            if source.parent == question_dir and source.name in allowed:
                continue
            resolved_source = source.resolve()
            try:
                relative = resolved_source.relative_to(output_root)
            except ValueError as exc:
                raise PipelineError(f"Refusing to quarantine path outside Outputs: {source}") from exc
            target = (quarantine_root / relative).resolve()
            try:
                target.relative_to(quarantine_root)
            except ValueError as exc:
                raise PipelineError(f"Unsafe quarantine target: {target}") from exc
            target.parent.mkdir(parents=True, exist_ok=True)
            if target.exists():
                raise PipelineError(f"Quarantine collision: {target}")
            before_hash = sha256(resolved_source)
            shutil.move(str(resolved_source), str(target))
            moved.append(
                {
                    "source": str(resolved_source),
                    "quarantined_to": str(target),
                    "sha256": before_hash,
                }
            )
        for directory in sorted(
            (path for path in question_dir.rglob("*") if path.is_dir()),
            key=lambda path: len(path.parts),
            reverse=True,
        ):
            if not any(directory.iterdir()):
                directory.rmdir()

    manifest = read_json(MANIFEST_PATH)
    for item in manifest.get("ranges", []):
        output_range = OUTPUTS / item["exam"] / "Question_output" / item["name"]
        if output_range.exists():
            item["artifacts"] = all_artifact_hashes(output_range)
            item["updated_at"] = now()
    save_manifest(manifest)
    for source in valid_sources(manifest):
        rebuild_exam_matrix(source["normalized_exam_name"])
    report = {
        "schema_version": "1.0.0",
        "operation": "recoverable_legacy_output_quarantine",
        "moved_count": len(moved),
        "quarantine_root": str(quarantine_root),
        "moved": moved,
        "completed_at": now(),
    }
    atomic_json(quarantine_root / "migration_manifest.json", report)
    return report


def _event_thread_ids(value: Any) -> set[str]:
    result: set[str] = set()
    if isinstance(value, dict):
        thread_id = value.get("thread_id")
        if isinstance(thread_id, str) and thread_id:
            result.add(thread_id)
        for nested in value.values():
            result.update(_event_thread_ids(nested))
    elif isinstance(value, list):
        for nested in value:
            result.update(_event_thread_ids(nested))
    return result


def cleanup_completed_artifacts_and_threads() -> dict[str, Any]:
    # Legacy registries do not prove title matches, inactivity, or child-chat
    # ownership. Disable bulk cleanup until the scoped migration can verify them.
    raise PipelineError("Legacy bulk cleanup is disabled pending ownership and inactivity checks")
    from learning_takeaways.hooks.cleanup import (
        cleanup_legacy_quarantine,
        remove_generated_tree,
        write_cleanup_receipt,
    )

    manifest = read_json(MANIFEST_PATH)
    validation_failures: dict[str, list[str]] = {}
    for item in manifest["ranges"]:
        output_range = OUTPUTS / item["exam"] / "Question_output" / item["name"]
        for number_text, question in item.get("questions", {}).items():
            if question.get("status") != "COMPLETED":
                continue
            number = int(number_text)
            errors = validate_question(output_range / f"Question_{number:03d}", number)
            if errors:
                validation_failures[f"{item['range_id']}:{number}"] = errors
    if validation_failures:
        raise PipelineError(
            f"Refusing cleanup because completed outputs failed validation: {validation_failures}"
        )
    checkpoint_records: list[tuple[Path, dict[str, Any], dict[str, Any]]] = []
    thread_owners: dict[str, list[tuple[str, int, int]]] = {}
    removed_paths: list[str] = []
    for path in sorted(JOB_CHECKPOINT_DIR.glob("*.json"), key=lambda candidate: candidate.name):
        checkpoint = read_json(path)
        if checkpoint.get("status") != "COMPLETED":
            continue
        item = next(
            candidate
            for candidate in manifest["ranges"]
            if candidate["range_id"] == checkpoint["range_id"]
        )
        checkpoint = cleanup_completed_job(
            item,
            OUTPUTS / item["exam"] / "Question_output" / item["name"],
            ASYNC_WORK_DIR / item["range_id"],
            int(checkpoint["job_lower"]),
            int(checkpoint["job_upper"]),
            checkpoint,
        )
        checkpoint_records.append((path, checkpoint, item))
        ids = set(checkpoint.get("semantic_thread_ids", []))
        ids.update(_event_thread_ids(checkpoint.get("compaction_event")))
        for thread_id in ids:
            thread_owners.setdefault(thread_id, []).append(
                (checkpoint["range_id"], int(checkpoint["job_lower"]), int(checkpoint["job_upper"]))
            )

    for item in manifest["ranges"]:
        if item.get("status") != "COMPLETED":
            continue
        ids = set(item.get("semantic_thread_ids", []))
        ids.update(_event_thread_ids(item.get("compaction_event")))
        for thread_id in ids:
            thread_owners.setdefault(thread_id, []).append(
                (item["range_id"], int(item["lower"]), int(item["upper"]))
            )

    deleted: set[str] = set()
    absent: set[str] = set()
    failures: dict[str, str] = {}
    if thread_owners:
        sys.path.insert(0, str(SOURCE.resolve()))
        from learning_takeaways.adapters.codex.appserver import CodexAppServer, CodexRuntimeError

        config = settings()
        with CodexAppServer(
            cwd=ROOT,
            model=config["default_model"],
            effort=config["reasoning"]["effort"],
            sandbox="read-only",
        ) as runtime:
            for thread_id in sorted(thread_owners):
                try:
                    runtime.delete_thread(thread_id)
                    deleted.add(thread_id)
                except CodexRuntimeError as exc:
                    detail = str(exc)
                    if any(
                        marker in detail.casefold()
                        for marker in ("not found", "does not exist", "no rollout found")
                    ):
                        absent.add(thread_id)
                    else:
                        failures[thread_id] = detail

    for path, checkpoint, _ in checkpoint_records:
        lower = int(checkpoint["job_lower"])
        upper = int(checkpoint["job_upper"])
        owned = {
            thread_id
            for thread_id, owners in thread_owners.items()
            if (checkpoint["range_id"], lower, upper) in owners
        }
        receipt_path = Path(checkpoint["cleanup"]["receipt_path"])
        prior = read_json(receipt_path) if receipt_path.exists() else {}
        registry = thread_registry_path(checkpoint, lower, upper)
        registered = read_json(registry).get("threads", []) if registry.exists() else []
        write_cleanup_receipt(
            receipt_path,
            range_id=checkpoint["range_id"],
            lower=lower,
            upper=upper,
            removed_paths=prior.get("removed_paths", []),
            deleted_thread_ids=owned.intersection(deleted.union(absent)),
            ephemeral_thread_ids=[
                record["thread_id"] for record in registered if record.get("ephemeral")
            ],
        )
        atomic_json(path, checkpoint)

    legacy_root = QUARANTINE / "legacy_outputs"
    if legacy_root.exists():
        for child in list(legacy_root.iterdir()):
            removed_paths.extend(cleanup_legacy_quarantine(child, QUARANTINE))
    for disposable in (TEMP_DIR / "appserver_schema", TEMP_DIR / "matrix_test.csv"):
        removed_paths.extend(remove_generated_tree(disposable, TEMP_DIR))

    report = {
        "schema_version": "1.0.0",
        "deleted_thread_ids": sorted(deleted),
        "already_absent_thread_ids": sorted(absent),
        "thread_delete_failures": failures,
        "removed_legacy_and_tool_paths": removed_paths,
        "completed_at": now(),
    }
    atomic_json(CLEANUP_RECEIPT_DIR / "project_cleanup.json", report)
    if failures:
        raise PipelineError(f"Some project threads could not be deleted: {failures}")
    return report


def aggregate_completed_exams(manifest: dict[str, Any]) -> None:
    for source in valid_sources(manifest):
        done = completed_questions(manifest, source["source_id"])
        if len(done) == source["question_count"]:
            exam_root = OUTPUTS / source["normalized_exam_name"]
            merged = exam_root / f"Full_complete_takeaways_{source['normalized_exam_name']}.md"
            if merged.exists():
                validate_links(exam_root, merged)
                text = merged.read_text(encoding='utf-8')
                headings = list(QUESTION_HEADING.finditer(text))
                numbers = [int(x.group(1)) for x in headings]
                if numbers != list(range(1, source['question_count'] + 1)):
                    raise PipelineError(f'Existing full-exam boundaries are invalid: {merged}')
                for index, heading in enumerate(headings):
                    end = headings[index + 1].start() if index + 1 < len(headings) else len(text)
                    block = text[heading.start():end].split('### Artifacts', 1)[0].strip()
                    number = numbers[index]
                    candidates = list(exam_root.glob(f'Question_output/*/Question_{number:03d}/Question_{number:03d}_takeaways.md'))
                    if len(candidates) != 1 or candidates[0].read_text(encoding='utf-8').strip() != block:
                        raise PipelineError(f'Existing full-exam takeaway differs for Question {number}: {merged}')
            else:
                aggregate_exam(manifest, source)


def verify_all(manifest: dict[str, Any]) -> None:
    for item in manifest["ranges"]:
        if item["status"] != "COMPLETED":
            raise PipelineError(f"Range not complete: {item['name']} status={item['status']}")
        output_range = OUTPUTS / item["exam"] / "Question_output" / item["name"]
        current = all_artifact_hashes(output_range)
        from learning_takeaways.migrations.remove_link_verification_lines import reconciled_hashes
        reconciled = reconciled_hashes(output_range, current)
        if current != item["artifacts"] and reconciled != item["artifacts"]:
            raise PipelineError(f"Artifact hash mismatch in {output_range}")
        if not item.get("compaction_event") or item["compaction_event"].get("item_type") != "contextCompaction":
            raise PipelineError(f"Missing compaction evidence for {item['name']}")
    for source in valid_sources(manifest):
        exam_root = OUTPUTS / source["normalized_exam_name"]
        required = [exam_root / "execution_matrix.csv"]
        for path in required:
            if not path.exists():
                raise PipelineError(f"Missing aggregate artifact {path}")
        rebuild_exam_matrix(source["normalized_exam_name"], expected_count=source["question_count"])


def run_all(max_ranges: int | None = None) -> None:
    config = settings()
    manifest = read_json(MANIFEST_PATH)
    aggregate_completed_exams(manifest)
    processed = 0
    while max_ranges is None or processed < max_ranges:
        item = next_range(manifest)
        if item is None:
            break
        append_log(
            "runtime",
            "range_preflight",
            range_id=item["range_id"],
            model=config["default_model"],
            reasoning_mode=config["reasoning"]["mode"],
            reasoning_effort=config["reasoning"]["effort"],
        )
        run_range(manifest, item)
        processed += 1
        manifest = read_json(MANIFEST_PATH)
        aggregate_completed_exams(manifest)
    aggregate_completed_exams(manifest)
    if next_range(manifest) is None:
        verify_all(manifest)
        manifest["pipeline_status"] = "COMPLETED"
        save_manifest(manifest)


def status() -> None:
    manifest = read_json(MANIFEST_PATH)
    print(json.dumps(read_json(PROGRESS_PATH), indent=2, ensure_ascii=False))
    context = read_json(CONTEXT_PATH)
    print(json.dumps({key: context.get(key) for key in (
        "model_context_window",
        "hard_ceiling_tokens",
        "planning_target_tokens",
        "fixed_overhead_tokens",
        "safe_per_question_tokens",
        "selected_next_range_size",
        "selected_async_job_size",
        "projected_async_job_peak_tokens",
    )}, indent=2))
    pending = next((item for item in manifest["ranges"] if item["status"] != "COMPLETED"), None)
    if pending:
        print(f"Next existing range: {pending['exam']} / {pending['name']} ({pending['status']})")


def main() -> int:
    parser = argparse.ArgumentParser(description="Codex-only learning takeaway pipeline")
    subparsers = parser.add_subparsers(dest="command", required=True)
    subparsers.add_parser("setup")
    run_parser = subparsers.add_parser("run")
    run_parser.add_argument("--max-ranges", type=int)
    subparsers.add_parser("status")
    subparsers.add_parser("aggregate")
    subparsers.add_parser("verify")
    subparsers.add_parser("migrate-outputs")
    subparsers.add_parser("cleanup-completed")
    job_parser = subparsers.add_parser("run-job")
    job_parser.add_argument("--range-id", required=True)
    job_parser.add_argument("--lower", type=int, required=True)
    job_parser.add_argument("--upper", type=int, required=True)
    args = parser.parse_args()
    try:
        if args.command == "setup":
            setup_project()
        elif args.command == "run":
            run_all(args.max_ranges)
        elif args.command == "status":
            status()
        elif args.command == "aggregate":
            aggregate_completed_exams(read_json(MANIFEST_PATH))
        elif args.command == "verify":
            verify_all(read_json(MANIFEST_PATH))
        elif args.command == "migrate-outputs":
            report = migrate_legacy_outputs()
            print(json.dumps(report, indent=2, ensure_ascii=False))
        elif args.command == "cleanup-completed":
            report = cleanup_completed_artifacts_and_threads()
            print(json.dumps(report, indent=2, ensure_ascii=False))
        elif args.command == "run-job":
            result = run_job_command(args.range_id, args.lower, args.upper)
            print(json.dumps({
                "range_id": result["range_id"],
                "job": f"{result['job_lower']}-{result['job_upper']}",
                "status": result["status"],
                "completed_questions": result["completed_questions"],
            }, ensure_ascii=False))
            if result["status"] != "COMPLETED":
                raise PipelineError(f"Job {result['job_lower']}-{result['job_upper']} blocked")
        return 0
    except Exception as exc:
        append_log("failures", "pipeline_error", error=f"{type(exc).__name__}: {exc}")
        print(f"ERROR: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())

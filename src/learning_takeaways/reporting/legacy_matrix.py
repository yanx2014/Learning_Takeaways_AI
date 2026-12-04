from __future__ import annotations

import argparse
import csv
import json
import os
import shutil
import tempfile
import time
from pathlib import Path
from typing import Any, Iterable


FIELDNAMES = (
    "Question",
    "Claims",
    "Exact matches",
    "Semantic checks",
    "Supported claims",
    "Score",
    "Verification mode",
    "Overall verdict",
)


class MatrixError(RuntimeError):
    pass


def load_evidence(path: Path) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise MatrixError(f"Cannot read evidence JSON {path}: {exc}") from exc
    if not isinstance(value, dict):
        raise MatrixError(f"Evidence JSON must be an object: {path}")
    return value


def evidence_row(path: Path) -> dict[str, Any]:
    document = load_evidence(path)
    try:
        question = int(document["question_number"])
        evidence = document["evidence"]
        verification = document["independent_verification"]
        overall = document["overall_verification"]
    except (KeyError, TypeError, ValueError) as exc:
        raise MatrixError(f"Evidence JSON lacks required finalized fields: {path}") from exc
    if question < 1 or not isinstance(evidence, list):
        raise MatrixError(f"Invalid question number or evidence list: {path}")
    exact_matches = sum(
        record.get("verification_details", {}).get("text_match_verdict") == "EXACT_MATCH"
        for record in evidence
    )
    semantic_checks = sum(
        record.get("verification_details", {}).get("semantic_status") == "EXECUTED"
        for record in evidence
    )
    supported = sum(
        record.get("verification", {}).get("verdict") == "SUPPORTED"
        for record in evidence
    )
    return {
        "Question": question,
        "Claims": len(evidence),
        "Exact matches": exact_matches,
        "Semantic checks": semantic_checks,
        "Supported claims": supported,
        "Score": overall["score"],
        "Verification mode": verification["execution_mode"],
        "Overall verdict": overall["verdict"],
    }


def build_rows(paths: Iterable[Path], *, expected_count: int | None = None) -> list[dict[str, Any]]:
    rows_by_question: dict[int, dict[str, Any]] = {}
    source_by_question: dict[int, Path] = {}
    for path in sorted((path.resolve() for path in paths), key=lambda item: str(item).casefold()):
        row = evidence_row(path)
        question = int(row["Question"])
        if question in rows_by_question:
            raise MatrixError(
                f"Duplicate Question {question} in {source_by_question[question]} and {path}"
            )
        rows_by_question[question] = row
        source_by_question[question] = path
    rows = [rows_by_question[number] for number in sorted(rows_by_question)]
    if expected_count is not None:
        actual = [int(row["Question"]) for row in rows]
        expected = list(range(1, expected_count + 1))
        if actual != expected:
            missing = sorted(set(expected) - set(actual))
            extra = sorted(set(actual) - set(expected))
            raise MatrixError(
                f"Expected contiguous Questions 1-{expected_count}; missing={missing}, extra={extra}"
            )
    return rows


def write_matrix(
    paths: Iterable[Path],
    output: Path,
    *,
    expected_count: int | None = None,
) -> list[dict[str, Any]]:
    rows = build_rows(paths, expected_count=expected_count)
    output = output.resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    handle, temporary_name = tempfile.mkstemp(
        prefix=f".{output.name}.", suffix=".tmp", dir=output.parent
    )
    temporary = Path(temporary_name)
    try:
        with os.fdopen(handle, "w", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=FIELDNAMES, extrasaction="raise")
            writer.writeheader()
            writer.writerows(rows)
            stream.flush()
            os.fsync(stream.fileno())
        # A validated, unchanged matrix does not need replacing, which also lets
        # verification proceed while another application has it open for reading.
        if output.is_file() and temporary.read_bytes() == output.read_bytes():
            return rows
        for attempt in range(8):
            try:
                os.replace(temporary, output)
                break
            except PermissionError:
                if attempt == 7:
                    with temporary.open("rb") as source, output.open("wb") as destination:
                        shutil.copyfileobj(source, destination)
                        destination.flush()
                        os.fsync(destination.fileno())
                    temporary.unlink()
                    break
                time.sleep(0.25 * (attempt + 1))
    finally:
        if temporary.exists():
            temporary.unlink()
    return rows


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Build one deterministic execution_matrix.csv from finalized evidence JSON files."
    )
    parser.add_argument("--inputs", type=Path, nargs="+", required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--expected-count", type=int)
    args = parser.parse_args()
    rows = write_matrix(args.inputs, args.output, expected_count=args.expected_count)
    print(json.dumps({"output": str(args.output.resolve()), "row_count": len(rows)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

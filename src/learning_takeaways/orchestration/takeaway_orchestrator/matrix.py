"""Deterministic durable CSV matrix derived only from finalized evidence JSON."""
from __future__ import annotations

import csv
import json
import os
import tempfile
from pathlib import Path
from typing import Any, Iterable

FIELDNAMES = (
    "Question", "Claims", "Exact matches", "Semantic checks", "Supported claims",
    "Score", "Verification mode", "Overall verdict",
)


def evidence_row(path: Path) -> dict[str, Any]:
    document = json.loads(path.read_text(encoding="utf-8"))
    evidence = document["evidence"]
    return {
        "Question": int(document["question_number"]),
        "Claims": len(evidence),
        "Exact matches": sum(x["verification_details"]["text_match_verdict"] == "EXACT_MATCH" for x in evidence),
        "Semantic checks": sum(x["verification_details"]["semantic_status"] == "EXECUTED" for x in evidence),
        "Supported claims": sum(x["verification"]["verdict"] == "SUPPORTED" for x in evidence),
        "Score": document["overall_verification"]["score"],
        "Verification mode": document["independent_verification"]["execution_mode"],
        "Overall verdict": document["overall_verification"]["verdict"],
    }


def build_rows(paths: Iterable[Path], expected_count: int | None = None) -> list[dict[str, Any]]:
    rows_by_question: dict[int, dict[str, Any]] = {}
    for path in paths:
        row = evidence_row(path)
        question = row["Question"]
        if question in rows_by_question:
            raise ValueError(f"Duplicate Question {question} in execution matrix inputs.")
        rows_by_question[question] = row
    rows = [rows_by_question[number] for number in sorted(rows_by_question)]
    if expected_count is not None:
        actual = [row["Question"] for row in rows]
        expected = list(range(1, expected_count + 1))
        if actual != expected:
            missing = sorted(set(expected) - set(actual))
            extra = sorted(set(actual) - set(expected))
            raise ValueError(f"Expected contiguous Questions 1-{expected_count}; missing={missing}, extra={extra}")
    return rows


def write_csv(paths: Iterable[Path], output: Path, expected_count: int | None = None) -> list[dict[str, Any]]:
    rows = build_rows(paths, expected_count)
    output.parent.mkdir(parents=True, exist_ok=True)
    handle, temporary_name = tempfile.mkstemp(prefix=f".{output.name}.", suffix=".tmp", dir=output.parent)
    temporary = Path(temporary_name)
    try:
        with os.fdopen(handle, "w", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=FIELDNAMES, extrasaction="raise")
            writer.writeheader()
            writer.writerows(rows)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, output)
    finally:
        if temporary.exists():
            temporary.unlink()
    return rows


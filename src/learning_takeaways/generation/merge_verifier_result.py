#!/usr/bin/env python3
"""Validate and merge one field verifier response into a takeaway draft.

This utility prevents missing, extra, duplicate, or malformed claim results from
silently dropping evidence records. It does not evaluate semantic relevance.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

FIELDS = {
    "takeaway.situation",
    "takeaway.solution",
    "takeaway.cs_concepts",
    "takeaway.agentic_engineering_concepts",
    "takeaway.recommendations",
    "takeaway.links",
}
SEMANTIC_STATUSES = {"EXECUTED", "NOT_EXECUTED"}


def _read(path: str) -> Any:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def _write(path: str, data: Any) -> None:
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def _validate_explanation(value: Any, label: str) -> str:
    if not isinstance(value, str) or not value.strip() or len(value.split()) > 25:
        raise ValueError(f"{label} must be a non-empty explanation of at most 25 words.")
    return " ".join(value.split())


def validate_response(draft: dict[str, Any], response: dict[str, Any], field_path: str) -> dict[str, dict[str, Any]]:
    if field_path not in FIELDS or (draft.get("schema_version") == "3.0.0" and field_path == "takeaway.links"):
        raise ValueError(f"Unsupported field_path: {field_path}")
    if not isinstance(response, dict) or set(response) != {"field_path", "issues", "claim_results"}:
        raise ValueError("Verifier response must contain exactly field_path, issues, and claim_results.")
    if response.get("field_path") != field_path:
        raise ValueError(f"Verifier field_path mismatch: expected {field_path!r}, received {response.get('field_path')!r}.")
    issues = response.get("issues")
    if not isinstance(issues, list) or not all(isinstance(x, str) and x.strip() for x in issues):
        raise ValueError("Verifier issues must be an array of non-empty strings.")
    claims = draft.get("evidence")
    if not isinstance(claims, list):
        raise ValueError("Draft evidence must be an array.")
    expected_records = [r for r in claims if isinstance(r, dict) and r.get("field_path") == field_path]
    expected_ids = [r.get("claim_id") for r in expected_records]
    if any(not isinstance(x, str) or not x.strip() for x in expected_ids) or len(expected_ids) != len(set(expected_ids)):
        raise ValueError("Draft contains missing or duplicate claim_id values for this field.")
    results = response.get("claim_results")
    if not isinstance(results, list):
        raise ValueError("claim_results must be an array.")
    actual_ids = [x.get("claim_id") if isinstance(x, dict) else None for x in results]
    if len(actual_ids) != len(set(actual_ids)):
        raise ValueError("Verifier returned duplicate claim_id values.")
    missing = sorted(set(expected_ids) - set(actual_ids))
    extra = sorted(str(x) for x in set(actual_ids) - set(expected_ids))
    if missing or extra or len(actual_ids) != len(expected_ids):
        raise ValueError(f"Verifier claim_id coverage mismatch; missing={missing}, extra={extra}.")
    out: dict[str, dict[str, Any]] = {}
    for result in results:
        if not isinstance(result, dict) or set(result) != {"claim_id", "semantic_status", "relevance_score", "relevance_explanation"}:
            raise ValueError("Each claim result must contain exactly claim_id, semantic_status, relevance_score, and relevance_explanation.")
        status = result.get("semantic_status")
        score = result.get("relevance_score")
        explanation = _validate_explanation(result.get("relevance_explanation"), f"{result.get('claim_id')} relevance_explanation")
        if status not in SEMANTIC_STATUSES:
            raise ValueError(f"Unsupported semantic_status for {result.get('claim_id')}: {status!r}.")
        if status == "EXECUTED":
            if type(score) is not int or not 0 <= score <= 100:
                raise ValueError(f"{result.get('claim_id')} relevance_score must be an integer from 0 to 100.")
        elif score is not None:
            raise ValueError(f"{result.get('claim_id')} must use null relevance_score when semantic_status is NOT_EXECUTED.")
        out[result["claim_id"]] = {
            "semantic_status": status,
            "relevance_score": score,
            "relevance_explanation": explanation,
        }
    return out


def merge_response(input_path: str, response_path: str, field_path: str, output_path: str) -> dict[str, Any]:
    draft, response = _read(input_path), _read(response_path)
    merged = validate_response(draft, response, field_path)
    for record in draft["evidence"]:
        if record.get("field_path") == field_path:
            record["verification_details"] = {
                "text_match_verdict": "NOT_EXECUTED",  # recalculated by finalizer from source JSON
                **merged[record["claim_id"]],
            }
    iv = draft.setdefault("independent_verification", {})
    current = iv.get("field_results", [])
    if not isinstance(current, list):
        current = []
    current = [x for x in current if not isinstance(x, dict) or x.get("field_path") != field_path]
    field_result = {"field_path": field_path, "issues": response["issues"]}
    if field_path == "takeaway.recommendations":
        # A merge means the Recommendations generation/review step was reached.
        # Per-claim semantic_status remains the separate verifier-execution signal.
        field_result["assessment_status"] = "ASSESSED"
    current.append(field_result)
    iv["field_results"] = current
    _write(output_path, draft)
    return {"field_path": field_path, "claim_count": len(merged), "merged": True, "output": output_path}


def mark_not_executed(input_path: str, field_path: str, reason: str, output_path: str) -> dict[str, Any]:
    draft = _read(input_path)
    if field_path not in FIELDS or (draft.get("schema_version") == "3.0.0" and field_path == "takeaway.links"):
        raise ValueError(f"Unsupported field_path: {field_path}")
    reason = _validate_explanation(reason, "reason")
    count = 0
    for record in draft.get("evidence", []):
        if isinstance(record, dict) and record.get("field_path") == field_path:
            record["verification_details"] = {
                "text_match_verdict": "NOT_EXECUTED",
                "relevance_score": None,
                "relevance_explanation": reason,
                "semantic_status": "NOT_EXECUTED",
            }
            count += 1
    iv = draft.setdefault("independent_verification", {})
    current = iv.get("field_results", [])
    if not isinstance(current, list):
        current = []
    previous_field_result = next((
        x for x in current if isinstance(x, dict) and x.get("field_path") == field_path
    ), None)
    current = [x for x in current if not isinstance(x, dict) or x.get("field_path") != field_path]
    field_result = {"field_path": field_path, "issues": [reason]}
    if field_path == "takeaway.recommendations":
        # A failed semantic verifier must not promote a migrated NOT_ASSESSED field.
        previous_status = previous_field_result.get("assessment_status") if previous_field_result else None
        legacy_issues = previous_field_result.get("issues", []) if previous_field_result else []
        legacy_text = " ".join(str(x).casefold() for x in legacy_issues if isinstance(x, str))
        was_legacy_unassessed = any(
            marker in legacy_text for marker in ("predates recommendations", "not been assessed", "must be generated and assessed")
        )
        field_result["assessment_status"] = (
            "NOT_ASSESSED" if previous_status == "NOT_ASSESSED" or was_legacy_unassessed
            else (previous_status if previous_status in {"ASSESSED", "NOT_ASSESSED"} else "ASSESSED")
        )
    current.append(field_result)
    iv["field_results"] = current
    iv["execution_mode"] = "NOT_EXECUTED"
    _write(output_path, draft)
    return {"field_path": field_path, "claim_count": count, "marked_not_executed": True, "output": output_path}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    merge = sub.add_parser("merge", help="validate and merge one field's semantic results")
    merge.add_argument("--input", required=True)
    merge.add_argument("--response", required=True)
    merge.add_argument("--field", required=True, choices=sorted(FIELDS))
    merge.add_argument("--output", required=True)
    merge.set_defaults(func=lambda a: merge_response(a.input, a.response, a.field, a.output))
    mark = sub.add_parser("mark-not-executed", help="record a verifier operation that could not execute")
    mark.add_argument("--input", required=True)
    mark.add_argument("--field", required=True, choices=sorted(FIELDS))
    mark.add_argument("--reason", required=True)
    mark.add_argument("--output", required=True)
    mark.set_defaults(func=lambda a: mark_not_executed(a.input, a.field, a.reason, a.output))
    args = parser.parse_args()
    try:
        print(json.dumps(args.func(args), ensure_ascii=False))
        return 0
    except (OSError, json.JSONDecodeError, ValueError, KeyError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())

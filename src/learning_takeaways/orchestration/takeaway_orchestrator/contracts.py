"""Shared orchestration contracts; deterministic verdicts remain in finalize_takeaway.py."""
from __future__ import annotations

from copy import deepcopy
from typing import Any

from learning_takeaways.generation.semantic_contract import STAGE_ORDER
FIELDS = STAGE_ORDER

RECOMMENDATION_CLASSIFICATIONS = (
    "ANTHROPIC_RECOMMENDATION",
    "DOCUMENTATION_GUIDANCE",
    "DOCUMENTATION_GUIDANCE_AND_ANTHROPIC_RECOMMENDATION",
    "DOCUMENTATION_BASED_PRACTICE",
    "PRACTICAL_GUIDANCE",
)

GENERATOR_SCHEMA: dict[str, Any] = {
    "type": "object",
    "additionalProperties": False,
    "required": ["question_number", "takeaway", "evidence"],
    "properties": {
        "question_number": {"type": "integer", "minimum": 1},
        "takeaway": {
            "type": "object",
            "additionalProperties": False,
            "required": ["situation", "solution", "cs_concepts", "agentic_engineering_concepts", "recommendations", "links"],
            "properties": {
                "situation": {"type": "string"},
                "solution": {"type": "string"},
                "cs_concepts": {"type": "array", "items": {"type": "string"}},
                "agentic_engineering_concepts": {"type": "array", "items": {"type": "string"}},
                "recommendations": {"type": "array", "items": {"type": "string"}},
                "links": {"type": "array", "items": {"type": "object"}},
            },
        },
        "evidence": {"type": "array", "items": {"type": "object"}},
    },
}

VERIFIER_SCHEMA: dict[str, Any] = {
    "type": "object",
    "additionalProperties": False,
    "required": ["field_path", "issues", "claim_results"],
    "properties": {
        "field_path": {"type": "string", "enum": list(FIELDS)},
        "issues": {"type": "array", "items": {"type": "string"}},
        "claim_results": {
            "type": "array",
            "items": {
                "type": "object",
                "additionalProperties": False,
                "required": ["claim_id", "semantic_status", "relevance_score", "relevance_explanation"],
                "properties": {
                    "claim_id": {"type": "string"},
                    "semantic_status": {"type": "string", "enum": ["EXECUTED", "NOT_EXECUTED"]},
                    "relevance_score": {"type": ["integer", "null"], "minimum": 0, "maximum": 100},
                    "relevance_explanation": {"type": "string"},
                },
            },
        },
    },
}


def normalize_generated_draft(raw: dict[str, Any], question_number: int) -> dict[str, Any]:
    """Assemble semantic stages into contract 3.0.0 staging data; caller attaches link provenance."""
    if not isinstance(raw, dict) or set(raw) != {"question_number", "takeaway", "evidence"}:
        raise ValueError("Generator response must contain exactly question_number, takeaway, and evidence.")
    if raw.get("question_number") != question_number:
        raise ValueError("Generator question_number does not match the requested question.")
    takeaway = raw.get("takeaway")
    required = {field.removeprefix("takeaway.") for field in FIELDS} | {"links"}
    if not isinstance(takeaway, dict) or set(takeaway) != required:
        raise ValueError("Generator takeaway must contain exactly the six required fields.")
    evidence = raw.get("evidence")
    if not isinstance(evidence, list) or not evidence:
        raise ValueError("Generator evidence must be a non-empty array.")
    normalized_records: list[dict[str, Any]] = []
    ids: set[str] = set()
    base_keys = {"claim_id", "field_path", "claim_type", "claim_text", "quotation", "quotation_source"}
    for item in evidence:
        if not isinstance(item, dict):
            raise ValueError("Every generator evidence item must be an object.")
        allowed = base_keys | {"recommendation_classification"}
        unknown = set(item) - allowed
        if unknown:
            raise ValueError(f"Generator evidence contains unsupported keys: {sorted(unknown)}")
        missing = base_keys - set(item)
        if missing:
            raise ValueError(f"Generator evidence is missing keys: {sorted(missing)}")
        claim_id = item.get("claim_id")
        if not isinstance(claim_id, str) or not claim_id.strip() or claim_id in ids:
            raise ValueError("Evidence claim_id values must be non-empty and unique.")
        ids.add(claim_id)
        path = item.get("field_path")
        if path not in FIELDS:
            raise ValueError(f"Unsupported evidence field_path: {path!r}")
        if path == "takeaway.recommendations":
            if item.get("claim_type") != "recommendation" or item.get("quotation_source") != "explanation":
                raise ValueError("Recommendation evidence must be recommendation-typed and sourced from explanation.")
            if item.get("recommendation_classification") not in RECOMMENDATION_CLASSIFICATIONS:
                raise ValueError("Recommendation evidence has an invalid classification.")
        elif "recommendation_classification" in item:
            raise ValueError("Only recommendation evidence may include recommendation_classification.")
        record = deepcopy(item)
        record["verification"] = {
            "verdict": "NEEDS_HUMAN_REVIEW",
            "score": 0,
            "explanation": "Semantic verification has not yet been executed.",
        }
        record["verification_details"] = {
            "text_match_verdict": "NOT_EXECUTED",
            "relevance_score": None,
            "relevance_explanation": "Semantic verification has not yet been executed.",
            "semantic_status": "NOT_EXECUTED",
        }
        normalized_records.append(record)
    return {
        "schema_version": "3.0.0",
        "question_number": question_number,
        "takeaway": deepcopy(takeaway),
        "evidence": normalized_records,
        "independent_verification": {
            "executed": False,
            "status": "NOT_EXECUTED",
            "execution_mode": "NOT_EXECUTED",
            "field_results": [],
        },
        "retry_log": [],
        "overall_verification": {
            "verdict": "NEEDS_HUMAN_REVIEW",
            "score": 0,
            "human_review_required": True,
            "summary": "Independent semantic verification has not yet been executed.",
        },
    }


#!/usr/bin/env python3
"""Deterministically audit, finalize, and render source-grounded takeaway evidence.

Deterministic code owns: extraction-record validation, source-section construction,
quotation matching, structural claim coverage, score derivation, verdict gates,
field/question aggregation, schema-version recognition/migration, schema validation,
and Markdown rendering.
The language model owns only: takeaway wording, claim decomposition, concept
selection, semantic relevance judgment, and field-level omission review.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator, FormatChecker

FIELDS = [
    "takeaway.situation",
    "takeaway.solution",
    "takeaway.cs_concepts",
    "takeaway.agentic_engineering_concepts",
    "takeaway.recommendations",
    "takeaway.links",
]
FIELD_LABELS = {
    "takeaway.situation": "Situation",
    "takeaway.solution": "Solution",
    "takeaway.cs_concepts": "CS Concepts",
    "takeaway.agentic_engineering_concepts": "Agentic Engineering Concepts",
    "takeaway.recommendations": "Recommendations",
    "takeaway.links": "Links",
}
TEXT_MATCH_VERDICTS = {"EXACT_MATCH", "NORMALIZED_ONLY", "NOT_FOUND", "INVALID_SECTION", "NOT_EXECUTED"}
CLAIM_VERDICTS = {"SUPPORTED", "UNSUPPORTED", "NEEDS_HUMAN_REVIEW", "QUOTE_NOT_FOUND"}
EXECUTION_MODES = {"INDEPENDENT_AGENT", "SEQUENTIAL_SAME_MODEL", "NOT_EXECUTED"}
SOURCE_SECTIONS = {"question", "correct_answer", "explanation", "references"}
CURRENT_CONTRACT_VERSION = "3.0.0"
# Direct-script compatibility: add the source package root when not installed.
if __package__ in (None, ''):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from learning_takeaways.generation.semantic_contract import STAGE_ORDER
SEMANTIC_FIELDS = list(STAGE_ORDER)
from learning_takeaways.extraction.question_links import provenance_errors


def fields_for(document):
    return SEMANTIC_FIELDS if document.get("schema_version") == "3.0.0" else FIELDS

LEGACY_V13_FIELDS = {
    "takeaway.situation", "takeaway.solution", "takeaway.cs_concepts",
    "takeaway.agentic_engineering_concepts", "takeaway.links",
}
LEGACY_V14_FIELDS = LEGACY_V13_FIELDS | {"takeaway.recommendations"}
LEGACY_RECOMMENDATION_MARKERS = (
    "legacy draft predates recommendations",
    "legacy q3 fixture predates recommendations",
    "this field has not been assessed",
    "must be generated and assessed before acceptance",
)
RECOMMENDATION_CLASSIFICATIONS = {
    "ANTHROPIC_RECOMMENDATION",
    "DOCUMENTATION_GUIDANCE",
    "DOCUMENTATION_GUIDANCE_AND_ANTHROPIC_RECOMMENDATION",
    "DOCUMENTATION_BASED_PRACTICE",
    "PRACTICAL_GUIDANCE",
}
MANDATORY_RECOMMENDATION_CLASSIFICATIONS = {
    "ANTHROPIC_RECOMMENDATION",
    "DOCUMENTATION_GUIDANCE",
    "DOCUMENTATION_GUIDANCE_AND_ANTHROPIC_RECOMMENDATION",
}
CONDITIONAL_RECOMMENDATION_CLASSIFICATIONS = {
    "DOCUMENTATION_BASED_PRACTICE",
    "PRACTICAL_GUIDANCE",
}


def compact_space(value: Any) -> str:
    if not isinstance(value, str):
        return ""
    return re.sub(r"\s+", " ", value).strip()


def _schema_accepts(document: dict[str, Any], schema_path: Path) -> bool:
    """Return whether a complete unversioned artifact matches a frozen schema."""
    if not schema_path.is_file():
        raise FileNotFoundError(f"Required legacy schema is missing: {schema_path}")
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    return not list(Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(document))


def _validate_legacy_draft_shape(document: dict[str, Any], source_version: str) -> None:
    """Validate recognizable pre-finalization drafts without pretending they are final artifacts."""
    base_keys = {
        "question_number", "takeaway", "evidence", "independent_verification",
        "retry_log", "overall_verification",
    }
    allowed_root = base_keys | {"schema_version"}
    if not isinstance(document, dict) or not base_keys.issubset(document) or set(document) - allowed_root:
        raise ValueError("Unversioned input does not match a recognized takeaway draft structure; no migration was applied.")
    if type(document.get("question_number")) is not int or document["question_number"] < 1:
        raise ValueError("Legacy draft has an invalid question_number.")
    takeaway = document.get("takeaway")
    if not isinstance(takeaway, dict):
        raise ValueError("Legacy draft takeaway must be an object.")
    required_fields = {"situation", "solution", "cs_concepts", "agentic_engineering_concepts", "links"}
    if not required_fields.issubset(takeaway):
        raise ValueError("Legacy draft is missing one or more original takeaway fields.")
    allowed_takeaway = required_fields | ({"recommendations"} if source_version == "1.4.0" else set())
    if set(takeaway) - allowed_takeaway:
        raise ValueError("Legacy draft contains takeaway fields outside its declared/recognized contract.")
    if not isinstance(takeaway.get("situation"), str) or not isinstance(takeaway.get("solution"), str):
        raise ValueError("Legacy Situation and Solution fields must be strings.")
    if not all(isinstance(takeaway.get(key), list) for key in ("cs_concepts", "agentic_engineering_concepts", "links")):
        raise ValueError("Legacy concept and Links fields must be arrays.")
    if source_version == "1.3.0":
        if "recommendations" in takeaway:
            raise ValueError("Input declared/identified as v1.3.0 but already contains Recommendations; refusing ambiguous migration.")
        allowed_fields = LEGACY_V13_FIELDS
    elif source_version == "1.4.0":
        if "recommendations" not in takeaway or not isinstance(takeaway.get("recommendations"), list):
            raise ValueError("Unversioned v1.4.0 input must contain its Recommendations array.")
        allowed_fields = LEGACY_V14_FIELDS
    else:
        raise ValueError(f"Unsupported legacy draft version: {source_version}")
    if not isinstance(document.get("evidence"), list):
        raise ValueError("Legacy draft evidence must be an array.")
    for index, record in enumerate(document["evidence"]):
        if not isinstance(record, dict) or record.get("field_path") not in allowed_fields:
            raise ValueError(f"Legacy evidence record {index} has an unknown or incompatible field_path.")
        if not isinstance(record.get("claim_id"), str) or not record["claim_id"].strip():
            raise ValueError(f"Legacy evidence record {index} has no stable claim_id.")
    iv = document.get("independent_verification")
    if not isinstance(iv, dict):
        raise ValueError("Legacy draft independent_verification must be an object.")
    results = iv.get("field_results", [])
    if not isinstance(results, list):
        raise ValueError("Legacy draft field_results must be an array.")
    seen: set[str] = set()
    for result in results:
        if not isinstance(result, dict) or result.get("field_path") not in allowed_fields:
            raise ValueError("Legacy draft has a malformed or incompatible field-level verifier result.")
        path = result["field_path"]
        if path in seen:
            raise ValueError(f"Legacy draft contains duplicate field-level verifier result: {path}")
        seen.add(path)

def _recommendations_were_explicitly_unassessed(field_result: dict[str, Any]) -> bool:
    issues = field_result.get("issues", [])
    if not isinstance(issues, list):
        return False
    normalized = [compact_space(item).casefold() for item in issues if isinstance(item, str)]
    return any(any(marker in issue for marker in LEGACY_RECOMMENDATION_MARKERS) for issue in normalized)

def prepare_document_contract(document: dict[str, Any]) -> str:
    """Recognize v1.3/v1.4 inputs and upgrade their envelope to contract 2.0.0.

    Returns the source contract version. This is a structural migration only: it
    does not generate Recommendations, perform semantic verification, or finalize scores.
    """
    if not isinstance(document, dict):
        raise ValueError("Input evidence draft must be a JSON object.")
    if document.get("schema_version") == "3.0.0":
        if "recommendations" not in document.get("takeaway", {}) or "link_extraction" not in document:
            raise ValueError("Contract 3.0.0 requires recommendations and deterministic link_extraction metadata.")
        recs = [x for x in document.get("independent_verification",{}).get("field_results",[])
                if x.get("field_path") == "takeaway.recommendations"]
        if len(recs)>1 or any(x.get("assessment_status") not in {"ASSESSED","NOT_ASSESSED"} for x in recs):
            raise ValueError("Contract 3.0.0 Recommendations must explicitly declare assessment_status")
        return "3.0.0"
    schema_dir = Path(__file__).with_name("schemas")
    v13_schema = schema_dir / "takeaway_output_v1.3.0.schema.json"
    v14_schema = schema_dir / "takeaway_output_v1.4.0_unversioned.schema.json"
    has_schema_version = "schema_version" in document
    declared = document.get("schema_version")
    if has_schema_version and declared is None:
        raise ValueError("schema_version is present but null; remove it only for a recognized legacy artifact or set a supported version.")
    if has_schema_version:
        if declared == "2.0.0":
            takeaway = document.get("takeaway")
            if not isinstance(takeaway, dict) or "recommendations" not in takeaway:
                raise ValueError("Contract 2.0.0 requires takeaway.recommendations; refusing to infer or silently add it.")
            source_version = "2.0.0"
        elif declared in {"1.3.0", "1.4.0"}:
            # Older contracts never defined this root member. Validate a copy with
            # the explicit declaration removed, then use the same frozen migration path.
            candidate = dict(document)
            candidate.pop("schema_version", None)
            source_version = declared
            schema_path = v13_schema if declared == "1.3.0" else v14_schema
            if not _schema_accepts(candidate, schema_path):
                _validate_legacy_draft_shape(candidate, source_version)
            document.clear(); document.update(candidate)
        else:
            raise ValueError(f"Unsupported schema_version {declared!r}; supported inputs are 1.3.0, 1.4.0, 2.0.0, and {CURRENT_CONTRACT_VERSION}.")
    else:
        if _schema_accepts(document, v13_schema):
            source_version = "1.3.0"
        elif _schema_accepts(document, v14_schema):
            source_version = "1.4.0"
        else:
            takeaway = document.get("takeaway")
            if isinstance(takeaway, dict) and "recommendations" not in takeaway:
                source_version = "1.3.0"
            elif isinstance(takeaway, dict) and "recommendations" in takeaway:
                source_version = "1.4.0"
            else:
                raise ValueError("Cannot determine the unversioned input contract from its structure; add a valid schema_version or provide a recognized v1.3.0/v1.4.0 document.")
            _validate_legacy_draft_shape(document, source_version)

    if source_version == "1.3.0":
        takeaway = document["takeaway"]
        takeaway["recommendations"] = []
        iv = document["independent_verification"]
        field_results = iv.setdefault("field_results", [])
        migration_issue = (
            "Legacy v1.3.0 input predates Recommendations; this field remains NOT_ASSESSED "
            "until the Recommendations generation and review steps are completed."
        )
        rec_results = [x for x in field_results if x.get("field_path") == "takeaway.recommendations"]
        if rec_results:
            raise ValueError("v1.3.0 input unexpectedly contains a Recommendations verifier result; refusing ambiguous migration.")
        field_results.append({
            "field_path": "takeaway.recommendations",
            "issues": [migration_issue],
            "assessment_status": "NOT_ASSESSED",
        })
    elif source_version == "1.4.0":
        iv = document.get("independent_verification", {})
        field_results = iv.setdefault("field_results", [])
        rec_results = [x for x in field_results if x.get("field_path") == "takeaway.recommendations"]
        if len(rec_results) > 1:
            raise ValueError("Unversioned v1.4.0 input has duplicate Recommendations field results.")
        if not rec_results:
            migration_issue = "The unversioned v1.4.0 draft has no Recommendations field-level result; assessment status is unknown and requires review."
            field_results.append({
                "field_path": "takeaway.recommendations",
                "issues": [migration_issue],
                "assessment_status": "NOT_ASSESSED",
            })
        else:
            rec_result = rec_results[0]
            if "assessment_status" not in rec_result:
                rec_result["assessment_status"] = (
                    "NOT_ASSESSED" if _recommendations_were_explicitly_unassessed(rec_result) else "ASSESSED"
                )
    else:
        # Current-format drafts must carry an explicit field-assessment state.
        # Historical inference is permitted only during v1.4.0 migration.
        iv = document.get("independent_verification", {})
        field_results = iv.get("field_results", []) if isinstance(iv, dict) else []
        recommendation_results = [
            result for result in field_results if isinstance(result, dict)
            and result.get("field_path") == "takeaway.recommendations"
        ] if isinstance(field_results, list) else []
        if len(recommendation_results) > 1:
            raise ValueError("Contract 2.0.0 contains duplicate Recommendations field results.")
        if recommendation_results and recommendation_results[0].get("assessment_status") not in {"ASSESSED", "NOT_ASSESSED"}:
            raise ValueError("Contract 2.0.0 Recommendations field result must explicitly declare assessment_status as ASSESSED or NOT_ASSESSED.")
    document["schema_version"] = "2.0.0"
    return source_version


def text_match_score(verdict: str) -> int | None:
    return {
        "EXACT_MATCH": 100,
        "NORMALIZED_ONLY": 70,
        "NOT_FOUND": 0,
        "INVALID_SECTION": 0,
        "NOT_EXECUTED": None,
    }[verdict]


def composite_score(verdict: str, relevance: int) -> int:
    if verdict == "EXACT_MATCH":
        return relevance
    if verdict == "NORMALIZED_ONLY":
        return min(relevance, 89)
    return 0


def claim_verdict(text_verdict: str, composite: int, relevance: int | None) -> str:
    if text_verdict == "NOT_FOUND":
        return "QUOTE_NOT_FOUND"
    if text_verdict == "INVALID_SECTION":
        return "UNSUPPORTED"
    if text_verdict == "NOT_EXECUTED" or relevance is None:
        return "NEEDS_HUMAN_REVIEW"
    if text_verdict == "EXACT_MATCH" and composite >= 90 and relevance >= 90:
        return "SUPPORTED"
    if composite >= 75:
        return "NEEDS_HUMAN_REVIEW"
    return "UNSUPPORTED"


def claim_explanation(text_verdict: str, relevance: int | None) -> str:
    if text_verdict == "EXACT_MATCH":
        if relevance is None:
            return "Exact quotation found; semantic relevance assessment was not executed."
        if relevance >= 90:
            return f"Exact quotation match; semantic relevance {relevance}/100 meets the support threshold."
        if relevance >= 75:
            return f"Exact quotation match; semantic relevance {relevance}/100 requires human review."
        return f"Exact text match alone is insufficient; semantic relevance {relevance}/100 is below threshold."
    if text_verdict == "NORMALIZED_ONLY":
        if relevance is None:
            return "Whitespace-normalized quotation match; semantic relevance assessment was not executed."
        if relevance >= 75:
            return f"Normalized-only match; relevance {relevance}/100 cannot pass the exact-text gate."
        return f"Normalized-only match and relevance {relevance}/100; evidence does not meet the support gate."
    if text_verdict == "NOT_FOUND":
        return "Quotation absent from the declared source section."
    if text_verdict == "INVALID_SECTION":
        return "Quotation provenance cannot be checked against the declared source section."
    return "Source quotation matching was not executed; this claim requires review."


def extraction_question(data: Any, question_number: int) -> dict[str, Any]:
    """Resolve one question from list, {questions:[...]}, or single-record JSON."""
    if isinstance(data, dict) and isinstance(data.get("questions"), list):
        candidates = data["questions"]
    elif isinstance(data, list):
        candidates = data
    elif isinstance(data, dict) and "question_number" in data:
        candidates = [data]
    else:
        raise ValueError("Source extraction must be a question record, a list, or an object with a questions array.")
    matches = [x for x in candidates if isinstance(x, dict) and x.get("question_number") == question_number]
    if len(matches) != 1:
        raise ValueError(f"Expected exactly one source record for question {question_number}; found {len(matches)}.")
    record = matches[0]
    validate_extraction_question(record)
    return record


def validate_extraction_question(question: dict[str, Any]) -> None:
    required = ("question_number", "question", "correct_answers", "explanation", "links")
    missing = [k for k in required if k not in question]
    if missing:
        raise ValueError(f"Source extraction is missing required fields: {', '.join(missing)}.")
    if type(question["question_number"]) is not int or question["question_number"] < 1:
        raise ValueError("Source question_number must be a positive integer.")
    if not isinstance(question["question"], str) or not question["question"].strip():
        raise ValueError("Source question text must be a non-empty string.")
    if not isinstance(question["correct_answers"], list) or not question["correct_answers"] or not all(isinstance(x, str) and x.strip() for x in question["correct_answers"]):
        raise ValueError("Source correct_answers must be a non-empty list of non-empty strings.")
    if not isinstance(question["explanation"], str) or not question["explanation"].strip():
        raise ValueError("Source explanation must be a non-empty string.")
    if not isinstance(question["links"], list):
        raise ValueError("Source links must be an array.")
    seen_urls: set[str] = set()
    for i, link in enumerate(question["links"]):
        if not isinstance(link, dict):
            raise ValueError(f"Source link {i} must be an object.")
        url = link.get("url")
        if not isinstance(url, str) or not re.match(r"^https?://", url, re.I):
            raise ValueError(f"Source link {i} has a missing or invalid HTTP(S) URL.")
        if url in seen_urls:
            raise ValueError(f"Source extraction contains duplicate URL: {url}")
        seen_urls.add(url)
        if not isinstance(link.get("title", ""), str):
            raise ValueError(f"Source link {i} title must be a string.")
        sections = link.get("source_sections")
        if (not isinstance(sections, list) or not sections
                or not all(isinstance(x, str) for x in sections)
                or not set(sections).issubset(SOURCE_SECTIONS)
                or len(sections) != len(set(sections))):
            raise ValueError(f"Source link {i} must have unique, valid source_sections.")


def source_sections(question: dict[str, Any]) -> dict[str, str]:
    links = question.get("links", [])

    def section_links(section: str) -> str:
        return "\n".join(
            f"{item.get('title', '')} {item.get('url', '')}"
            for item in links if section in item.get("source_sections", [])
        )

    return {
        "question": question.get("question", "") + "\n" + section_links("question"),
        "correct_answer": "\n".join(question.get("correct_answers", [])) + "\n" + section_links("correct_answer"),
        "explanation": question.get("explanation", "") + "\n" + section_links("explanation"),
        "references": section_links("references"),
    }


def lookup_source_text(source: dict[str, str] | None, quotation: str, section: str) -> str:
    """Exact and whitespace-normalized quotation matching, recalculated in code."""
    if source is None:
        return "NOT_EXECUTED"
    if section not in source:
        return "INVALID_SECTION"
    source_text = source.get(section, "")
    if not isinstance(quotation, str) or not quotation:
        return "NOT_FOUND"
    if quotation in source_text:
        return "EXACT_MATCH"
    norm = lambda value: re.sub(r"\s+", " ", value).strip()
    if norm(quotation) and norm(quotation) in norm(source_text):
        return "NORMALIZED_ONLY"
    return "NOT_FOUND"


def coverage_errors(document: dict[str, Any], source_question: dict[str, Any] | None = None) -> list[str]:
    """Deterministic structure/coverage checks; does not judge semantic completeness."""
    FIELDS = fields_for(document)
    errors: list[str] = []
    takeaway = document.get("takeaway", {})
    evidence = document.get("evidence", [])
    if not isinstance(takeaway, dict):
        errors.append("takeaway must be an object.")
        takeaway = {}
    if not isinstance(evidence, list):
        return errors + ["evidence must be an array."]
    by_field = {field: [] for field in FIELDS}
    for index, record in enumerate(evidence):
        if not isinstance(record, dict):
            errors.append(f"Evidence record {index} is not an object.")
            continue
        field = record.get("field_path")
        if not isinstance(field, str) or field not in by_field:
            errors.append(f"Evidence record {index} has unsupported field_path {field!r}.")
        else:
            by_field[field].append(record)
    for field in ("takeaway.situation", "takeaway.solution"):
        value = takeaway.get(field.split(".", 1)[1])
        if not isinstance(value, str) or not value.strip():
            errors.append(f"{field} must be a non-empty string.")
        if not by_field[field]:
            errors.append(f"{field} has no claim-level evidence record.")
        elif isinstance(value, str):
            normalized_value = compact_space(value)
            for record in by_field[field]:
                claim = compact_space(record.get("claim_text", ""))
                if not claim or claim not in normalized_value:
                    errors.append(f"{field} claim {record.get('claim_id', '?')} is not represented as a source-grounded span in the takeaway sentence.")
    for field, key in (("takeaway.cs_concepts", "cs_concepts"), ("takeaway.agentic_engineering_concepts", "agentic_engineering_concepts")):
        concepts = takeaway.get(key)
        if not isinstance(concepts, list):
            errors.append(f"{field} must be an array.")
            continue
        valid_concepts = [item for item in concepts if isinstance(item, str) and item.strip()]
        if len({item.casefold() for item in valid_concepts}) != len(valid_concepts):
            errors.append(f"{field} contains duplicate concept terms.")
        for concept in concepts:
            if not isinstance(concept, str) or not concept.strip():
                errors.append(f"{field} contains a non-string or empty concept entry: {concept!r}.")
                continue
            matches = [r for r in by_field[field] if r.get("claim_text") == concept]
            if len(matches) != 1:
                errors.append(f"{field} concept {concept!r} must have exactly one matching claim record; found {len(matches)}.")
            if source_question is not None:
                source_text = "\n".join([
                    source_question.get("question", ""),
                    *source_question.get("correct_answers", []),
                    source_question.get("explanation", ""),
                ])
                if compact_space(concept).casefold() not in compact_space(source_text).casefold():
                    errors.append(f"{field} concept {concept!r} does not appear verbatim in question/answer/explanation source text.")
        concept_values = {item for item in concepts if isinstance(item, str)}
        for record in by_field[field]:
            claim_text = record.get("claim_text")
            if not isinstance(claim_text, str) or claim_text not in concept_values:
                errors.append(f"{field} has an extra evidence claim {record.get('claim_id', '?')} that does not map to an included concept.")
    cs_values = takeaway.get("cs_concepts", [])
    agentic_values = takeaway.get("agentic_engineering_concepts", [])
    if isinstance(cs_values, list) and isinstance(agentic_values, list):
        cs_terms = {compact_space(x).casefold() for x in cs_values if isinstance(x, str)}
        agentic_terms = {compact_space(x).casefold() for x in agentic_values if isinstance(x, str)}
        if cs_terms.intersection(agentic_terms):
            errors.append("takeaway.cs_concepts and takeaway.agentic_engineering_concepts contain duplicate concept terms.")
    links = takeaway.get("links")
    if not isinstance(links, list):
        errors.append("takeaway.links must be an array.")
    else:
        seen_output_urls: set[str] = set()
        for link in links:
            if not isinstance(link, dict):
                errors.append(f"takeaway.links contains a non-object link entry: {link!r}.")
                continue
            url = link.get("url", "")
            if not isinstance(url, str) or not re.match(r"^https?://", url, re.I):
                errors.append(f"takeaway.links contains an invalid HTTP(S) URL: {url!r}.")
                continue
            if url in seen_output_urls:
                errors.append(f"takeaway.links contains duplicate URL {url!r}.")
            seen_output_urls.add(url)
            matches = [r for r in by_field.get("takeaway.links", []) if isinstance(r.get("claim_text"), str) and url in r.get("claim_text", "")]
            if document.get("schema_version") != "3.0.0" and len(matches) != 1:
                errors.append(f"takeaway.links URL {url!r} must have exactly one matching evidence claim; found {len(matches)}.")
            if source_question is not None and isinstance(link, dict):
                source_link = next((x for x in source_question.get("links", []) if x.get("url") == url), None)
                if source_link is None:
                    errors.append(f"takeaway.links URL {url!r} was not present in the extracted source links.")
                elif link.get("title") != source_link.get("title") or link.get("source_sections") != source_link.get("source_sections"):
                    errors.append(f"takeaway.links URL {url!r} title/source_sections do not exactly match the extraction.")
        selected_urls = [x.get("url") for x in links if isinstance(x, dict) and isinstance(x.get("url"), str)]
        for record in by_field.get("takeaway.links", []):
            claim_text = record.get("claim_text", "")
            if not isinstance(claim_text, str) or not any(url and url in claim_text for url in selected_urls):
                errors.append(f"takeaway.links has an extra evidence claim {record.get('claim_id', '?')} that does not map to an included link.")
    recommendations = takeaway.get("recommendations")
    if not isinstance(recommendations, list):
        errors.append("takeaway.recommendations must be an array.")
    else:
        valid_recommendations = [
            item for item in recommendations
            if isinstance(item, str) and item.strip()
        ]
        if len(valid_recommendations) != len(recommendations):
            errors.append("takeaway.recommendations contains a non-string or empty recommendation.")
        normalized_recommendations = [compact_space(item).casefold() for item in valid_recommendations]
        if len(normalized_recommendations) != len(set(normalized_recommendations)):
            errors.append("takeaway.recommendations contains duplicate recommendation text.")
        for recommendation in valid_recommendations:
            matches = [
                record for record in by_field["takeaway.recommendations"]
                if record.get("claim_text") == recommendation
            ]
            if not matches:
                errors.append(
                    f"takeaway.recommendations entry {recommendation!r} has no matching claim-level evidence record."
                )
        for record in by_field["takeaway.recommendations"]:
            claim_text = record.get("claim_text")
            if not isinstance(claim_text, str) or claim_text not in valid_recommendations:
                errors.append(
                    f"takeaway.recommendations has an extra evidence claim {record.get('claim_id', '?')} "
                    "that does not map to an included recommendation."
                )
            classification = record.get("recommendation_classification")
            if classification not in RECOMMENDATION_CLASSIFICATIONS:
                errors.append(
                    f"takeaway.recommendations claim {record.get('claim_id', '?')} has invalid or missing classification {classification!r}."
                )
            if record.get("quotation_source") != "explanation":
                errors.append(
                    f"takeaway.recommendations claim {record.get('claim_id', '?')} must cite only the correct-answer explanation section."
                )
            if record.get("claim_type") != "recommendation":
                errors.append(
                    f"takeaway.recommendations claim {record.get('claim_id', '?')} must use claim_type 'recommendation'."
                )

    ids = [r.get("claim_id") for r in evidence if isinstance(r, dict)]
    if any(not isinstance(x, str) or not x.strip() for x in ids):
        errors.append("Every evidence record must have a non-empty claim_id.")
    valid_ids = [x for x in ids if isinstance(x, str) and x.strip()]
    if len(valid_ids) != len(set(valid_ids)):
        errors.append("Evidence claim_id values must be unique within the question.")
    if document.get("schema_version") == "3.0.0":
        errors.extend(provenance_errors(document, source_question))
    return errors


def field_verdict_from_claims(claims: list[dict[str, Any]], issues: list[str], missing: bool) -> tuple[str, int, str]:
    # Deterministic evidence defects remain visible even if semantic review is incomplete.
    if any(x["verification"]["verdict"] == "QUOTE_NOT_FOUND" for x in claims):
        scores = [int(x["verification"]["score"]) for x in claims]
        return "QUOTE_NOT_FOUND", min(scores) if scores else 0, "At least one quotation is absent from its declared source section."
    if any(x["verification"]["verdict"] == "UNSUPPORTED" for x in claims):
        scores = [int(x["verification"]["score"]) for x in claims]
        return "UNSUPPORTED", min(scores) if scores else 0, "At least one claim is unsupported by its declared evidence."
    if missing:
        return "NEEDS_HUMAN_REVIEW", 0, "Verification data is incomplete; this field cannot be accepted."
    if not claims:
        if issues:
            return "NEEDS_HUMAN_REVIEW", 0, "The verifier reported a field-level issue despite there being no claim records."
        return "SUPPORTED", 100, "The verifier found no relevant entries or material omissions in this empty field."
    verdicts = [x["verification"]["verdict"] for x in claims]
    scores = [int(x["verification"]["score"]) for x in claims]
    score = min(scores)
    if "QUOTE_NOT_FOUND" in verdicts:
        verdict = "QUOTE_NOT_FOUND"
    elif "UNSUPPORTED" in verdicts:
        verdict = "UNSUPPORTED"
    elif "NEEDS_HUMAN_REVIEW" in verdicts or issues:
        verdict = "NEEDS_HUMAN_REVIEW"
        score = min(score, 89)
    else:
        verdict = "SUPPORTED"
    if issues:
        explanation = f"{len(claims)} claim(s) assessed; material field issue(s): {' '.join(issues)}"
    else:
        counts = {name: verdicts.count(name) for name in CLAIM_VERDICTS}
        explanation = (
            f"{counts['SUPPORTED']}/{len(claims)} claims supported; "
            f"{counts['NEEDS_HUMAN_REVIEW']} require review; "
            f"{counts['UNSUPPORTED']} unsupported; {counts['QUOTE_NOT_FOUND']} quotation(s) not found."
        )
    return verdict, score, explanation


def overall_status(field_results: list[dict[str, Any]], complete: bool, execution_mode: str) -> str:
    verdicts = [x["verdict"] for x in field_results]
    if any(v in {"UNSUPPORTED", "QUOTE_NOT_FOUND"} for v in verdicts):
        return "FAIL"
    if not complete:
        return "NOT_EXECUTED"
    if any(v == "NEEDS_HUMAN_REVIEW" for v in verdicts):
        return "NEEDS_HUMAN_REVIEW"
    if execution_mode != "INDEPENDENT_AGENT":
        return "NEEDS_HUMAN_REVIEW"
    if len(field_results) == len(FIELDS) and all(v == "SUPPORTED" and x["score"] >= 90 for v, x in zip(verdicts, field_results)):
        return "PASS"
    return "NEEDS_HUMAN_REVIEW"


def finalize_document(document: dict[str, Any], source_question: dict[str, Any] | None = None,
                      execution_mode: str | None = None) -> dict[str, Any]:
    FIELDS = fields_for(document)
    if not isinstance(document, dict):
        raise ValueError("Input evidence draft must be a JSON object.")
    takeaway = document.get("takeaway")
    if not isinstance(takeaway, dict):
        raise ValueError("Input draft is missing the takeaway object.")
    prepare_document_contract(document)
    takeaway = document.get("takeaway")
    if not isinstance(takeaway, dict):
        raise ValueError("Input draft is missing the takeaway object.")
    evidence = document.get("evidence")
    if not isinstance(evidence, list):
        raise ValueError("Input draft is missing the evidence array.")
    if source_question is not None:
        validate_extraction_question(source_question)
        if document.get("question_number") != source_question.get("question_number"):
            raise ValueError("Draft question_number does not match the source extraction question_number.")
        source = source_sections(source_question)
    else:
        source = None

    iv = document.setdefault("independent_verification", {})
    if not isinstance(iv, dict):
        raise ValueError("independent_verification must be an object.")
    mode = execution_mode or iv.get("execution_mode", "NOT_EXECUTED")
    if mode not in EXECUTION_MODES:
        mode = "NOT_EXECUTED"
    raw_field_results = iv.get("field_results", [])
    if not isinstance(raw_field_results, list):
        raw_field_results = []
    raw_by_path: dict[str, dict[str, Any]] = {}
    for result in raw_field_results:
        if not isinstance(result, dict):
            continue
        path = result.get("field_path")
        if path in FIELDS:
            if path in raw_by_path:
                raise ValueError(f"Duplicate verifier field result: {path}")
            raw_by_path[path] = result

    claim_ids = [r.get("claim_id") for r in evidence if isinstance(r, dict)]
    if len(claim_ids) != len(evidence) or any(not isinstance(x, str) or not x.strip() for x in claim_ids):
        raise ValueError("Every evidence record must have a non-empty claim_id.")
    if len(set(claim_ids)) != len(claim_ids):
        raise ValueError("Evidence claim_id values must be unique within the question.")

    any_semantic_missing = False
    final_field_claims: dict[str, list[dict[str, Any]]] = {field: [] for field in FIELDS}
    for record in evidence:
        if not isinstance(record, dict):
            raise ValueError("Every evidence record must be an object.")
        path = record.get("field_path")
        if path not in FIELDS:
            raise ValueError(f"Unsupported evidence field_path: {path!r}")
        details_in = record.get("verification_details")
        details_in = details_in if isinstance(details_in, dict) else {}
        text_verdict = lookup_source_text(source, record.get("quotation", ""), record.get("quotation_source", ""))

        semantic_status = details_in.get("semantic_status", "NOT_EXECUTED")
        relevance = details_in.get("relevance_score")
        relevance_explanation = details_in.get("relevance_explanation")
        semantic_valid = (
            semantic_status == "EXECUTED"
            and type(relevance) is int and 0 <= relevance <= 100
            and isinstance(relevance_explanation, str)
            and 0 < len(compact_space(relevance_explanation).split()) <= 25
        )
        if not semantic_valid:
            any_semantic_missing = True
            if semantic_status == "EXECUTED":
                semantic_status = "INVALID_RESULT"
            else:
                semantic_status = "NOT_EXECUTED"
            relevance = None
            if not isinstance(relevance_explanation, str) or not relevance_explanation.strip():
                relevance_explanation = "Semantic relevance assessment was not executed or returned an invalid result."
        else:
            relevance_explanation = compact_space(relevance_explanation)

        record["verification_details"] = {
            "text_match_verdict": text_verdict,
            "relevance_score": relevance,
            "relevance_explanation": relevance_explanation,
            "semantic_status": semantic_status,
        }
        composite = composite_score(text_verdict, relevance) if semantic_valid else 0
        verdict = claim_verdict(text_verdict, composite, relevance if semantic_valid else None)
        record["verification"] = {
            "verdict": verdict,
            "score": composite,
            "explanation": claim_explanation(text_verdict, relevance if semantic_valid else None),
        }
        final_field_claims[path].append(record)

    structural_errors = coverage_errors(document, source_question)
    if document.get("schema_version") == "3.0.0" and structural_errors:
        raise ValueError("Structural audit failed: " + "; ".join(structural_errors))
    final_field_results: list[dict[str, Any]] = []
    for path in FIELDS:
        raw = raw_by_path.get(path)
        raw_issues = raw.get("issues") if raw else None
        if not isinstance(raw_issues, list) or not all(isinstance(x, str) for x in raw_issues):
            issues = ["Verifier field result is missing a valid issues array."]
            field_record_missing = True
        else:
            issues = [compact_space(x) for x in raw_issues if compact_space(x)]
            field_record_missing = False
        issues.extend(x for x in structural_errors if path.split(".", 1)[1] in x and x not in issues)
        claims = final_field_claims[path]
        field_value = takeaway.get(path.removeprefix("takeaway."))
        if claims and any(x["verification_details"]["semantic_status"] != "EXECUTED" for x in claims):
            claim_missing = True
        else:
            claim_missing = False
        recommendation_assessment_missing = (
            path == "takeaway.recommendations"
            and raw is not None
            and raw.get("assessment_status") == "NOT_ASSESSED"
        )
        if recommendation_assessment_missing:
            issues.append("Recommendations identification has not been assessed; generate and review this field before acceptance.")
            claim_missing = True
        if not claims and field_value not in ([], None):
            issues.append("Non-empty field has no corresponding claim-level evidence records.")
            claim_missing = True
        missing = field_record_missing or claim_missing or source is None
        verdict, score, explanation = field_verdict_from_claims(claims, issues, missing)
        iv.setdefault("field_results", [])
        # The final field results below replace the model's staging results.
        iv.setdefault("execution_mode", mode)
        # Build from deterministic claim results and validated model issue list.
        if field_record_missing:
            explanation = "No valid field-level verifier result was returned; this field requires review."
        field_result = {
            "field_path": path,
            "verdict": verdict,
            "score": score,
            "explanation": explanation,
            "issues": list(dict.fromkeys(issues)),
        }
        if path == "takeaway.recommendations":
            requested_assessment_status = raw.get("assessment_status") if raw else None
            if requested_assessment_status not in {"ASSESSED", "NOT_ASSESSED"}:
                requested_assessment_status = "ASSESSED" if raw is not None else "NOT_ASSESSED"
            field_result["assessment_status"] = requested_assessment_status
        final_field_results.append(field_result)

    field_results = final_field_results
    field_records_complete = all(path in raw_by_path and isinstance(raw_by_path[path].get("issues"), list) for path in FIELDS)
    source_lookup_complete = source is not None and all(
        r["verification_details"]["text_match_verdict"] != "NOT_EXECUTED" for r in evidence
    )
    semantic_complete = not any_semantic_missing
    assessment_complete = all(
        item.get("assessment_status") == "ASSESSED"
        for item in field_results if item.get("field_path") == "takeaway.recommendations"
    )
    structural_complete = not structural_errors
    complete = (
        field_records_complete and source_lookup_complete and semantic_complete
        and assessment_complete and structural_complete and mode != "NOT_EXECUTED"
    )
    status = overall_status(field_results, complete, mode)
    iv["executed"] = (
        semantic_complete and field_records_complete and source_lookup_complete
        and assessment_complete and mode != "NOT_EXECUTED"
    )
    iv["execution_mode"] = mode
    iv["status"] = status
    iv["field_results"] = field_results

    field_scores = [x["score"] for x in field_results]
    overall_score = min(field_scores) if field_scores else 0
    overall_verdict = "PASS" if status == "PASS" else ("FAIL" if status == "FAIL" else "NEEDS_HUMAN_REVIEW")
    supported = sum(x["verdict"] == "SUPPORTED" for x in field_results)
    review = sum(x["verdict"] == "NEEDS_HUMAN_REVIEW" for x in field_results)
    unsupported = sum(x["verdict"] in {"UNSUPPORTED", "QUOTE_NOT_FOUND"} for x in field_results)
    document["overall_verification"] = {
        "verdict": overall_verdict,
        "score": overall_score,
        "human_review_required": overall_verdict != "PASS",
        "summary": (
            f"Fields: {supported} supported, {review} needing review, {unsupported} unsupported/quotation-not-found; "
            f"verification status: {status}; execution mode: {mode}."
        ),
    }
    return document


def render_takeaways_md(document: dict[str, Any]) -> str:
    qn = document["question_number"]
    takeaway = document["takeaway"]
    results = {x["field_path"]: x for x in document["independent_verification"]["field_results"]}
    lines = [f"# Question {qn}", ""]
    for key, title in [
        ("situation", "Situation"), ("solution", "Solution"),
        ("cs_concepts", "CS Concepts"),
        ("agentic_engineering_concepts", "Agentic Engineering Concepts"),
        ("recommendations", "Recommendations"),
        ("links", "Links"),
    ]:
        lines.extend([f"## {title}", ""])
        value = takeaway.get(key, [])
        if isinstance(value, list):
            if key == "links":
                if value:
                    for link in value:
                        sections = ", ".join(link.get("source_sections", []))
                        lines.append(f"- [{link.get('title', link['url'])}]({link['url']}) (source: {sections})")
                else:
                    lines.append("- None")
            elif key == "recommendations":
                supported = [
                    record for record in document.get("evidence", [])
                    if record.get("field_path") == "takeaway.recommendations"
                    and record.get("verification", {}).get("verdict") == "SUPPORTED"
                    and record.get("verification_details", {}).get("semantic_status") == "EXECUTED"
                    and record.get("verification_details", {}).get("text_match_verdict") == "EXACT_MATCH"
                    and record.get("recommendation_classification") in RECOMMENDATION_CLASSIFICATIONS
                    and isinstance(record.get("verification", {}).get("score"), (int, float))
                    and record.get("verification", {}).get("score") >= 90
                ]
                grouped: dict[str, dict[str, Any]] = {}
                for record in supported:
                    text = record.get("claim_text", "")
                    norm = compact_space(text).casefold()
                    if not norm:
                        continue
                    item = grouped.setdefault(norm, {"text": text, "classes": []})
                    classification = record.get("recommendation_classification")
                    if classification in RECOMMENDATION_CLASSIFICATIONS and classification not in item["classes"]:
                        item["classes"].append(classification)
                lines.extend([
                    "| Recommendation | Classification |",
                    "|---|---|",
                ])
                if grouped:
                    for item in grouped.values():
                        classes = item["classes"]
                        mandatory = [x for x in classes if x in MANDATORY_RECOMMENDATION_CLASSIFICATIONS]
                        # When a conditional claim duplicates a mandatory claim, show only the mandatory classification.
                        displayed = mandatory or [x for x in classes if x in CONDITIONAL_RECOMMENDATION_CLASSIFICATIONS]
                        escaped_text = item['text'].replace('|', '\\|')
                        lines.append(f"| {escaped_text} | {', '.join(f'`{x}`' for x in displayed)} |")
                else:
                    recommendation_result = results.get("takeaway.recommendations", {})
                    recommendation_records = [
                        record for record in document.get("evidence", [])
                        if record.get("field_path") == "takeaway.recommendations"
                    ]
                    if recommendation_result.get("assessment_status") == "NOT_ASSESSED":
                        empty_message = "Not assessed."
                    elif not recommendation_records and recommendation_result.get("verdict") == "SUPPORTED":
                        empty_message = "No recommendations identified."
                    elif not recommendation_records:
                        empty_message = "No verified recommendations."
                    else:
                        empty_message = "No verified recommendations."
                    lines.append(f"| {empty_message} | N/A |")
            else:
                lines.extend([f"- {item}" for item in value] or ["- None"])
        else:
            lines.append(str(value))
        if key == "links":
            lines.append("")
            continue
        field = results.get(f"takeaway.{key}", {})
        lines.extend(["", f"Verification: **{field.get('verdict', 'NOT_EXECUTED')}** ({field.get('score', 0)}/100)", ""])
    ov = document["overall_verification"]
    iv = document["independent_verification"]
    lines.extend([
        "## Overall Verification", "",
        f"**{ov['verdict']}** ({ov['score']}/100): {ov['summary']}",
        f"Execution mode: **{iv.get('execution_mode', 'NOT_EXECUTED')}**", "",
    ])
    return "\n".join(lines)


def render_evidence_md(document: dict[str, Any]) -> str:
    qn = document["question_number"]
    iv = document["independent_verification"]
    ov = document["overall_verification"]
    field_results = {x["field_path"]: x for x in iv.get("field_results", [])}
    lines = [
        f"# Question {qn}", "", "## Evidence Audit", "",
        f"Overall verdict: **{ov['verdict']}** (score {ov['score']}/100)",
        f"Verification status: **{iv['status']}** (executed: {str(iv['executed']).lower()})",
        f"Execution mode: **{iv.get('execution_mode', 'NOT_EXECUTED')}**", "",
    ]
    for path in fields_for(document):
        fr = field_results.get(path, {})
        lines.extend([
            f"## Field: {FIELD_LABELS[path]}", "",
            f"Verdict: **{fr.get('verdict', 'NOT_EXECUTED')}** (score {fr.get('score', 0)}/100)",
            f"Explanation: {fr.get('explanation', 'No verifier result returned.')}",
        ])
        if fr.get("issues"):
            lines.append("Issues:")
            lines.extend([f"- {issue}" for issue in fr["issues"]])
        field_records = [r for r in document.get("evidence", []) if r.get("field_path") == path]
        if not field_records:
            lines.extend(["", "No claim-level evidence records.", ""])
        for record in field_records:
            verification = record.get("verification", {})
            details = record.get("verification_details", {})
            text_verdict = details.get("text_match_verdict", "NOT_EXECUTED")
            relevance_score = details.get("relevance_score")
            relevance_text = f"{relevance_score}/100" if relevance_score is not None else "N/A"
            relevance_explanation = details.get("relevance_explanation", "Not available.")
            tm_score = text_match_score(text_verdict)
            tm_text = f"{tm_score}/100" if tm_score is not None else "N/A"
            quote_lines = record.get("quotation", "").splitlines() or [""]
            lines.extend([
                "", f"### Claim {record.get('claim_id', 'unknown')}", "",
                f"- Claim: {record.get('claim_text', '')}",
                f"- Claim type: {record.get('claim_type', '')}",
                "- Quotation:",
                *[f"  > {line}" for line in quote_lines],
                f"- Quotation source: `{record.get('quotation_source', '')}`",
                f"- Text match: **{text_verdict}** (derived score: {tm_text})",
                f"- Semantic status: **{details.get('semantic_status', 'NOT_EXECUTED')}**",
                f"- Semantic relevance: **{relevance_text}**",
                f"- Relevance explanation: {relevance_explanation}",
                f"- Composite score: **{verification.get('score', 0)}**/100",
                f"- Final verdict: **{verification.get('verdict', 'NOT_EXECUTED')}**",
                f"- Final explanation: {verification.get('explanation', 'Not available.')}",
            ])
        lines.append("")
    if document.get("schema_version") == "3.0.0":
        metadata = document["link_extraction"]
        lines.extend(["## Source Links", "", "Deterministic extraction; no semantic score.",
                      f"Question character range: [{metadata['question_start']}, {metadata['question_end']})", ""])
        lines.extend(f"- [{x['title']}]({x['url']})" for x in document['takeaway']['links'])
        lines.append("")
    return "\n".join(lines)


def validate_final_document(document: dict[str, Any], schema_path: Path) -> None:
    version = document.get("schema_version")
    if version == "2.0.0":
        schema_path = Path(__file__).with_name("schemas") / "takeaway_output_v2.0.0.schema.json"
    elif version != "3.0.0":
        raise ValueError(f"Unsupported finalized evidence version: {version}")
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    FIELDS = fields_for(document)
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    errors = sorted(validator.iter_errors(document), key=lambda e: list(e.absolute_path))
    if errors:
        detail = "\n".join(f"/{'/'.join(map(str, e.absolute_path))}: {e.message}" for e in errors[:20])
        raise ValueError(f"Final evidence JSON failed schema validation:\n{detail}")
    for index, record in enumerate(document["evidence"]):
        if "verification_details" not in record:
            raise ValueError(f"Evidence record {index} lacks its mandatory verification_details breakdown.")
    expected_fields = set(FIELDS)
    actual_fields = [item.get("field_path") for item in document["independent_verification"]["field_results"]]
    if len(actual_fields) != len(FIELDS) or set(actual_fields) != expected_fields:
        raise ValueError("Final JSON must contain exactly one field result for each required semantic field.")

    if version == "3.0.0":
        errors = provenance_errors(document)
        if errors:
            raise ValueError("; ".join(errors))


def execution_matrix_question(document: dict[str, Any]) -> dict[str, Any]:
    """Derive one matrix row only from a finalized evidence document."""
    evidence = document.get("evidence", [])
    if not isinstance(evidence, list):
        raise ValueError("Finalized evidence must contain an evidence array for matrix generation.")
    claim_ids = [record.get("claim_id") for record in evidence if isinstance(record, dict)]
    if len(claim_ids) != len(evidence) or any(not isinstance(value, str) or not value.strip() for value in claim_ids):
        raise ValueError("Execution matrix evidence contains a missing or invalid claim_id.")
    if len(claim_ids) != len(set(claim_ids)):
        raise ValueError(f"Execution matrix input contains duplicate claim_id values for question {document.get('question_number')}.")
    details = [record.get("verification_details", {}) for record in evidence if isinstance(record, dict)]
    verifications = [record.get("verification", {}) for record in evidence if isinstance(record, dict)]
    return {
        "question_number": document["question_number"],
        "claim_count": len(evidence),
        "exact_match_count": sum(x.get("text_match_verdict") == "EXACT_MATCH" for x in details),
        "semantic_checks_completed": sum(x.get("semantic_status") == "EXECUTED" for x in details),
        "supported_claim_count": sum(x.get("verdict") == "SUPPORTED" for x in verifications),
        "score": document["overall_verification"]["score"],
        "execution_mode": document["independent_verification"]["execution_mode"],
        "overall_verdict": document["overall_verification"]["verdict"],
    }


def build_execution_matrix(documents: list[dict[str, Any]]) -> dict[str, Any]:
    """Build and validate the canonical typed execution matrix."""
    rows = [execution_matrix_question(document) for document in documents]
    rows.sort(key=lambda row: row["question_number"])
    numbers = [row["question_number"] for row in rows]
    if len(numbers) != len(set(numbers)):
        raise ValueError("Execution matrix input contains duplicate question_number values.")
    matrix = {"schema_version": "1.0.0", "questions": rows}
    schema_path = Path(__file__).with_name("execution_matrix.schema.json")
    validate_execution_matrix(matrix, schema_path)
    return matrix


def validate_execution_matrix(matrix: dict[str, Any], schema_path: Path) -> None:
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema)
    errors = sorted(validator.iter_errors(matrix), key=lambda error: list(error.absolute_path))
    if errors:
        details = "\n".join(f"/{'/'.join(map(str, error.absolute_path))}: {error.message}" for error in errors[:20])
        raise ValueError(f"Execution matrix failed schema validation:\n{details}")
    numbers = [row["question_number"] for row in matrix["questions"]]
    if len(numbers) != len(set(numbers)):
        raise ValueError("Execution matrix contains duplicate question_number values.")
    if numbers != sorted(numbers):
        raise ValueError("Execution matrix questions must be sorted by question_number.")
    for row in matrix["questions"]:
        total = row["claim_count"]
        for key in ("exact_match_count", "semantic_checks_completed", "supported_claim_count"):
            if row[key] > total:
                raise ValueError(f"Execution matrix {key} cannot exceed claim_count for question {row['question_number']}.")


def render_execution_matrix_md(matrix: dict[str, Any]) -> str:
    """Render the concise one-row-per-question view of canonical matrix data."""
    lines = [
        "| Question | Claims | Exact matches | Semantic checks | Supported claims | Score | Verification mode | Overall verdict |",
        "|---:|---:|---:|---:|---:|---:|---|---|",
    ]
    for row in matrix["questions"]:
        total = row["claim_count"]
        lines.append(
            f"| {row['question_number']} | {total} | "
            f"{row['exact_match_count']}/{total} | "
            f"{row['semantic_checks_completed']}/{total} | "
            f"{row['supported_claim_count']}/{total} | "
            f"{row['score']}/100 | `{row['execution_mode']}` | `{row['overall_verdict']}` |"
        )
    return "\n".join(lines) + "\n"


def write_execution_matrix(documents: list[dict[str, Any]], matrix_path: Path) -> dict[str, Any]:
    matrix = build_execution_matrix(documents)
    matrix_path.parent.mkdir(parents=True, exist_ok=True)
    matrix_path.write_text(json.dumps(matrix, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return matrix


def load_json(path: str) -> Any:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def migrate_command(args: argparse.Namespace) -> int:
    document = load_json(args.input)
    source_version = prepare_document_contract(document)
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(document, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    result = {
        "question_number": document.get("question_number"),
        "source_contract_version": source_version,
        "target_contract_version": document["schema_version"],
        "migration_stage": "STRUCTURAL_DRAFT_ONLY",
        "recommendations_assessment_status": next((
            item.get("assessment_status") for item in document.get("independent_verification", {}).get("field_results", [])
            if isinstance(item, dict) and item.get("field_path") == "takeaway.recommendations"
        ), "NOT_ASSESSED"),
        "output": str(output_path),
        "next_step": "Generate or assess Recommendations as required, run field verification, then finalize against the original extraction.",
    }
    print(json.dumps(result, ensure_ascii=False))
    return 0


def finalize_command(args: argparse.Namespace) -> int:
    input_path, output_path = Path(args.input), Path(args.output)
    document = load_json(str(input_path))
    qn = document.get("question_number")
    source_question = extraction_question(load_json(args.source), qn) if args.source else None
    document = finalize_document(document, source_question, args.execution_mode)
    schema_path = Path(args.schema)
    validate_final_document(document, schema_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(document, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if args.takeaways_md:
        path = Path(args.takeaways_md); path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(render_takeaways_md(document), encoding="utf-8")
    if args.evidence_md:
        path = Path(args.evidence_md); path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(render_evidence_md(document), encoding="utf-8")
    # Legacy matrix output is opt-in for historical consumers only.
    matrix_path = Path(args.matrix) if args.matrix else None
    matrix = write_execution_matrix([document], matrix_path) if matrix_path else None
    print(json.dumps({
        "question_number": qn,
        "evidence_claims": len(document["evidence"]),
        "verification_status": document["independent_verification"]["status"],
        "execution_mode": document["independent_verification"]["execution_mode"],
        "overall_verification": document["overall_verification"]["verdict"],
        "evidence_json": str(output_path),
        "takeaways_md": args.takeaways_md,
        "evidence_md": args.evidence_md,
        "execution_matrix_json": str(matrix_path) if matrix_path else None,
        "execution_matrix": matrix,
    }, ensure_ascii=False))
    return 0


def audit_command(args: argparse.Namespace) -> int:
    document = load_json(args.input)
    source_contract_version = prepare_document_contract(document)
    qn = document.get("question_number")
    source_question = extraction_question(load_json(args.source), qn)
    src = source_sections(source_question)
    matches = Counter(lookup_source_text(src, r.get("quotation", ""), r.get("quotation_source", "")) for r in document.get("evidence", []) if isinstance(r, dict))
    errors = coverage_errors(document, source_question)
    summary = {
        "question_number": qn,
        "source_contract_version": source_contract_version,
        "target_contract_version": document["schema_version"],
        "claim_count": len(document.get("evidence", [])),
        "source_match_counts": {k: matches.get(k, 0) for k in sorted(TEXT_MATCH_VERDICTS)},
        "structural_coverage_errors": errors,
        "source_match_complete": matches.get("NOT_EXECUTED", 0) == 0,
        "audit_pass": not errors and matches.get("NOT_FOUND", 0) == 0 and matches.get("INVALID_SECTION", 0) == 0 and matches.get("NOT_EXECUTED", 0) == 0,
    }
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0 if summary["audit_pass"] else 2


def aggregate_command(args: argparse.Namespace) -> int:
    documents = [load_json(p) for p in args.inputs]
    if not documents:
        raise ValueError("At least one finalized per-question evidence JSON is required.")
    schema_path = Path(__file__).with_name("takeaway_output_schema.json")
    for document in documents:
        validate_final_document(document, schema_path)
    documents.sort(key=lambda x: x["question_number"])
    question_numbers = [d["question_number"] for d in documents]
    if len(set(question_numbers)) != len(question_numbers):
        raise ValueError("Aggregate input contains duplicate question_number values.")
    statuses = [d["overall_verification"]["verdict"] for d in documents]
    verdict = "FAIL" if "FAIL" in statuses else ("NEEDS_HUMAN_REVIEW" if "NEEDS_HUMAN_REVIEW" in statuses else "PASS")
    score = min(d["overall_verification"]["score"] for d in documents)
    counts = {s: statuses.count(s) for s in ("PASS", "NEEDS_HUMAN_REVIEW", "FAIL")}
    aggregate = {
        "question_count": len(documents), "questions": documents,
        "overall_verification": {
            "verdict": verdict, "score": score, "human_review_required": verdict != "PASS",
            "summary": f"{counts['PASS']} PASS, {counts['NEEDS_HUMAN_REVIEW']} NEEDS_HUMAN_REVIEW, {counts['FAIL']} FAIL across {len(documents)} question(s).",
        },
    }
    output_path, markdown_path, summary_path = Path(args.output), Path(args.markdown), Path(args.summary)
    matrix_path = Path(args.matrix) if args.matrix else output_path.parent / "execution_matrix.json"
    for path in (output_path, markdown_path, summary_path, matrix_path): path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(aggregate, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    all_md = ["# Aggregated Evidence Audit", "", aggregate["overall_verification"]["summary"], ""]
    for document in documents: all_md.extend([render_evidence_md(document), "\n---\n"])
    markdown_path.write_text("\n".join(all_md), encoding="utf-8")
    matrix = write_execution_matrix(documents, matrix_path)
    # Keep the existing summary path, but replace the duplicative status report with the matrix view.
    summary_path.write_text("# Execution Matrix\n\n" + render_execution_matrix_md(matrix), encoding="utf-8")
    print(json.dumps({
        "question_count": len(documents), "verdict": verdict,
        "all_evidence_json": args.output, "all_evidence_md": args.markdown,
        "execution_matrix_json": str(matrix_path), "verification_summary_md": args.summary,
        "execution_matrix": matrix,
    }, ensure_ascii=False))
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    migrate = sub.add_parser("migrate", help="recognize a v1.3.0/v1.4.0 draft and structurally upgrade it to contract 2.0.0")
    migrate.add_argument("--input", required=True)
    migrate.add_argument("--output", required=True)
    migrate.set_defaults(func=migrate_command)
    finalize = sub.add_parser("finalize", help="derive scores/verdicts and render one question's artifacts")
    finalize.add_argument("--input", required=True)
    finalize.add_argument("--source", help="source extraction JSON; required for a real text-match verdict")
    finalize.add_argument("--output", required=True)
    finalize.add_argument("--schema", default=str(Path(__file__).with_name("takeaway_output_schema.json")))
    finalize.add_argument("--execution-mode", choices=sorted(EXECUTION_MODES), help="verification runtime that actually ran")
    finalize.add_argument("--takeaways-md")
    finalize.add_argument("--evidence-md")
    finalize.add_argument("--matrix", help="optional legacy execution_matrix.json output")
    finalize.set_defaults(func=finalize_command)
    audit = sub.add_parser("audit", help="deterministically check source quotations and claim coverage")
    audit.add_argument("--input", required=True)
    audit.add_argument("--source", required=True)
    audit.set_defaults(func=audit_command)
    aggregate = sub.add_parser("aggregate", help="aggregate finalized question files and render batch reports")
    aggregate.add_argument("--inputs", nargs="+", required=True)
    aggregate.add_argument("--output", required=True)
    aggregate.add_argument("--markdown", required=True)
    aggregate.add_argument("--summary", required=True, help="Markdown execution matrix view (one row per question)")
    aggregate.add_argument("--matrix", help="canonical execution_matrix.json; defaults to the aggregate JSON directory")
    aggregate.set_defaults(func=aggregate_command)
    args = parser.parse_args()
    try:
        return args.func(args)
    except (OSError, json.JSONDecodeError, ValueError, KeyError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())

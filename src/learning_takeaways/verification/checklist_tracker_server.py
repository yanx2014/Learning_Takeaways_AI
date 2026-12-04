#!/usr/bin/env python3
"""MCP stdio server for the per-question checklist tracker and exact source text lookup.
State is process-local and intentionally resets to empty on server restart.
"""
from __future__ import annotations
import json, re, sys
from pathlib import Path
from typing import Any
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))

TRACKED = ["situation", "solution", "cs_concepts", "agentic_engineering_concepts",
            "recommendations", "links", "evidence_quotations", "independent_verification",
            "takeaway_markdown", "evidence_markdown", "evidence_json", "execution_matrix"]
CHECKLIST_TRACKER: dict[str, Any] = {"question_number": None, **{k: "" for k in TRACKED}}

# Pure logic is separated so tests can run without the MCP package.
def reset_tracker(question_number: int | None = None):
    if question_number is not None and (type(question_number) is not int or question_number < 0):
        raise ValueError("question_number must be a positive question number or 0 for idle reset.")
    global CHECKLIST_TRACKER
    CHECKLIST_TRACKER = {"question_number": question_number, **{k: "" for k in TRACKED}}
    return dict(CHECKLIST_TRACKER)

def _get_field(partial: dict, key: str):
    t = partial.get("takeaway", partial)
    return t.get(key) if isinstance(t, dict) else None

def _records_for(partial: dict, key: str):
    path = f"takeaway.{key}"
    ev = partial.get("evidence", [])
    return [x for x in ev if isinstance(x, dict) and x.get("field_path") == path]

def _source_sections(question_data: dict):
    links = question_data.get("links", [])
    def section_links(section):
        return "\n".join(f"{l.get('title','')} {l.get('url','')}" for l in links if section in l.get("source_sections", []))
    return {"question": question_data.get("question", "") + "\n" + section_links("question"),
            "correct_answer": "\n".join(question_data.get("correct_answers", [])) + "\n" + section_links("correct_answer"),
            "explanation": question_data.get("explanation", "") + "\n" + section_links("explanation"),
            "references": section_links("references")}

def _has_evidence(partial: dict, key: str, src: dict) -> bool:
    value = _get_field(partial, key)
    records = _records_for(partial, key)
    if key in {"situation", "solution"}:
        # Claim paraphrases need not be literal substrings of the final field.
        # This tracker verifies structure only; semantic coverage is reviewed by the field verifier.
        if not isinstance(value, str) or not value.strip() or not records: return False
        return all(_valid_record(r, src) for r in records)
    if key in {"cs_concepts", "agentic_engineering_concepts"}:
        if not isinstance(value, list): return False
        if not value: return True
        if len(set(value)) != len(value): return False
        return all(any(r.get("claim_text") == concept and _valid_record(r, src) for r in records) for concept in value)
    if key == "recommendations":
        iv = partial.get("independent_verification", {})
        field_results = iv.get("field_results", []) if isinstance(iv, dict) else []
        rec_results = [row for row in field_results if isinstance(row, dict) and row.get("field_path") == "takeaway.recommendations"]
        if len(rec_results) != 1: return False
        rec_result = rec_results[0]
        assessment_status = rec_result.get("assessment_status")
        if assessment_status != "ASSESSED": return False
        legacy_issues = " ".join(str(x).casefold() for x in rec_result.get("issues", []) if isinstance(x, str))
        if any(marker in legacy_issues for marker in ("predates recommendations", "not been assessed", "must be generated and assessed")): return False
        if not isinstance(value, list) or not all(isinstance(item, str) and item.strip() for item in value): return False
        normalized = [re.sub(r"\s+", " ", item).strip().casefold() for item in value]
        if len(normalized) != len(set(normalized)): return False
        allowed = {
            "ANTHROPIC_RECOMMENDATION", "DOCUMENTATION_GUIDANCE",
            "DOCUMENTATION_GUIDANCE_AND_ANTHROPIC_RECOMMENDATION",
            "DOCUMENTATION_BASED_PRACTICE", "PRACTICAL_GUIDANCE",
        }
        for recommendation in value:
            matches = [r for r in records if r.get("claim_text") == recommendation]
            if not matches: return False
        return all(
            r.get("claim_text") in value
            and r.get("recommendation_classification") in allowed
            and r.get("quotation_source") == "explanation"
            and r.get("claim_type") == "recommendation"
            and _valid_record(r, src)
            for r in records
        )
    if key == "links":
        if partial.get("schema_version") == "3.0.0":
            from learning_takeaways.extraction.question_links import provenance_errors
            return isinstance(value,list) and not provenance_errors(partial)
        if not isinstance(value, list): return False
        if not value: return True
        seen = set()
        for link in value:
            if not isinstance(link, dict) or not re.match(r"^https?://", link.get("url", ""), re.I): return False
            if link["url"] in seen: return False
            seen.add(link["url"])
            if not link.get("source_sections") or not set(link["source_sections"]).issubset({"question", "correct_answer", "explanation", "references"}): return False
            if not all(link["url"] in src.get(s, "") or link.get("title", "") in src.get(s, "") for s in link["source_sections"]): return False
            records = _records_for(partial, "links")
            if not any((link["url"] in r.get("claim_text", "") or link.get("title", "") in r.get("claim_text", "")) and r.get("quotation_source") in link["source_sections"] and _valid_record(r, src) for r in records): return False
        return True
    if key == "evidence_quotations":
        ev = partial.get("evidence")
        if not isinstance(ev, list) or not ev or not all(isinstance(r, dict) and _valid_record(r, src) and r.get("claim_id") for r in ev): return False
        ids = [r["claim_id"] for r in ev]
        if len(set(ids)) != len(ids): return False
        situation = _get_field(partial, "situation")
        solution = _get_field(partial, "solution")
        concepts_a = _get_field(partial, "cs_concepts")
        concepts_b = _get_field(partial, "agentic_engineering_concepts")
        links = _get_field(partial, "links")
        recommendations = _get_field(partial, "recommendations")
        if not isinstance(situation, str) or not situation.strip() or not isinstance(solution, str) or not solution.strip(): return False
        if not _records_for(partial, "situation") or not _records_for(partial, "solution"): return False
        if not isinstance(concepts_a, list) or not isinstance(concepts_b, list) or not isinstance(links, list) or not isinstance(recommendations, list): return False
        for concept in concepts_a + concepts_b:
            if not any(r.get("field_path") in {"takeaway.cs_concepts", "takeaway.agentic_engineering_concepts"} and r.get("claim_text") == concept for r in ev): return False
        for recommendation in recommendations:
            if not any(r.get("field_path") == "takeaway.recommendations" and r.get("claim_text") == recommendation for r in ev): return False
        for link in ([] if partial.get("schema_version") == "3.0.0" else links):
            if not any(r.get("field_path") == "takeaway.links" and (link.get("url", "") in r.get("claim_text", "") or link.get("title", "") in r.get("claim_text", "")) for r in ev): return False
        return True
    if key == "independent_verification":
        iv = partial.get("independent_verification", {})
        expected = {"takeaway.situation", "takeaway.solution", "takeaway.cs_concepts", "takeaway.agentic_engineering_concepts", "takeaway.recommendations", "takeaway.links"}
        if partial.get("schema_version") == "3.0.0": expected.discard("takeaway.links")
        results = iv.get("field_results", []) if isinstance(iv, dict) else []
        complete = {r.get("field_path") for r in results if isinstance(r, dict) and r.get("verdict") in {"SUPPORTED", "UNSUPPORTED", "NEEDS_HUMAN_REVIEW", "QUOTE_NOT_FOUND"} and isinstance(r.get("score"), (int, float)) and isinstance(r.get("explanation"), str)}
        # DONE means the verification outcome was fully recorded, not that it passed.
        # NOT_EXECUTED is a valid recorded outcome and must never be treated as PASS.
        evidence = partial.get("evidence", [])
        details_complete = isinstance(evidence, list) and all(
            isinstance(r, dict)
            and isinstance(r.get("verification_details"), dict)
            and all(k in r["verification_details"] for k in ("text_match_verdict", "relevance_score", "relevance_explanation", "semantic_status"))
            for r in evidence
        )
        return (
            isinstance(iv, dict)
            and iv.get("status") in {"PASS", "NEEDS_HUMAN_REVIEW", "FAIL", "NOT_EXECUTED"}
            and iv.get("execution_mode") in {"INDEPENDENT_AGENT", "SEQUENTIAL_SAME_MODEL", "NOT_EXECUTED"}
            and expected.issubset(complete)
            and details_complete
        )
    if key in {"takeaway_markdown", "evidence_markdown", "evidence_json", "execution_matrix"}:
        path = partial.get("artifact_paths", {}).get(key)
        if not isinstance(path, str) or not path: return False
        f = Path(path)
        if not f.is_file() or f.stat().st_size == 0: return False
        if key == "takeaway_markdown":
            text = f.read_text(encoding="utf-8")
            required = ["# Question", "## Situation", "## Solution", "## CS Concepts", "## Agentic Engineering Concepts", "## Recommendations", "| Recommendation | Classification |", "## Links"]
            if not all(h in text for h in required): return False
        if key == "evidence_markdown":
            text = f.read_text(encoding="utf-8")
            if "Evidence" not in text or "# Question" not in text: return False
        if key == "execution_matrix":
            try:
                data = json.loads(f.read_text(encoding="utf-8"))
                from jsonschema import Draft202012Validator
                schema = json.loads((Path(__file__).resolve().parents[1] / "generation" / "execution_matrix.schema.json").read_text(encoding="utf-8"))
                if list(Draft202012Validator(schema).iter_errors(data)): return False
                numbers = [x.get("question_number") for x in data.get("questions", [])]
                if numbers != sorted(numbers) or len(numbers) != len(set(numbers)): return False
            except Exception: return False
        if key == "evidence_json":
            try:
                data = json.loads(f.read_text(encoding="utf-8"))
                if data.get("schema_version") not in {"2.0.0","3.0.0"}: return False
                if not all(k in data for k in ("question_number", "takeaway", "evidence", "independent_verification", "retry_log", "overall_verification")): return False
                if not isinstance(data.get("evidence"), list) or not data["evidence"]: return False
                if not all(isinstance(r.get("verification_details"), dict) for r in data["evidence"]): return False
                from jsonschema import Draft202012Validator, FormatChecker
                from learning_takeaways.generation.finalize_takeaway import validate_final_document
                validate_final_document(data,Path(__file__).resolve().parents[1] / "generation" / "takeaway_output_schema.json")
            except Exception: return False
        return True
    return False

def _valid_record(r: dict, src: dict) -> bool:
    if not isinstance(r, dict) or not r.get("claim_id") or r.get("claim_type") not in {"fact", "inference", "recommendation"}: return False
    if not r.get("claim_text") or not r.get("quotation") or r.get("quotation_source") not in src: return False
    lookup = lookup_source_text_logic(src, r["quotation"], r["quotation_source"])
    # Normalized-only is structurally complete but can never pass the semantic gate.
    if lookup["verdict"] not in {"EXACT_MATCH", "NORMALIZED_ONLY"}: return False
    v = r.get("verification", {})
    return isinstance(v, dict) and v.get("verdict") in {"SUPPORTED", "UNSUPPORTED", "NEEDS_HUMAN_REVIEW", "QUOTE_NOT_FOUND"} and isinstance(v.get("score"), (int,float)) and isinstance(v.get("explanation"), str)

def update_tracker(element: str, partial_json: dict, question_data: dict):
    if element not in TRACKED: raise ValueError(f"Unknown checklist element: {element}")
    if not isinstance(CHECKLIST_TRACKER["question_number"], int) or CHECKLIST_TRACKER["question_number"] < 1: raise RuntimeError("Tracker must be reset for a positive question number before update.")
    src = _source_sections(question_data)
    done = _has_evidence(partial_json, element, src)
    CHECKLIST_TRACKER[element] = "DONE" if done else ""
    return {"element": element, "status": CHECKLIST_TRACKER[element], "tracker": dict(CHECKLIST_TRACKER), "validation_passed": done}

def global_completion():
    pending = [k for k in TRACKED if CHECKLIST_TRACKER[k] != "DONE"]
    return {"complete": not pending, "pending_elements": pending, "tracker": dict(CHECKLIST_TRACKER)}

def lookup_source_text_logic(source_sections: dict, quotation: str, section: str):
    if section not in source_sections: return {"verdict": "INVALID_SECTION", "matches": []}
    source = source_sections.get(section, "")
    if quotation in source: return {"verdict": "EXACT_MATCH", "matches": [section]}
    normalized = lambda s: re.sub(r"\s+", " ", s).strip()
    if quotation and normalized(quotation) in normalized(source): return {"verdict": "NORMALIZED_ONLY", "matches": [section]}
    return {"verdict": "NOT_FOUND", "matches": []}

try:
    from mcp.server.fastmcp import FastMCP
    mcp = FastMCP("takeaway-validation-tools")
    @mcp.tool()
    def reset_checklist_tracker(question_number: int) -> dict:
        """Reset the global checklist at the start of one question analysis."""
        return reset_tracker(question_number)
    @mcp.tool()
    def update_checklist_tracker(element: str, partial_json: dict, question_data: dict) -> dict:
        """Inspect an element's partial takeaway/evidence JSON and set DONE only if complete."""
        return update_tracker(element, partial_json, question_data)
    @mcp.tool()
    def validate_global_completion() -> dict:
        """Check every tracker element before the question workflow may finish."""
        return global_completion()
    @mcp.tool()
    def lookup_source_text(source_sections: dict, quotation: str, section: str) -> dict:
        """Check an evidence quotation against a specified extracted source section."""
        return lookup_source_text_logic(source_sections, quotation, section)
    if __name__ == "__main__": mcp.run()
except ImportError as e:
    if __name__ == "__main__":
        raise SystemExit("MCP SDK missing. Install requirements.txt before starting server.") from e

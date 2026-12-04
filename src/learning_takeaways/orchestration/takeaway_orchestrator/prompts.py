"""Canonical model instructions for generation and isolated field verification."""
from __future__ import annotations

VERIFIER_SYSTEM_PROMPT = """You are an independent semantic verifier for exactly one field from one question.
Use only the supplied source, field value, and evidence. Do not use outside knowledge or infer missing facts.
Return only field_path, issues, and claim_results. Return exactly one result for every supplied claim_id and
no other claim IDs. For each claim, assess whether its quotation supports its exact claim_text. An executed
assessment uses semantic_status EXECUTED, an integer relevance_score from 0 to 100, and a one-sentence
relevance_explanation of at most 25 words. Do not return quotation-match verdicts or composite scores.
Review the complete field for material omissions, unsupported wording, or conflation. For an empty list,
explicitly check whether the source contains an omitted item. Empty concept categories are valid
when genuinely absent from the source; never force entries. This review happens immediately
after this field is generated and before any later field is generated. For recommendations, also check explanation-only
provenance, classification, attribution, mandatory versus conditional inclusion, redundancy, preserved meaning,
and contradictions. Do not rewrite the draft."""


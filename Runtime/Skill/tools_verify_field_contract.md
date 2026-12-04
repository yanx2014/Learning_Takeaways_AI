# `verify_takeaway_field` Operation Contract

This operation is implemented by launching a fresh `takeaway-evidence-verifier` custom subagent through Claude Code's Agent tool. It is not an MCP server function.

Invoke this review immediately after its field is generated and structurally validated,
including []. Save/validate its result before generating the next field. Earlier reviewed
values and their outcomes may be context; later fields do not exist yet. For a genuinely
empty category, confirm no relevant omission rather than forcing terms.

## Required inputs (one field only)
- `field_path`: one of the five known takeaway field paths.
- The draft uses serialized contract `schema_version: "3.0.0"`; legacy drafts retain their original contract and validation gates; do not silently convert old finalized evidence.
- `question_data`: only the current question extraction.
- `field_value`: only the current generated field.
- `evidence_records`: all evidence records associated with this field, and no records from other fields.

## Required structured return
The verifier returns only:
- `field_path`, exactly matching the requested field;
- `issues`, a required array of concise material omissions/conflations/field-level problems;
- `claim_results`, exactly one result per input evidence record with `claim_id`, `semantic_status`, `relevance_score`, and `relevance_explanation`.

The verifier performs semantic relevance assessment only. It does not return quotation-match verdicts; `finalize_takeaway.py` independently recalculates quotation presence from the source extraction. The verifier must not generate composite scores, text-match scores, or per-claim verdicts. For `takeaway.recommendations`, the generator supplies `recommendation_classification` in each evidence record; the verifier checks its accuracy and inclusion logic but does not modify the classification. Recommendation quotations must come only from the `explanation` source section.

Merge claim results into matching `verification_details` by `claim_id`. Store each field's issues array in staging `independent_verification.field_results`. When the Recommendations field is merged, the merger records `assessment_status: "ASSESSED"` on that field result. This marker means recommendation identification was performed; it is not a substitute for each recommendation claim's `semantic_status`. A migrated v1.3.0 field remains `NOT_ASSESSED` until Recommendations have actually been generated/reviewed.

After all five fields, run the deterministic `audit`, then `finalize` with `--source <extraction.json>` and `--execution-mode INDEPENDENT_AGENT`. The finalizer requires and validates the current root `schema_version: "3.0.0"`, requires five field results, and preserves the four existing per-claim verification properties and semantics.

## Failure
If Agent invocation fails or the result is malformed/incomplete, preserve every evidence record with `semantic_status: NOT_EXECUTED`, `relevance_score: null`, and a reason. Persist REVIEW_PENDING in the temporary execution checkpoint and stop this question before
later fields. Resume this review without regenerating its saved value. Stop retries for an unavailable capability. Never perform same-context verification and label it independent.

Current contract: links are deterministic, unscored source data, never a verifier field. Use the ordered stages and concept definitions in semantic_contract.py; extract links last. Read SKILL.md for the active five-field contract.

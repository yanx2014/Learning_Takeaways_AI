---
name: extract-qa-and-create-lessons
description: Extract question records and generate source-grounded takeaways with ordered semantic stages, deterministic links, evidence audits, and resumable exam output.
---

# Extract questions and create lessons

Use for supported Udemy HTML/MHTML or extract_qa Markdown/JSON. Preserve source text.
Run HTML extraction through src/learning_takeaways/extraction/extract_qa.py; Markdown conversion through src/learning_takeaways/extraction/extraction_io.py.
For this project, obey ../../Inputs/PROMPT.md and ../../Inputs/RULES.md.
The project uses Terra/standard/low via root settings; provider availability is not independence.

## Current contract and generation

Write serialized contract 3.0.0; its schema is takeaway_output_schema.json.
Read contract 2.0.0 through frozen schemas/takeaway_output_v2.0.0.schema.json without
silently converting or rescoring it. v1.3/v1.4 migration remains structural and retains
NOT_ASSESSED Recommendations until identification/review is actually performed.

Read ../../src/learning_takeaways/generation/semantic_contract.py for the canonical concept definitions and enforced stage order:
agentic engineering concepts, CS concepts, situation, solution, recommendations, then
deterministic links. ../../src/learning_takeaways/generation/stage_execution.py enforces generate, validate, review and checkpoint for
each field before the next field begins. Later stages see reviewed values and their outcomes,
including flags; they may not change earlier fields. A reviewed value is not necessarily supported.
Exact source terminology, one concise Situation sentence, and one concise Solution sentence
are required. Every semantic clause/list item needs atomic evidence with stable unique IDs.
Do not put the same concept in both categories. Inspect semantic ambiguity during review.
Neither category has a minimum number of concepts. Return [] when genuinely absent, without
inventing, broadening or moving unrelated terms to fill it. An empty category needs no claim
records but still receives its immediate omission review. Keep any detected omission flagged.

Code in src/learning_takeaways/extraction/question_links.py owns all links, boundary detection, deduplication and
unscored provenance. Capture all supported links inside the unique question block/container,
including inline, reference and HTML anchors. Fail on missing/ambiguous boundaries. Links
are not claims, are never model-selected and receive no review, score or verification line.
No external fetching or availability check is implied by deterministic extraction.

## Recommendations

| Classification | Meaning | Inclusion |
|---|---|---|
| `ANTHROPIC_RECOMMENDATION` | Explicitly attributed recommendation from Anthropic in the explanation | Mandatory |
| `DOCUMENTATION_GUIDANCE` | Practice or rule explicitly prescribed/recommended by documentation | Mandatory |
| `DOCUMENTATION_GUIDANCE_AND_ANTHROPIC_RECOMMENDATION` | Same practice explicitly established as both documentation guidance and an Anthropic recommendation | Mandatory |
| `DOCUMENTATION_BASED_PRACTICE` | Actionable practice derived from documented behavior or technical constraints, without explicit prescription | Conditional: useful and nonredundant only |
| `PRACTICAL_GUIDANCE` | Advice in the explanation without explicit Anthropic/documentation attribution and not specifically derived from documentation | Conditional: useful and nonredundant only |
| `DOCUMENTATION_FACT` | Description of a capability, behavior, or technical fact without prescriptive framing | Excluded; never render as a recommendation |

- Never infer Anthropic or documentation attribution. If attribution is unclear, do not upgrade the classification; flag uncertainty for human review when material.
- Mandatory classifications remain included even when they overlap with Solution or another recommendation. Keep their wording concise, but do not drop them because of redundancy.
- Conditional classifications are included only when they add useful information and are not redundant with Solution or another recommendation. For partial overlap with Solution, retain only the additional useful guidance.
- Merge same-meaning mandatory claims into one rendered recommendation while retaining all supporting evidence records and classifications. Render duplicate conditional claims only once. The language model must resolve semantic duplicates before finalization; Python groups exact/whitespace-normalized duplicate wording only.
- If a mandatory and conditional claim duplicate one another, render the mandatory classification(s) only. Preserve conditional source evidence in structured JSON without allowing it to upgrade the classification.
- Contradictions with Solution or other claims must be added to the Recommendations field-level `issues` for human review. Do not silently rewrite, reconcile, or present the contradiction as resolved.
- `DOCUMENTATION_FACT` entries and descriptions of capabilities are excluded unless the explanation explicitly frames them as advice. A statement that a tool can do something is not, by itself, a recommendation.
- Every included recommendation claim still passes the normal source-quotation and semantic verification gates. Mandatory inclusion does not bypass verification.

`takeaways.md` must render valid Recommendations as a Markdown table with exactly these headers:

| Recommendation | Classification |
|---|---|
| Concise recommendation text | `CLASSIFICATION_VALUE` |

Only individually `SUPPORTED` recommendation claims with an exact source match and a valid classification appear in this table. Unverified or unsupported claims remain visible in `evidence.md`; they are not represented as valid recommendations. When multiple supported evidence claims were merged into one wording, render one row and list the applicable classifications together. If a mandatory and conditional duplicate exists, list the mandatory classification(s) only. If the field has not been assessed, retain the headers and state `Not assessed.` If the completed field audit found no relevant recommendations, state `No recommendations identified.` If candidate claims exist but none pass verification, state `No verified recommendations.`


## Evidence and reviews

Each semantic record has claim_id, field_path, claim_type, claim_text, quotation and
quotation_source; recommendation_classification is required only for Recommendations.
The five allowed semantic fields and stage schemas are shared by both orchestrators.
Concept/list claims equal their item; sentence claims are contiguous spans. Quotes must
match the declared section exactly. Source matching and coverage are recalculated by code.

Review each of the five fields immediately after its generation, including empty arrays for
omissions. No later field starts until that review returns and validates. A verifier returns only
field_path, issues and one claim_result per supplied claim ID. Each result includes
semantic_status, relevance_score and relevance_explanation (at most 25 words).
Use merge_verifier_result.py to validate coverage. Recommendations must explicitly carry
ASSESSED/NOT_ASSESSED independently of semantic status. Keep all unverified evidence.

Semantic relevance: 90-100 directly supports the whole claim; 75-89 is partial/ambiguous;
0-74 is weak, unrelated or contradictory. Zero never means not checked. Code derives
scores and verdicts: exact match plus relevance >=90 is SUPPORTED; normalized-only matches
are capped at 89 and cannot be supported; absent quotations cannot pass. Field/overall
scores use conservative minima. Material issues block support. Structural link errors
fail the audit rather than receiving a semantic score.

Record runtime honestly. Local Codex review is SEQUENTIAL_SAME_MODEL and remains
NEEDS_HUMAN_REVIEW overall even when every semantic field is supported. INDEPENDENT_AGENT
is permitted only when five actual fresh stateless verifier requests completed through a
runtime that provides independence; unavailable checks use NOT_EXECUTED. Do not claim
independence from merely using another thread. Never retry a valid low score.
Malformed operations may have four attempts per invocation. A valid low score is not retried.
Unavailable/exhausted reviews persist REVIEW_PENDING and stop the question before later fields.
The generated value and review response/missing status remain in the temporary checkpoint.
An explicit resume can retry the pending operation with a fresh bounded budget. Reject
incompatible checkpoint sequence/source/runtime fingerprints. Never claim an older checkpoint
followed the new order. Complete historical outputs keep their original provenance.

Run per-field validation before each immediate review. Only after all five cycles and
link extraction, run finalize_takeaway.py audit and finalize with source JSON. This final
pass is deterministic; it does not run another semantic review of every field.
Code owns schema checks, composite scores, verdicts, rendering and matrix counts. The
separate typed matrix contract remains 1.0.0. Mixed v2/v3 aggregation is supported without
changing historical scores. Link verification data exists only in legacy documents.

## Execution and deliverables

Use five asynchronous jobs of up to three sequential questions per 15-question batch;
each prompt states its job range and question. Source, accepted fields and claim IDs are
question-scoped. Do not introduce prior-question reasoning into later questions.
The project pipeline and standalone workflow both enforce the shared generation order.

Retain exactly evidence.json, evidence.md and takeaways.md per question. Produce one
exam-level execution_matrix.csv and the full-exam takeaway Markdown. Intermediate files
and typed JSON matrices belong in temporary workspaces. Record real usage/compaction,
checkpoint completed results, validate them, then run cleanup hooks. Worker threads are
ephemeral and registered immediately; clean only owned workers. Current project context
limits and model config come from the authoritative production prompt and root settings.

Historical workflow guides and examples describing six semantic reviews are legacy v2
references. They do not override this contract or the project prompt.

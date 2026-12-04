# Skill v1.4.0 change and reconciliation report

Build date: 2026-11-30  
Source package: `extract_qa_and_create_lessons_v1.3.0.zip`  
Modification specification: `pending_skill_modification_plan.md`  
Result: `extract_qa_and_create_lessons` v1.4.0

## 1. Executive summary

The v1.3.0 skill was upgraded to implement the approved modification plan while preserving its extraction path, source-grounding rules, claim-level evidence verification, deterministic scoring, and honest separation between independent-agent and same-model verification.

The main functional changes are:

1. **Recommendations is now the sixth takeaway field**, supported by individually classified and verified evidence claims.
2. **CS Concepts and Agentic Engineering Concepts are generated before Recommendations when missing, and reused without regeneration when already present.** Recommendation keywords and technical terms are identified only after both concept categories are available.
3. **`takeaways.md` renders Recommendations in the exact two-column table** `Recommendation | Classification`.
4. **`execution_matrix.json` is generated deterministically** from finalized evidence, with a matching JSON Schema. `verification_summary.md` is now the compact Markdown view of this matrix.
5. **Legacy five-field drafts are migrated conservatively.** Missing Recommendations is marked `Not assessed`, not silently treated as a completed empty result.

No existing source file was removed. Eighteen existing files were modified, and one new runtime schema file was added.

## 2. Functional changes

### 2.1 Recommendations field

Recommendations is added throughout the skill as a sixth field:

- `takeaway.recommendations` is a required array in the v1.4.0 output contract.
- Every recommendation is an individual claim, not a paragraph-level classification.
- Every recommendation has a corresponding evidence record with `claim_type: recommendation`, `quotation_source: explanation`, and `recommendation_classification`.
- Recommendation source evidence is restricted to the extracted correct-answer `explanation`. Questions, correct-answer text by itself, References, incorrect answers, and incorrect-answer explanations are excluded.
- Each claim still passes the ordinary exact-source and semantic-verification gates. Mandatory classification does not bypass verification.

The five allowed classifications and inclusion rules are:

| Classification | Rule |
|---|---|
| `ANTHROPIC_RECOMMENDATION` | Mandatory when explicitly attributed to Anthropic in the explanation |
| `DOCUMENTATION_GUIDANCE` | Mandatory when documentation explicitly prescribes or recommends the practice |
| `DOCUMENTATION_GUIDANCE_AND_ANTHROPIC_RECOMMENDATION` | Mandatory when both forms of attribution are explicitly established |
| `DOCUMENTATION_BASED_PRACTICE` | Conditional; include only when useful and nonredundant |
| `PRACTICAL_GUIDANCE` | Conditional; include only when useful and nonredundant |

`DOCUMENTATION_FACT` is excluded. Describing a capability or behavior is not enough to make it a recommendation. Attribution must not be inferred.

Mandatory recommendations remain included even when they overlap with Solution. Conditional recommendations must add useful information and must not repeat Solution or another recommendation. Partial overlaps are shortened to the additional information only. Same-meaning claims are merged for display while preserving their source evidence. When a mandatory and conditional claim duplicate one another, the rendered row shows the mandatory classification(s), while the supporting evidence remains in the structured file. Contradictions are flagged for human review rather than silently reconciled.

### 2.2 Concept-first sequencing and reuse

The workflow now explicitly:

1. Checks whether CS Concepts already exist.
2. Checks whether Agentic Engineering Concepts already exist.
3. Reuses each completed category exactly as generated.
4. Generates only a category that is genuinely missing.
5. Extracts recommendation-relevant keywords and technical terms from the correct-answer explanation.
6. Drafts and classifies Recommendations using the existing concepts and relevant terms as terminology guidance.

This rule appears in the main skill, ChatGPT workflow, question-analysis agent, and verifier instructions so it is preserved across the distinct execution paths. Repeating the rule at those orchestration boundaries is intentional consistency, not duplicate work during an actual run.

### 2.3 Recommendations Markdown output

`takeaways.md` includes a Recommendations table with exactly these headers:

| Recommendation | Classification |
|---|---|
| Concise recommendation text | `CLASSIFICATION_VALUE` |

Only individually supported recommendations with exact source matches and valid classifications are rendered as recommendations. Unsupported or unverified claims remain visible in the detailed evidence audit.

The empty-table states are deliberately distinct:

- `Not assessed.` means the field was not evaluated, including a migrated legacy draft.
- `No recommendations identified.` means the field audit completed and found no relevant recommendations.
- `No verified recommendations.` means candidate claims exist, but none passed verification.

This avoids turning missing work into a false negative.

### 2.4 Evidence schema and verification pipeline

The existing four-part `verification_details` contract is retained for every claim:

- `text_match_verdict`
- `relevance_score`
- `relevance_explanation`
- `semantic_status`

The schema and deterministic code were extended to support:

- the sixth `takeaway.recommendations` field;
- `recommendation` as a claim type;
- the five allowed recommendation classifications;
- explanation-only provenance for recommendation evidence;
- exactly one field-level verification result for each of the six fields.

`finalize_takeaway.py` enforces recommendation/list/evidence consistency, duplicate checks, allowed classifications, source section, and claim type. The verifier merger and checklist tracker recognize Recommendations as a first-class field. The tracker also validates the new matrix artifact against its schema.

### 2.5 Deterministic execution matrix

The new canonical output is `execution_matrix.json`, validated by `execution_matrix.schema.json`. Each question has one row with:

- `question_number`
- `claim_count`
- `exact_match_count`
- `semantic_checks_completed`
- `supported_claim_count`
- `score`
- `execution_mode`
- `overall_verdict`

Python derives these values from finalized evidence JSON. The LLM must not calculate, estimate, or author them. Rows are sorted by question number; duplicate question numbers and impossible count values are rejected. The same data is rendered into `verification_summary.md` with one row per question and no redundant totals row.

The detailed claim-level evidence output remains available in `evidence.md` and `all_evidence.md`. The previous summary path is reused for the matrix view, avoiding a second overlapping summary artifact.

### 2.6 Safe legacy handling

A pre-v1.4.0 draft without a Recommendations property is migrated by adding an empty array and an explicit field issue. The finalizer therefore marks Recommendations as requiring review. It does not infer that an unexamined explanation contains no advice, and it does not let the migrated document pass.

The Q3 fixture was updated to exercise this legacy path. Its 19 original evidence claims remain intact; the new Recommendations field is explicitly `NOT ASSESSED`.

### 2.7 Installation and documentation

`install.sh` now copies `execution_matrix.schema.json` alongside the finalizer and checklist tracker. Both runtime components load this file from their installed directory. A packaging regression test ensures the schema is not omitted from installation.

The README, execution workflow, verifier contracts, and build report were updated. The previous Q3 token estimate and 24,000-token planning reserve are now explicitly historical and unvalidated for the six-field v1.4.0 workflow.

## 3. File-by-file changes

### Modified existing files (18)

| File | Changes |
|---|---|
| `SKILL.md` | Sixth field, concept reuse/order, recommendation source and classification rules, redundancy/conflict handling, output table contract, six-field verification, matrix output |
| `CHATGPT_WORKFLOW.md` | Same concept-first sequence, recommendation evidence/classification, six-field semantic audit, finalizer matrix integration |
| `subskills/takeaway-evidence-verifier/SKILL.md` | Recommendations-specific provenance, classification, inclusion, redundancy, omission, and conflict checks |
| `agents/question-analysis-worker.md` | Concept reuse, Recommendations creation, claim evidence, six fresh field verifiers, matrix finalization |
| `agents/takeaway-evidence-verifier.md` | Explicit Recommendations-specific verification requirements |
| `tools_verify_field_contract.md` | Six-field verifier contract and recommendation-specific metadata/provenance |
| `takeaway_output_schema.json` | Required Recommendations array, six field paths/results, recommendation claim type and classification constraints |
| `finalize_takeaway.py` | Six-field validation, recommendation coverage and rendering, safe legacy migration, typed matrix generation and aggregation |
| `merge_verifier_result.py` | Recognizes Recommendations as a valid verifier field |
| `checklist_tracker_server.py` | Tracks Recommendations and execution matrix, validates recommendation evidence and matrix artifacts |
| `install.sh` | Installs the new `execution_matrix.schema.json` runtime dependency |
| `tests/fixtures/q3_legacy_draft.json` | Explicitly records Recommendations as unassessed in the legacy Q3 fixture |
| `tests/test_skill.py` | Tests recommendation classification/provenance/deduplication/table states, legacy migration, matrix generation, schema, tracker, and installer contents |
| `README.md` | Version 1.4.0, six-field workflow, recommendation handling, matrix schema and output instructions |
| `BATCH_SIZE_GUIDANCE.md` | Reclassifies old five-field measurements and 24k estimate as historical, not a validated v1.4.0 budget |
| `CHATGPT_TOKEN_BUDGET.md` | Same historical-budget caveat; removes any implication that 24k is validated for the new workflow |
| `BUILD_VALIDATION.md` | Replaces stale v1.3.0 validation claims with v1.4.0 results and explicit integration-test limitations |
| `BUILD_VALIDATION.json` | Machine-readable v1.4.0 test results, Q3 migration outcome, and historical baseline notes |

### New runtime file (1)

| File | Purpose |
|---|---|
| `execution_matrix.schema.json` | Draft 2020-12 schema for the deterministic typed execution matrix |

### New report file

`CHANGE_REPORT.md` is included at the package root and in the distribution's read-first materials. It documents the changes and their known limitations.

### Preserved without functional changes

The extraction implementation and extraction contract were preserved, including `extract_qa.py`, `extraction_io.py`, `extract_qa_tool_schema.json`, extraction fixtures, and the separate `extract_qa` skill. No source file was removed.

## 4. Redundancy review and operations

| Potential redundancy | Operation | Reason |
|---|---|---|
| Re-running CS/Agentic Engineering concept generation when the result already exists | **Removed from the execution path**; existing values are reused and only missing categories are generated | Prevents repeated work and inconsistent concept lists |
| Duplicate or same-meaning recommendation rows | **Merged/deduplicated for display**; all distinct source evidence and classifications remain in JSON | Prevents repetitive output without losing provenance |
| Conditional guidance repeating Solution | **Removed or reduced to its additional useful information** | Conditional guidance must add value; mandatory classes are not removed for overlap |
| Mandatory plus conditional duplicate | **One row displayed with mandatory classification(s)**; conditional provenance remains in evidence | Prevents conditional advice from changing or weakening mandatory classification |
| Old status summary plus new matrix summary | **Consolidated** into canonical `execution_matrix.json` and its `verification_summary.md` view | Avoids two competing summaries; detailed claim audit remains intact |
| Separate model-authored matrix values and Python-computed values | **Model calculation removed**; Python is the sole matrix generator | Prevents inconsistent or hallucinated counts/statuses |
| Repeated instructions at main-skill, workflow, worker, and verifier boundaries | **Retained intentionally** | These files are independently invoked entry points. Aligned copies prevent one execution path from omitting a rule; they do not mean the model regenerates already completed concepts |

Semantic duplicates cannot be reliably established by string comparison alone. The instructions require the model/verifier to resolve same-meaning claims. Python deterministically groups exact/whitespace-normalized duplicate display wording; it does not pretend to solve all semantic equivalence cases.

## 5. Obsolete rules or assumptions updated

1. **Five-field contract:** replaced by six-field requirements across schema, verifier, tracker, finalizer, workflow, and tests.
2. **Five-field Q3 fixture:** retained as a legacy compatibility fixture, but its Recommendations field is explicitly unassessed. It is not treated as an example of a completed v1.4.0 result.
3. **24,000-token reserve:** retained only as a historical heuristic from the prior five-field workload. No new six-field token budget is asserted because actual v1.4.0 token usage was not measured.
4. **Old `verification_summary.md` reporting layout:** repurposed as the Markdown matrix view; canonical typed values live in `execution_matrix.json`.
5. **Verbose `EXECUTION_REPORT.md`:** retired as an output requirement. No file with that name existed in the uploaded v1.3.0 package, so no physical file was deleted.
6. **Old build validation claims:** replaced with the current 1.4.0 results. The earlier full MCQ4 parity result is identified as historical, not newly rerun.

## 6. Conflicts and resolution decisions

### 6.1 “Do not change the existing evidence contract” versus a new required field

The pending plan proposed leaving the evidence contract unchanged, but also required Recommendations to be a first-class, individually verified field. Those requirements cannot both be satisfied literally. The implementation therefore makes a **necessary additive contract change**: it adds Recommendations, the recommendation claim type/classification, and a sixth field-level verification result while retaining all existing fields and their four-part per-claim verification detail.

This is a v1.4.0 schema change. Legacy five-field drafts are migrated conservatively by the finalizer, but external consumers that validate v1.3.0 files directly against the schema must update to the v1.4.0 schema.

### 6.2 `evidence_audit.md` versus existing package naming

The plan described the detailed audit output as `evidence_audit.md`. The uploaded package's existing interface uses `evidence.md` for a single question and `all_evidence.md` for a batch. Those established names were retained to avoid breaking paths and scripts. The finalizer still permits a caller to choose a custom filename, including `evidence_audit.md`.

### 6.3 Retiring `EXECUTION_REPORT.md`

The plan called for retiring the verbose report, but the uploaded package contained no `EXECUTION_REPORT.md`. Instead of deleting a nonexistent file, the implementation converted the already-used `verification_summary.md` path to the compact matrix view and preserved detailed claim records in the evidence audit.

### 6.4 Mandatory inclusion versus evidence verification

“Mandatory” applies to keeping an eligible recommendation during classification and redundancy filtering. It does **not** waive exact-source matching, semantic verification, or human-review requirements. Only verified claims appear as valid recommendation rows. This resolves any apparent conflict between mandatory retention and the evidence gates.

### 6.5 Q3 matrix reference values versus the attached legacy fixture

The pending plan's example row describes 18 claims, 18 completed semantic checks, 18 supported claims, score 91, and `SEQUENTIAL_SAME_MODEL`. The v1.3.0 package's attached Q3 fixture instead contains 19 claims across the five original fields and has no completed semantic-verifier outputs. Those source artifacts do not support the same expected row. I did not hard-code or fabricate the plan's 18/18/91 example. The implemented matrix reports what the available finalized evidence supports: 19 claims, 19 exact matches, 0 semantic checks, 0 supported claims, score 0, `NOT_EXECUTED`, and `NEEDS_HUMAN_REVIEW`.

**Unresolved input required to reproduce the plan's example exactly:** the finalized Q3 evidence JSON used for the pending-plan row, including its 18 claim records and semantic-verifier results. The matrix generator itself is tested deterministically, but that particular Q3 fixture regression is not reproduced from the files attached to this task.

### 6.6 No additional incompatible code-level rule found

No additional incompatible rules were found across the main skill, ChatGPT workflow, verifier subskill, agent prompts, schema, finalizer, and tracker during this reconciliation. Semantic attribution, contradiction resolution, and semantic duplicate detection remain judgment tasks explicitly assigned to the verifier, not automatic guarantees of Python code.

## 7. Validation performed

### Automated tests

- **52 tests total: 51 passed, 0 failed, 1 skipped.**
- The skipped test is the full 53-question MCQ4 source-parity test because the original `MCQ4 CCDVF.html` attachment was not available in this environment.
- The earlier v1.3.0 build report recorded a full MCQ4 parity pass, but that historical result was not rerun and is not claimed as a v1.4.0 test.

### Q3 legacy and matrix smoke test

The Q3 fixture retained all 19 legacy claims. The deterministic source audit found 19 exact quotation matches and no structural coverage errors. Semantic verification was not run. Recommendations is explicitly `Not assessed.` and the result remains `NEEDS_HUMAN_REVIEW`.

The generated matrix row was:

| Question | Claims | Exact matches | Semantic checks | Supported claims | Score | Verification mode | Overall verdict |
|---:|---:|---:|---:|---:|---:|---|---|
| 3 | 19 | 19/19 | 0/19 | 0/19 | 0/100 | `NOT_EXECUTED` | `NEEDS_HUMAN_REVIEW` |

Both single-question finalization and batch aggregation were smoke-tested. `verification_summary.md` was generated as the one-row matrix view, with the detailed audit retained in `all_evidence.md`.

### Other checks

- Python compilation passed for all bundled runtime/test Python files.
- Shell syntax validation passed for `install.sh`, `setup_mcp.sh`, and `skills/extract_qa/install.sh`.
- An isolated-`HOME` install smoke test confirmed that the finalizer, both schemas, verifier skill, and question-analysis agent were copied to their expected paths.
- JSON parsing passed for the evidence schema, matrix schema, extraction tool schema, and build-validation metadata.
- Unit tests validate both schemas and the installer's inclusion of the matrix schema.

## 8. Not tested or not established

- Full v1.4.0 extraction and Recommendations generation against the original 53-question MCQ4 HTML, because that file was unavailable in this environment.
- Semantic accuracy of a newly generated Recommendations field on a full real MCQ4 question.
- Live Claude Code custom-agent invocation and fresh-context isolation.
- Live MCP installation, stdio handshake, tracker calls, and end-to-end execution after installation.
- Actual ChatGPT Free skill loading/UI behavior.
- Independent semantic verification during this package build.
- A new token-consumption measurement for the six-field workflow.

The package validation therefore establishes code/schema/test consistency and safe legacy behavior. It does not claim that a complete live Claude Code or ChatGPT Free end-to-end run was performed.

# Skill v1.5.0 change and reconciliation report

## 1. Release summary

**Skill package:** `extract_qa_and_create_lessons` **1.5.0**  
**Takeaway/evidence contract:** **2.0.0**  
**Execution-matrix schema:** **1.0.0** (independent version namespace)

The v1.4.0 skill introduced Recommendations as a sixth takeaway field. This v1.5.0 release resolves the resulting contract-versioning and legacy-Q3 ambiguities without removing the four existing per-claim verification properties or weakening source, claim-coverage, semantic-verification, scoring, or reporting requirements.

The two issues in the remediation plan are implemented:

1. The overall serialized takeaway/evidence contract is explicitly versioned as `2.0.0`, while the four original per-claim verification properties keep their names and meanings.
2. The historical Q3 fixture is handled as a **19-claim v1.3.0 legacy migration baseline**, not as the unsubstantiated `18 claims / 18 semantic checks / score 91` completed-run example.

The updated package is in `extract_qa_and_create_lessons_v1.5.0.zip`. This report documents the exact changes and the remaining limitations.

## 2. Contract reconciliation

### 2.1 What stayed the same

The four per-claim `verification_details` properties are preserved without renaming or semantic change:

- `text_match_verdict`
- `relevance_score`
- `relevance_explanation`
- `semantic_status`

The extraction input contract, source-section names, claim identifiers, quotation provenance, exact-match recalculation, semantic-verifier result shape, and deterministic score/verdict calculations were preserved.

### 2.2 What necessarily changed

| Contract element | v1.3.0 | v1.4.0 | Current v2.0.0 |
|---|---:|---:|---:|
| Takeaway fields | 5 | 6 | 6 |
| Field-level verifier results | 5 | 6 | 6 |
| Recommendations | Absent | Present | Present |
| Root `schema_version` | Not defined | Not defined | Required: `2.0.0` |
| Recommendations `assessment_status` | Not defined | Not defined | Required on its field result |
| Four per-claim verification properties | Present | Present | Preserved |

Adding Recommendations as a first-class, source-backed, verified field made the complete serialized contract incompatible with strict v1.3.0 consumers. It would have been inaccurate to claim that the *entire* contract remained unchanged. The resolution is additive and explicit: retain the original claim-level verification contract, but issue a new major data-contract version.

The skill package release number and data-contract version are separate. The package is `1.5.0`; its evidence JSON is contract `2.0.0`. The execution matrix remains schema `1.0.0` and is not part of the evidence-contract version.

### 2.3 Recommendations assessment state

The current Recommendations field-level result contains `assessment_status`:

- `ASSESSED`: the recommendation-identification pass has been performed. An empty recommendation list can then mean that no recommendation was identified, subject to all other verification gates.
- `NOT_ASSESSED`: the recommendation-identification pass has not been performed. This state cannot pass or complete the question, even if the issue list is empty.

This marker is distinct from each evidence claim's `verification_details.semantic_status`. One records whether the field was assessed for recommendations; the other records whether an individual claim received semantic verification. Neither replaces the other.

The new finalizer checks also require an explicit `assessment_status` whenever a current v2.0.0 Recommendations field-result row is present; historical inference is permitted only during v1.4.0 migration. The checklist tracker refuses to mark Recommendations complete when the state is missing. A `NOT_ASSESSED` state cannot pass even with no issue text. Dedicated regression tests cover these cases.

## 3. Legacy recognition and migration

### 3.1 Frozen source schemas

Two schema snapshots are stored under `schemas/`:

- `takeaway_output_v1.3.0.schema.json`: frozen copy of the supplied v1.3.0 five-field schema.
- `takeaway_output_v1.4.0_unversioned.schema.json`: frozen copy of the supplied v1.4.0 six-field schema, which did not define a root `schema_version`.

They are retained for input recognition only and are not rewritten to resemble the current schema. `schemas/README.md` documents their provenance and immutability.

### 3.2 Supported migration paths

The finalizer recognizes:

- complete unversioned v1.3.0 artifacts by strict validation against the frozen v1.3.0 schema;
- complete unversioned v1.4.0 artifacts by strict validation against the frozen v1.4.0 schema;
- explicit legacy root declarations `schema_version: "1.3.0"` or `"1.4.0"`, after validating the corresponding legacy structure;
- recognizable pre-finalization legacy drafts whose verification properties are incomplete, using constrained structural checks;
- current v2.0.0 drafts, which must already contain the Recommendations field.

Unknown future versions, a present-but-null version, and ambiguous or malformed unversioned structures are rejected. The migration path does not silently drop fields or downgrade current outputs.

### 3.3 Migration semantics

For v1.3.0 input, the migration:

1. preserves the original claim records and claim IDs;
2. adds `takeaway.recommendations: []` as a structural placeholder;
3. adds a Recommendations field result with `assessment_status: "NOT_ASSESSED"` and an explanatory issue;
4. declares the upgraded envelope as `schema_version: "2.0.0"`.

For v1.4.0 input, the migration preserves an explicit legacy not-assessed marker when present. If there is no Recommendations field result, status is `NOT_ASSESSED`. If a Recommendations field result exists without the new status, a recognized legacy marker yields `NOT_ASSESSED`; otherwise its presence is treated as evidence that the v1.4.0 identification pass was performed and becomes `ASSESSED`.

The CLI operation:

```bash
python finalize_takeaway.py migrate --input <legacy_draft.json> --output <migrated_draft.json>
```

is **structural migration only**. It does not generate Recommendations, verify recommendations, execute semantic checks, calculate final scores, or finalize the document. The original source extraction is still required for final quotation matching and finalization. The `audit` and `finalize` paths also recognize and upgrade supported legacy input before continuing.

### 3.4 Backward compatibility boundary

The current output is not valid under strict v1.3.0 or v1.4.0 schemas. External consumers that require either older schema must be upgraded to contract 2.0.0 or use an explicit adapter at their boundary. No automatic lossy downgrade is provided.

## 4. Q3 discrepancy and reproducible baseline

### 4.1 What the supplied artifacts actually contain

The uploaded v1.3.0 Q3 fixture is now preserved as `tests/fixtures/q3_v1_3_legacy_draft.json`. It has **19 evidence claims**:

- 18 fact claims;
- 1 Situation inference claim.

The fixture is a draft and has no completed semantic-verifier results. The attached extraction allows the finalizer to recalculate source quotation matching, but exact quotation presence is not semantic support.

### 4.2 Executed migration baseline

The finalizer was run against the preserved v1.3.0 draft and the supplied Q3 extraction. The output is stored in `examples/q3_v2_legacy_migration/`.

| Matrix value | Actual result |
|---|---:|
| Evidence claims | 19 |
| Exact source matches | 19/19 |
| Semantic checks completed | 0/19 |
| Supported claims | 0/19 |
| Score | 0/100 |
| Execution mode | `NOT_EXECUTED` |
| Overall verdict | `NEEDS_HUMAN_REVIEW` |
| Recommendations assessment | `NOT_ASSESSED` |

The matrix counts every evidence record, including the Situation inference. It does not exclude inference claims from `claim_count`. Duplicate claim IDs are rejected rather than silently merged.

This is a valid legacy migration and deterministic quotation-recalculation baseline. It is **not** a completed v2.0.0 six-field Q3 assessment. Recommendations have not been generated and semantically reviewed for this Q3 run.

### 4.3 The historical 18/18/91 example

The earlier plan described 18 claims, 18 semantic checks, 18 supported claims and a score of 91. The supplied v1.3.0 package does not contain a finalized Q3 evidence JSON establishing those figures. They could reflect a separate run or a different claim-counting convention, but the available artifacts do not prove which. The values were therefore not hard-coded into a regression test or substituted for the 19-claim source fixture.

To reproduce that historic row exactly, the missing source is the finalized Q3 evidence JSON (or complete claim-level records and verifier results) from the run that produced 18/18/91. Until then, it remains an unverified historical example.

## 5. Execution-matrix rules

The execution matrix continues to be generated by Python from finalized evidence, never by model estimation. Its schema version `1.0.0` remains independent from the evidence contract. It records one row per question in ascending question order.

`claim_count` includes every evidence record, regardless of type or field. Exact-match count, semantic-check count, and supported-claim count are derived from the corresponding finalized record states. The score, execution mode, and overall verdict are copied from finalized evidence. Duplicate question numbers and duplicate claim IDs are rejected.

`verification_summary.md` remains the Markdown view of the matrix. It is not a second independently authored report. Detailed claims and explanations remain in the evidence audit.

## 6. File-by-file changes

| File or area | Change |
|---|---|
| `takeaway_output_schema.json` | Converted to current data contract 2.0.0; requires root version and field-scoped Recommendations assessment status. Four per-claim verification properties remain intact. |
| `schemas/takeaway_output_v1.3.0.schema.json` | Added frozen legacy v1.3.0 schema snapshot. |
| `schemas/takeaway_output_v1.4.0_unversioned.schema.json` | Added frozen legacy v1.4.0 schema snapshot. |
| `schemas/README.md` | Documents schema provenance, purpose and immutability. |
| `finalize_takeaway.py` | Added version recognition, strict/structural legacy migration, structural-only `migrate` CLI, v2 validation, assessment-state enforcement, and matrix claim-ID/count safeguards. |
| `merge_verifier_result.py` | Records Recommendations `ASSESSED` state on successful Recommendations merge; `mark-not-executed` preserves a legacy `NOT_ASSESSED` state rather than promoting it. |
| `checklist_tracker_server.py` | Requires current evidence contract 2.0.0 and refuses to mark Recommendations complete unless `assessment_status` is explicitly `ASSESSED`. |
| `install.sh` | Installs the frozen schema directory required by runtime migration/validation. |
| `SKILL.md` | Documents package/contract version separation, migration, assessment status, and the requirement that `NOT_ASSESSED` blocks acceptance. Corrected section numbering. |
| `CHATGPT_WORKFLOW.md` | Requires current contract drafts, explains legacy migration, and distinguishes structural migration from full Recommendations generation/verification. |
| `tools_verify_field_contract.md` | Requires schema 2.0.0 and clarifies that the finalizer validates the root version rather than being relied upon to invent it. |
| `agents/question-analysis-worker.md` | Aligns new draft output with contract 2.0.0 and Recommendations assessment state. |
| `README.md` | Documents package 1.5.0, contract 2.0.0, legacy schemas, migration command, and example files. |
| `BATCH_SIZE_GUIDANCE.md`, `CHATGPT_TOKEN_BUDGET.md` | Clarify that the old five-field measurements and 24,000-token heuristic are historical and not validated for the current six-field workflow. |
| `tests/test_skill.py` | Added migration, schema, verifier, tracker, matrix, install, Q3, and NOT_ASSESSED regression coverage. |
| `tests/fixtures/q3_v1_3_legacy_draft.json` | Added a preserved original 19-claim v1.3.0 Q3 migration fixture. |
| `examples/q3_v2_legacy_migration/` | Added final evidence JSON, takeaways Markdown, evidence audit, and execution matrix generated from the legacy Q3 fixture. |
| `CHANGE_REPORT_v1.4.0.md` | Preserved the previous release report as a historical record; it is not the current v1.5.0 report. |
| `BUILD_VALIDATION.md`, `BUILD_VALIDATION.json` | Replaced previous release validation with the v1.5.0 test and smoke-test results. |

The extraction logic and its source extraction contract were not redesigned as part of this remediation. Existing extraction functionality and link extraction coverage remain covered by regression tests.

## 7. Redundancy operations

| Potential redundancy | Operation | Why |
|---|---|---|
| Repeated v1.3/v1.4 schema definitions in current schema | **Removed from the current schema; retained only as frozen snapshots** | Current output remains one clear contract; old contracts remain available for recognition. |
| Duplicate or conflicting Recommendations assessment semantics | **Separated** into field-level `assessment_status` and claim-level `semantic_status` | These describe different events and are not interchangeable. |
| Multiple legacy migration branches in callers | **Centralized** in `prepare_document_contract` | Audit, finalize, and migrate use one recognition/migration implementation. |
| Duplicate recommendation rendering | **Deduplicated** by normalized display text, while preserving claim evidence in JSON | Avoids repeated visible rows without erasing provenance. |
| Mandatory recommendation repeated as conditional guidance | **One row shown with mandatory classification**; all distinct claims remain in evidence | A conditional duplicate cannot weaken the mandatory classification. |
| Model-generated matrix counts plus code-generated matrix counts | **Model-side calculation removed from the reporting contract** | Python is the single source for the matrix. |
| Separate verbose execution report and matrix summary | **Matrix retained as the concise status view**; claim detail stays in the evidence audit | Avoids competing summary formats while preserving traceability. |

The code deduplicates exact/whitespace-normalized recommendation display text. Semantic equivalence still requires model/verifier judgment; the implementation does not claim that simple string normalization resolves all paraphrases.

## 8. Obsolete rules or assumptions

1. **“Keep the complete evidence contract unchanged.”** Replaced by a more precise rule: retain the four claim-level verification properties and semantics, but version the enlarged six-field document contract.
2. **Five-field current-output requirement.** Obsolete for current outputs; it remains valid only within the frozen v1.3.0 compatibility schema.
3. **Inferring a missing Recommendations status in a current v2.0.0 draft.** Removed. Only the v1.4.0 legacy migration path may infer from old field-result presence/markers; current drafts must explicitly declare `ASSESSED` or `NOT_ASSESSED` when the Recommendations field-result row exists.
4. **Treating missing Recommendations as an empty assessed result.** Removed. v1.3.0 migration creates an explicitly unassessed state.
5. **Treating a successful empty Recommendations list as equivalent to an unassessed field.** Removed. Only `ASSESSED` can support the interpretation “No recommendations identified.”
6. **Assuming the old Q3 count/score represents the available fixture.** Removed. The 19-record fixture is the reproducible baseline; 18/18/91 stays unverified pending its original finalized evidence.
7. **Using the old 24,000-token estimate as a current six-field reserve.** Removed as a current recommendation; it remains historical only.
8. **Relying on finalization to silently add a missing current contract version.** Clarified: new current drafts must declare 2.0.0, and the finalizer validates it. Legacy input is handled through the explicit recognition/migration path.

## 9. Conflicts and resolution decisions

### 9.1 Preserve contract versus add a verified field

These instructions conflict if “contract” means the entire JSON object. The implementation preserves the four existing claim-level verification properties, but versions the larger evidence document as 2.0.0. Strict v1.3/v1.4 external consumers must upgrade or adapt.

### 9.2 Q3 count convention

The 18-claim plan example and 19-record fixture use different evidence inputs or counting conventions. The current matrix counts every actual evidence record, including inference. No special exclusion for inference was added. The source fixture and generated matrix are internally consistent at 19.

### 9.3 Recommendations assessed versus semantically verified

`assessment_status: ASSESSED` only says that recommendation identification was performed. It does not claim that recommendation claims passed semantic verification. Every recommendation claim still needs the ordinary quotation and semantic verification gates. The verifier's semantic status cannot set the field-assessment state implicitly.

### 9.4 v1.4.0 historical assessment inference

The old v1.4.0 schema had no `assessment_status`. When its Recommendations field result exists without an explicit legacy not-assessed issue marker, migration interprets the existing field result as evidence that its identification pass was performed. When the result is missing or carries an explicit not-assessed marker, the migration uses `NOT_ASSESSED`. This compatibility inference is documented; it is not an assertion that the old field was semantically verified.

### 9.5 Execution-matrix and evidence version numbers

The matrix schema remains `1.0.0` while the evidence contract is `2.0.0`. These versions are intentionally separate because they describe different serialized artifacts. They must not be synchronized merely because both contain a `schema_version` property.

## 10. Validation and remaining limitations

See `BUILD_VALIDATION.md` and `BUILD_VALIDATION.json` for the machine-readable and human-readable test evidence.

- 68 automated tests executed: 67 passed, 1 skipped, 0 failed.
- Python compilation, shell syntax checks, and JSON parsing passed.
- A clean isolated installation copied all runtime schemas and successfully ran the legacy migration CLI.
- Q3 migration smoke output was generated and its 19-claim matrix validated.

Remaining limitations:

- The full-MCQ4 parity test was skipped because the original MCQ4 HTML attachment was not available in this environment.
- A full six-field Q3 Recommendations-generation and semantic-verification run was not performed. The supplied Q3 artifact supports only the legacy migration/quote-recalculation baseline.
- The finalized Q3 evidence source behind the historical 18/18/91 row was not supplied, so that row remains unverified.
- A live Claude Code custom-agent/MCP end-to-end session was not executed in this build environment. The local installation smoke test is not a substitute for that integration test.
- The old token estimates have not been re-measured for the six-field workflow.

No unsupported success claim is made for any of these unperformed tests.

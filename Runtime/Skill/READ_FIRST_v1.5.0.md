> Historical v2 workflow reference. For new runs, SKILL.md and semantic_contract.py define contract 3.0.0: five ordered semantic stages, then deterministic unscored links. Six-review/link-selection instructions below are superseded.

# Read first: extract_qa_and_create_lessons v1.5.0

## Release identifiers

- Skill package: **1.5.0**
- Takeaway/evidence JSON contract: **2.0.0**
- Execution matrix JSON schema: **1.0.0**

## What changed

This release applies the contract and Q3 remediation plan. The four original per-claim verification fields retain their names and meanings. The complete JSON contract now explicitly versions the six-field document and gives Recommendations its own `assessment_status` state. Frozen v1.3.0 and unversioned v1.4.0 schemas support safe legacy recognition and migration.

## Important compatibility note

Current outputs are not valid under strict v1.3.0 or v1.4.0 validators. External consumers must move to contract 2.0.0 or use an explicit adapter. No lossy downgrade is provided.

## Install

1. Extract `extract_qa_and_create_lessons_v1.5.0.zip`.
2. From the extracted package root, run `bash install.sh`.
3. Run `bash setup_mcp.sh` only when setting up the Claude Code MCP checklist server. Review any existing MCP server registration before changing it.

For ChatGPT/local use, read `SKILL.md`, `CHATGPT_WORKFLOW.md`, and `CHATGPT_TOKEN_BUDGET.md`; use the bundled Python scripts and dependencies as documented.

## Migrate a legacy draft

```bash
python finalize_takeaway.py migrate --input <legacy_draft.json> --output <migrated_draft.json>
```

This command is structural only. It does **not** create recommendations, perform semantic checks, calculate final scores, or finalize the document. For v1.3.0, Recommendations is marked `NOT_ASSESSED`; run the complete generation and verification workflow before acceptance. Final quotation matching/finalization requires the original extraction JSON.

## Validation and limitations

Read `BUILD_VALIDATION.md` and `CHANGE_REPORT.md` for test evidence, migration semantics, conflicts, obsolete rules, and unresolved limitations. The automated suite had 68 tests: 67 passed, 1 skipped, 0 failed. The skipped test requires the original MCQ4 HTML. A full six-field Q3 Recommendations/semantic-verification run and live Claude Code Agent/MCP integration were not performed.

The `examples/q3_v2_legacy_migration/` files deliberately show an unassessed legacy migration result, not a fully verified Q3 result. Its 19 records contain 19 exact source quotation matches, but zero completed semantic checks and an overall `NEEDS_HUMAN_REVIEW` verdict.

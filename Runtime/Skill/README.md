> Historical v2 workflow reference. For new runs, SKILL.md and semantic_contract.py define contract 3.0.0: five ordered semantic stages, then deterministic unscored links. Six-review/link-selection instructions below are superseded.

# extract_qa_and_create_lessons + extract_qa

**Skill package version: 1.5.0**  
**Takeaway/evidence contract version: 2.0.0**

Extract requested questions from verified Udemy MCQ results HTML/MHTML and generate concise source-grounded takeaways with per-claim semantic evidence. Version 1.4.0 introduced the sixth verified Recommendations field. Version 1.5.0 adds explicit output-contract versioning, frozen v1.3.0/v1.4.0 schemas, safe migration and a distinct Recommendations assessment state, while preserving the earlier extraction and verification safeguards.

## Runtime support

| Runtime | Supported workflow | Verification limitation |
|---|---|---|
| Claude Code | Main skill + custom question/verification agents + MCP checklist | Can claim independent verification only if all fresh verifier agents actually run and all gates pass. |
| Standalone Python | `python -m takeaway_orchestrator` with Ollama or another configured API provider | Defaults to local Ollama `qwen3.5:4b`. Independent mode requires six complete fresh stateless verifier calls; any missing semantic result forces `NOT_EXECUTED`. |
| ChatGPT (including Free) | `CHATGPT_WORKFLOW.md` + one question per fresh conversation + bundled local Python scripts | Uses sequential same-model review, not independent verification. Its overall verdict cannot be `PASS`. |

Do not claim that ChatGPT can invoke the Claude Code Agent tool, run the MCP tracker, or create isolated verifier contexts unless a separately configured integration actually provides those capabilities.

The Codex-native and Ollama-through-Codex phases are intentionally pending. The completed standalone runtime is documented in `references/python-orchestrator.md`.

## Deterministic work owned by code

The model must not calculate or author these outputs:
- HTML/MHTML extraction and standardized Markdown-to-JSON conversion;
- source-record validation and URL/deduplication checks;
- source-section construction and exact/whitespace-normalized quote matching;
- structural evidence coverage checks for Situation/Solution, concepts, Recommendations, and links;
- text-match scores, composite scores, claim verdicts, conservative field scores, overall aggregation, and execution-matrix counts;
- JSON Schema validation for finalized evidence and execution matrices;
- takeaway/evidence Markdown and execution-matrix rendering.

The model performs only tasks requiring language judgment: takeaway wording, atomic claim decomposition, concept/link selection, recommendation extraction/classification, semantic relevance scores/explanations, and field-level omission review. Recommendations are derived only from the correct-answer explanation. CS Concepts and Agentic Engineering Concepts are reused when already generated; only missing categories are produced. `merge_verifier_result.py` validates exact claim-ID coverage and merges field results. The finalizer retains every claim record and fills explicit `NOT_EXECUTED`/`null` values when checks are missing or malformed.

## ChatGPT workflow

Read `CHATGPT_WORKFLOW.md` and `CHATGPT_TOKEN_BUDGET.md`.

1. Extract one question locally:

```bash
python extract_qa.py quiz_results.html --question-range 3 --format json
```

2. If the source is the standardized Markdown handoff, convert it locally:

```bash
python extraction_io.py quiz_results_extracted_questions.md --output quiz_results_extraction.json
```

3. Use a fresh ChatGPT conversation for that one question. Provide the skill instructions and one-question JSON; perform the sequential claim audit for all six fields.
4. Install only the dependencies needed for ChatGPT's local deterministic workflow:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements-chatgpt.txt
```

5. Run deterministic source/coverage audit and finalization:

```bash
python finalize_takeaway.py audit --input q3_draft.json --source q3_extraction.json
python finalize_takeaway.py finalize --input q3_draft.json --source q3_extraction.json \
  --output q3_evidence.json --takeaways-md q3_takeaways.md --evidence-md q3_evidence.md \
  --matrix q3_execution_matrix.json --execution-mode SEQUENTIAL_SAME_MODEL
```

If ChatGPT cannot execute the local scripts, run them in a local terminal. Do not treat model-authored scores/reports as deterministic outputs. Same-model verification is always labeled `SEQUENTIAL_SAME_MODEL`; even full completion yields `NEEDS_HUMAN_REVIEW`, not `PASS`.

## Install in Claude Code

1. Unzip the package.
2. Run `bash install.sh` from the extracted directory. The script installs the main skill, verifier subskill, extraction helper, and two custom subagent files into your user Claude Code directories. It refuses to overwrite existing files.
3. Run `bash setup_mcp.sh` to create the MCP virtual environment, install dependencies, and register the checklist/quote lookup server.
4. Restart Claude Code if needed and confirm the two agents appear.

Manual MCP registration (adjust paths/environment as needed):

```bash
claude mcp add --scope user --transport stdio takeaway-validation-tools -- "$HOME/.claude/venvs/takeaway-validation-tools/bin/python" "$HOME/.claude/skills/extract_qa_and_create_lessons/checklist_tracker_server.py"
```

If a server named `takeaway-validation-tools` already exists, review it first. Do not remove or overwrite it blindly.

## Two separate skills

- **`extract_qa`** extracts question text, correct answers, explanations, and links (including References) from verified Udemy HTML/MHTML.
- **`extract_qa_and_create_lessons`** generates takeaways and performs per-claim evidence verification. It accepts standardized Markdown or JSON extraction without re-running extraction.

The default `extract_qa.py` output filename is `<input_stem>_extracted_questions.md` or `.json`, depending on `--format`. `--output` overrides the filename; `--stdout` explicitly prints the result.

## Files

- `SKILL.md`: shared orchestration, runtime selection, evidence rules.
- `CHATGPT_WORKFLOW.md`: ChatGPT Free-compatible end-to-end procedure and honest capability boundaries.
- `CHATGPT_TOKEN_BUDGET.md`: per-question token planning guidance.
- `extract_qa.py`: deterministic Udemy HTML/MHTML extraction.
- `extraction_io.py`: deterministic Markdown extraction handoff parser.
- `extract_qa_function.md`, `extract_qa_output_format.md`, `extract_qa_tool_schema.json`: extraction contract and handoff format.
- `takeaway_output_schema.json`: current 2.0.0 final evidence schema; requires a root contract version, six field results, complete per-claim verification, and Recommendations classification/provenance.
- `schemas/`: immutable v1.3.0 and unversioned v1.4.0 schema snapshots used for legacy recognition and migration.
- `CHANGE_REPORT_v1.4.0.md`: archived report for the prior skill release; `CHANGE_REPORT.md` describes this v1.5.0 release.
- `execution_matrix.schema.json`: schema for the deterministic, typed per-question execution matrix.
- `finalize_takeaway.py`: deterministic source quote matching, coverage checks, scoring, verdict aggregation, schema validation, Markdown rendering, matrix generation, and batch aggregation.
- `merge_verifier_result.py`: deterministic validation and merge of field verifier responses by exact `claim_id` set; supports explicit `mark-not-executed` records.
- `checklist_tracker_server.py`: Claude Code MCP checklist tracker and quote-lookup utility.
- `subskills/takeaway-evidence-verifier/SKILL.md`: independent Claude verifier contract.
- `agents/question-analysis-worker.md`, `agents/takeaway-evidence-verifier.md`: Claude Code agent definitions.
- `tools_verify_field_contract.md`: structured field-verifier operation contract.
- `BATCH_SIZE_GUIDANCE.md`, `CHATGPT_TOKEN_BUDGET.md`: historical sizing guidance; neither asserts a validated token budget for the six-field workflow.
- `BUILD_VALIDATION.md`, `BUILD_VALIDATION.json`, `CHANGE_REPORT.md`: current release validation and change/reconciliation records. `CHANGE_REPORT_v1.4.0.md` is retained as the previous-release report.
- `tests/fixtures/q3_v1_3_legacy_draft.json`: preserved 19-claim v1.3.0 Q3 migration input.
- `examples/q3_v2_legacy_migration/`: reproducible Q3 migration outputs. This is a migration/verification-state example, not a fully verified six-field Q3 run.
- `tests/`: automated regression tests.

## Deterministic commands

Validate and merge one field verifier result:

```bash
python merge_verifier_result.py merge --input <draft_json> --response <field_response.json> \
  --field takeaway.situation --output <updated_draft_json>
```

Record an unavailable/incomplete verifier without dropping any claim:

```bash
python merge_verifier_result.py mark-not-executed --input <draft_json> \
  --field takeaway.situation --reason "Verifier unavailable." --output <updated_draft_json>
```

Migrate a recognized legacy draft to the current structural contract (this does not generate Recommendations or finalize verification):

```bash
python finalize_takeaway.py migrate --input <legacy_draft.json> --output <current_draft.json>
```

The current takeaway/evidence output contract is `2.0.0`. `execution_matrix.json` retains its independent matrix-format version `1.0.0`. Frozen input schemas for v1.3.0 and unversioned v1.4.0 are retained under `schemas/`. Unknown versions and ambiguous unversioned structures are rejected. Strict v1.3.0/v1.4.0 consumers must update or use an explicit adapter; current outputs are not downgraded or stripped of Recommendations.

`assessment_status` on the Recommendations field result distinguishes `NOT_ASSESSED` legacy migrations from an assessed empty list. It does not replace claim-level `semantic_status`.

Audit quotations and structural claim coverage:

```bash
python finalize_takeaway.py audit --input <draft_json> --source <extraction_json>
```

Finalize and render one question:

```bash
python finalize_takeaway.py finalize --input <draft_json> --source <extraction_json> \
  --output <evidence_json> --takeaways-md <takeaways_md> --evidence-md <evidence_md> \
  --matrix <execution_matrix.json> \
  --execution-mode INDEPENDENT_AGENT
```

The `--matrix` path is optional; when omitted, `finalize` writes `execution_matrix.json` beside the evidence JSON. Use `SEQUENTIAL_SAME_MODEL` for ChatGPT or `NOT_EXECUTED` when the semantic verification did not run. Only `INDEPENDENT_AGENT` can produce `PASS`.

Aggregate completed question files:

```bash
python finalize_takeaway.py aggregate --inputs q1_evidence.json q2_evidence.json \
  --output all_evidence.json --markdown all_evidence.md --summary verification_summary.md \
  --matrix execution_matrix.json
```

The aggregate command sorts questions and rejects duplicate question numbers. `execution_matrix.json` is the canonical typed summary; `verification_summary.md` is its compact Markdown view with one row per question. There is no separate verbose `EXECUTION_REPORT.md`; detailed claim evidence remains in `all_evidence.md`.

## Dependencies and tests

Claude Code uses `requirements.txt` (includes the MCP SDK). ChatGPT/local deterministic processing needs only `requirements-chatgpt.txt`.

Run from the package root:

```bash
python -m unittest discover -s tests -v
python -m py_compile extract_qa.py extraction_io.py finalize_takeaway.py merge_verifier_result.py checklist_tracker_server.py tests/test_skill.py
bash -n install.sh setup_mcp.sh skills/extract_qa/install.sh
```

## Limits and truthful status

A deterministic source match proves quotation presence, not semantic relevance. Semantic relevance is still model judgment. A second prompt to the same ChatGPT model is not independent verification. Missing or malformed semantic results remain visible on every claim and cannot become `PASS`. The Claude tracker is process-local, is not used by the ChatGPT workflow, and resets when its server process restarts. The execution matrix reports deterministic counts but does not replace the claim-level evidence audit. The parent conversation transcript cannot be erased by this skill.

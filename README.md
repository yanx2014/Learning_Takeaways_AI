# Learning Takeaways runner

An evolving knowledge base for agentic engineering, AI engineering and computer
science, with evidence-based learning workflows.

This project is migrating the `extract_qa_and_create_lessons` workflow to native subagents. Deterministic Python code owns parsing, validation, source matching, scoring, rendering, checkpointing, aggregation, and CSV construction; the configured model is used only for semantic generation and review.

Production `run` and `run-job` commands are paused while native-worker and
artifact-ownership integration is incomplete. Status and fixture tests remain available.

## Execution architecture

- A production batch contains 15 questions.
- The batch is split into five asynchronous jobs of at most three consecutive questions.
- Jobs are scheduled concurrently, but a legacy global lock currently serializes semantic calls. Questions within each job run sequentially.
- Every semantic prompt states both the job's question range and the current question.
- Atomic checkpoints are stored under `State/Job_checkpoints` for exact resumption.
- Temporary source slices, drafts, field reviews, audits, validation logs, and retry reports stay under `Runtime/Temporary`.
- Cleanup stops when workspace artifacts lack an ownership registry; automatic deletion of legacy worker chats is disabled pending verified ownership and inactivity checks.

Each question directory under `Outputs` contains exactly:

- `Question_NNN_evidence.json`
- `Question_NNN_evidence.md`
- `Question_NNN_takeaways.md`

The field-evidence report for a completed exam is stored at:

```text
Outputs/{normalized_exam_name}/takeaway_field_evidence.csv
```

It is built from validated finalized evidence once all 53 questions are present.
Each question may have multiple rows, one per claim or field status. Historical
scores retain their provenance; links are not scored. The six old exam-level
matrices have been retired using recorded recovery receipts.

The legacy standalone orchestrator no longer creates execution matrices. Its
`aggregate` command now uses the same complete-exam preview and hash-reviewed
apply operation as the field-evidence migration. This changes the old aggregate
arguments: inspect `aggregate --help` before use. Its generator and reviewer
are sequential provider calls, not native agents, so their results cannot claim
independent-agent verification. Different generator and reviewer models are
blocked because the current evidence schema cannot describe that provenance.
The standalone workflow still lacks the native-subagent and owned-cleanup
protections required for production; use it only for isolated development.
Its resume check requires the recorded source and all three completed-question
artifact hashes to match. Older standalone manifests without those hashes, or
unowned existing question outputs, stop for reconciliation instead of being
silently reused or overwritten.

## Commands

For Codex and Claude Code terminal controls, including current limitations, see
[terminal controls](docs/terminal-controls.md). The commands below describe the
existing pipeline while its replacement is being developed.

```powershell
python src/learning_takeaways/orchestration/codex_pipeline.py setup
python src/learning_takeaways/orchestration/codex_pipeline.py status
python src/learning_takeaways/orchestration/codex_pipeline.py run --max-ranges 1
python src/learning_takeaways/orchestration/codex_pipeline.py aggregate
python src/learning_takeaways/orchestration/codex_pipeline.py verify
python src/learning_takeaways/orchestration/codex_pipeline.py migrate-outputs
```

`migrate-outputs` recoverably moves legacy excess files from `Outputs` to `Runtime/Quarantine/legacy_outputs/<timestamp>`, records hashes in a migration manifest, and refreshes range artifact hashes. It does not delete the files.

State and output writes are atomic. Completed question checkpoints are validated before reuse, so a usage-limit interruption does not repeat already finalized questions.

## Contract 3.0.0 update (2026-12-03)

Production uses Terra/standard/low from settings.json. Five separate semantic generation
stages run in this order: agentic concepts, CS concepts, situation, solution, recommendations.
src/learning_takeaways/extraction/question_links.py extracts links last using question bounds and unscored provenance.
Only the five semantic fields receive reviews. src/learning_takeaways/generation/semantic_contract.py is the
single definition of categories and stage order. Frozen legacy schemas remain readable;
new output uses Runtime/Skill/takeaway_output_schema.json (3.0.0).

src/learning_takeaways/migrations/remove_link_verification_lines.py previews the one-time Links score-line
cleanup by default; --apply changes only per-question and full-exam takeaway Markdown under
Outputs. State/migrations/link_verification_lines.json records exact hash transitions, allowing
old manifest integrity checks to remain valid. Evidence JSON/Markdown and historical scores
are retained. Applying again is a no-op. Evaluation artifacts are excluded.

Checks:

```powershell
python -m unittest discover -s src/tests/legacy -p "test_*.py" -q
python -m pytest src/tests -q
```

## Immediate review sequence (2026-12-03)

src/learning_takeaways/generation/stage_execution.py is the shared control flow: generate one field, validate
its structure/quotes, review it immediately, save the outcome, then move to the next field.
Concept arrays can be genuinely empty; they still get an omission review. Valid low scores
and flags are passed to later stages and never retried to improve them. Links remain
last and deterministic. Full-document audit/finalization run after all immediate reviews.

Temporary per-question stage checkpoints use generate-review-per-field-v1 and bind source,
runtime and stage definitions by fingerprint. An interrupted or unavailable review leaves
REVIEW_PENDING; resumption reviews the saved value without regenerating earlier fields.
Incompatible checkpoints fail explicitly. Output contract 3.0.0 and historical outputs stay
unchanged. Completed outputs are not retroactively claimed to follow the new sequence.

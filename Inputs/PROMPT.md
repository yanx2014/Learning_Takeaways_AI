# Transitional Codex skill execution prompt

This is the active production prompt. Rule precedence and the replacement ledger are in
`Inputs/RULES.md`; changes are recorded in `Inputs/RULE_CHANGELOG.md`.
Latest explicit user instructions take precedence over older prompts and skill defaults.
The approved portable architecture supersedes Codex-only and execution-matrix
requirements, but its provider adapters and report migration are not yet complete.
Use the rule ledger to distinguish approved future behavior from current code.

## Runtime and source preservation

Run locally through Codex. Read root `settings.json` before model work and require
`gpt-6.1-terra`, standard mode, low effort. Stop on incompatibility with no silent fallback.
Use `src/learning_takeaways/adapters/codex/appserver.py` for legacy runtime operations; project settings do not change the chat model.
Preserve question inputs and the original skill ZIP byte-for-byte. Apply approved changes only
to the working skill at `Runtime/Skill`. No browser workflow is used.

## Input and execution

Process the valid question files in `Inputs/MD_Questions`. Validate numbering, required
sections, duplicates and input hashes before processing. Preserve original source text.
Use fixed 15-question batches, partitioned into five asynchronous jobs of up to three
consecutive questions. The final partial batch uses only remaining questions.
Each job processes its questions sequentially. Every semantic prompt states the full job
range and current question. Do not mix prior-question evidence into a new question.
Retain three-digit underscore question/range names. Resume from validated files/checkpoints
without repeating completed questions; historical contracts remain readable.

## Concept definitions and filling order

`src/learning_takeaways/generation/semantic_contract.py` contains the authoritative concept definitions,
stage schemas, validation, and stage order. Agentic concepts concern model-driven agent
behavior, tools, coordination, context, permissions or human interaction. CS concepts are
general computing principles useful without agents. Classify terms by meaning in the source;
do not duplicate terms across categories or invent terminology. Either or both concept
categories must remain [] when no relevant source concepts exist; never force entries.

Enforce separate generation stages in this exact order:
1. Agentic engineering concepts.
2. CS concepts, excluding concepts already assigned to agentic engineering.
3. Situation: one concise sentence describing the core problem, excluding an action request.
4. Solution: one concise sentence preserving material constraints and technical terms.
5. Recommendations: actionable practices from the correct-answer explanation only.
6. Deterministic link extraction by code, never by the model.

After EACH semantic field is generated (including []), validate its structure and quotations,
run its semantic review immediately, validate the review, and checkpoint it BEFORE starting
the next field. This sequence is enforced by src/learning_takeaways/generation/stage_execution.py in both runtimes.
Earlier reviewed fields are fixed inputs to later stages, together with their review outcomes.
Reviewed does not mean supported: valid low scores and issues remain explicit and are never
retried to improve a score. If a review is malformed, use bounded retries; if it cannot complete,
save REVIEW_PENDING and stop the question before later stages. An explicit resume retries the
pending operation, never regenerating an already saved field merely because review was interrupted.
Empty concepts require an omission review, not fabricated claims or placeholder concepts.
Every semantic claim needs an
exact source quotation and one stable claim ID. Reuse source-grounded concepts in later
wording. Follow the skill's recommendation classifications, mandatory/conditional inclusion,
deduplication, attribution, contradiction and rendering rules.

## Links and verification

Use `src/learning_takeaways/extraction/question_links.py`. Locate the unique question boundary in Markdown or the
question container in HTML before collecting links. Record zero-based Unicode character
positions with exclusive ends in the decoded source text; preserve the question source hash.
Resolve Markdown references only inside the same question. Parse HTML anchors and Markdown
links with parsers, not a single URL regex. Preserve title, URL, source sections, and source
order; deduplicate URLs deterministically. All supported links within the question are captured.
Pre-extracted JSON remains supported by indexing its serialized source record.
Ambiguous/missing boundaries or incomplete provenance are structural errors, not low scores.

Review only the five semantic fields, immediately after each generation. Validate exact claim-ID coverage,
source matching, review structure and schema deterministically. Links have no semantic
review, scored evidence claims, verification verdicts, or field score.
Sequential same-model review must be recorded truthfully as `SEQUENTIAL_SAME_MODEL` and
cannot produce overall PASS. Preserve genuine low scores and review-required outcomes.
Retry malformed operations up to four total attempts; never retry a valid low score to improve it.

## Contracts and architecture

New finalized outputs use contract `3.0.0` and `Runtime/Skill/takeaway_output_schema.json`.
Link data and unscored `link_extraction` provenance are separate from semantic evidence.
The frozen v2 schema in `Runtime/Skill/schemas` reads historical files without converting,
rescoring or overwriting them. Legacy versions retain their documented migration support.
The finalizer, renderer, verifier merger and both orchestrators share these boundaries.
Temporary stage checkpoints have their own sequence version/fingerprint, distinct from output
contract 3.0.0. Reject incompatible source/model/sequence checkpoints instead of silently reusing
them. Completed historical outputs keep their original provenance. Full-document audit and
finalization run only after all five immediate reviews and deterministic link extraction;
they recalculate deterministic results without a second semantic review pass.
The execution CSV keeps its established columns: counts/scores come from evidence JSON;
new v3 link extraction contributes no semantic claims or review counts.

## Outputs, context, and cleanup

Per question, retain only evidence JSON, evidence Markdown and takeaway Markdown under
`Outputs/{exam}/Question_output/{range}/Question_NNN/`.
Keep existing exam matrices until validated replacements are ready. The approved target
is `Outputs/{exam}/takeaway_field_evidence.csv`; its production migration is not complete.
Create `Outputs/{exam}/Full_complete_takeaways_{exam}.md` for each completed exam.
Require the configured question count (53 for the current full exams) at completion.
Working drafts, extracted slices, review responses, temporary JSON matrices and logs belong
in `Runtime/Temporary`. Validate final files and persist checkpoints before cleaning a job.

Preserve the approved plan and resumable context; monitor and compact the active conversation
at 45% when the runtime exposes reliable controls. Report unavailable controls honestly.
Persist summaries, hashes and state atomically. Use native subagents where supported. Do not
delete persistent conversations during normal runs. Legacy chat cleanup requires independently
verified ownership, a literal `Asynchronous job ` match, inactivity and main-chat exclusion.
Never infer completion or independence from generated files alone.

`tests/model evaluation` is isolated: never read/use it except on an explicit user request.
The approved one-time Markdown migration in `src/learning_takeaways/migrations/remove_link_verification_lines.py`
removes only Links Verification lines in main takeaway files. It excludes evaluation files,
evidence files and inputs, retains other bytes, and journals exact hash transitions in
`State/migrations/link_verification_lines.json` so old manifests remain verifiable.

## Approved historical concept and link refresh

This one-time correction applies only to the CS Concepts, Agentic Engineering Concepts,
and Links bodies of existing question and full-exam takeaway Markdown. Its detailed
approved plan is `tests/historical_takeaway_refresh/APPROVED_PLAN.md`. Classify only
existing concept terms; retain wording, permit empty categories, flag uncertainty,
and perform agentic generation/review before CS generation/review. Compute a decision
once for both copies. Complete links using indexed source extraction; report duplicates
and unexpected links, and never add link scores. Label affected historical concept
scores as historical. The Markdown correction is an explicitly recorded divergence from
historical evidence JSON, which remains untouched. Fixture tests use isolated copies;
real application is an explicit, hash-checked transaction with rollback and a receipt.
This narrow migration supersedes the earlier Markdown-cleanup restriction only for these
three sections; all other content stays unchanged.

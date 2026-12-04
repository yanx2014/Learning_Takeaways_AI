# Rules

Precedence: platform/safety → latest explicit user instruction → earlier user instruction → active skill requirements → implementation assumptions.

| Rule ID | Version | Source | Status | Replacement | Justification |
|---|---:|---|---|---|---|
| USR-101 | 1.0.0 | `Inputs/PROMPT.md` | SUPERSEDED | USR-129 | Codex-only execution is superseded by portable skills with capability-checked runtimes. |
| USR-102 | 2.0.0 | latest user instruction | ACTIVE | — | Use `gpt-6.1-terra`, standard mode, low effort and stop on incompatibility. |
| USR-103 | 1.0.0 | `Inputs/PROMPT.md` | SUPERSEDED | USR-128 | The later instruction specifies compaction at 45% of the current context window. |
| USR-104 | 1.0.0 | `Inputs/PROMPT.md` | SUPERSEDED | USR-110 | The completed five-range pilot remains valid, but dynamic production sizing was replaced by fixed 15-question batches partitioned into five asynchronous jobs. |
| USR-105 | 1.0.0 | `Inputs/PROMPT.md` | ACTIVE | — | Preserve inputs byte-for-byte, validate sources deterministically, and use safe ZIP extraction. |
| USR-106 | 1.0.0 | `Inputs/PROMPT.md` | ACTIVE | — | Use three-digit underscore range names and deterministic source-name normalization. |
| USR-107 | 2.0.0 | approved architecture refinement | ACTIVE | — | Record the actual verification mode, including `SEQUENTIAL_SAME_MODEL` when applicable, and preserve review-required outcomes. |
| USR-108 | 1.0.0 | `Inputs/PROMPT.md` | ACTIVE | — | Persist atomic state, telemetry, hashes, compaction evidence, and resumable summaries. |
| USR-109 | 1.0.0 | `Inputs/PROMPT.md` | ACTIVE | — | Aggregate with bundled scripts and assemble full linked takeaway files deterministically. |
| USR-110 | 1.0.0 | latest user refinement | ACTIVE | — | Execute each 15-question batch as five asynchronous jobs of up to three consecutive questions; each job owns one range-oriented prompt and processes its questions sequentially. |
| USR-111 | 1.0.0 | latest user refinement | SUPERSEDED | USR-130 | Legacy matrix reporting is replaced after the validated field-evidence migration. |
| USR-112 | 1.0.0 | latest user refinement | ACTIVE | — | Implement every mechanical operation in deterministic code and reserve the configured model for semantic judgment only. |
| USR-113 | 1.0.0 | latest user refinement | SUPERSEDED | USR-130 | Existing matrices are retained until their field-evidence replacements pass validation. |
| USR-114 | 1.0.0 | latest user cleanup approval | SUPERSEDED | USR-126 | Automatic cleanup must be limited to registered run-owned artifacts. |
| USR-115 | 1.0.0 | latest user cleanup approval | SUPERSEDED | USR-127 | Native subagents replace persistent worker conversations; legacy chat deletion is narrowly scoped. |
| USR-129 | 1.0.0 | approved architecture refinement | APPROVED_NOT_IMPLEMENTED | — | Support Codex, Claude Code and ChatGPT only where runtime capabilities are verified; report unsupported capabilities. |
| USR-130 | 1.0.0 | approved architecture refinement | APPROVED_NOT_IMPLEMENTED | — | Replace validated exam matrices with claim-level `takeaway_field_evidence.csv` and preserve historical score provenance. |
| USR-126 | 1.0.0 | approved architecture refinement | APPROVED_NOT_IMPLEMENTED | — | Remove only registered run-owned temporary artifacts after validation; preserve unknown files. |
| USR-127 | 1.0.0 | approved architecture refinement | APPROVED_NOT_IMPLEMENTED | — | Use native subagents; delete only verified inactive legacy project chats matching `Asynchronous job `, with the main chat excluded. |
| USR-128 | 1.0.0 | latest user instruction | APPROVED_NOT_IMPLEMENTED | — | Preserve the approved plan and project context, monitor the current conversation and compact at 45% where the active runtime exposes reliable measurement and compaction controls. Report unavailable controls. |
| OLD-001 | 1.0.0 | historical prompt | OBSOLETE | USR-101 | Browser, Playwright, ChatGPT web, attachment, download, archive, and deletion rules were explicitly retired. |
| OLD-002 | 1.0.0 | historical prompt | SUPERSEDED | USR-110 | Fixed two-question production ranges and later dynamic sizing were replaced by the completed pilot followed by fixed 15-question asynchronous batches. |
| OLD-003 | 1.0.0 | historical prompt | SUPERSEDED | USR-102 | ChatGPT default-model controls were replaced by project settings passed to Codex. |
| OLD-004 | 1.0.0 | historical prompt | SUPERSEDED | USR-109 | ChatGPT merge conversations were replaced by deterministic local aggregation and merge. |
| OLD-005 | 1.0.0 | earlier Codex-only prompt | SUPERSEDED | USR-110 | Sequential processing of every question in a 15-question batch was replaced by five asynchronous three-question jobs. |
| OLD-006 | 1.0.0 | earlier Codex-only prompt | SUPERSEDED | USR-111 | Durable draft, field-review, audit, validation, retry, report, and per-question matrix files were replaced by temporary working files and three final per-question deliverables. |
| OLD-007 | 1.0.0 | skill default | SUPERSEDED | USR-113 | Durable JSON execution matrices are generated only in temporary workspaces and converted into one exam-level CSV matrix. |
| OLD-008 | 1.0.0 | earlier cleanup plan | SUPERSEDED | USR-114 | Recoverable quarantine of generated intermediates was replaced by permanent deletion after final-output validation and durable checkpointing. |

| USR-116 | 2.0.0 | approved immediate-review refinement 2026-12-03 | ACTIVE | — | In order: generate, validate, review and checkpoint each semantic field before starting the next. Pass reviewed values and their flags forward; links remain deterministic and last. Stage order/definitions live in semantic_contract.py and sequence control in stage_execution.py. Reviewed does not imply supported. |
| USR-117 | 1.0.0 | approved 2026-12-03 plan | ACTIVE | — | Extract all supported question-scoped links deterministically with indexed Markdown/HTML parsers, deduplicate in source order, and fail on ambiguous boundaries. Links have no semantic verification, score, or verdict. |
| USR-118 | 1.0.0 | approved 2026-12-03 plan | ACTIVE | — | Write contract 3.0.0 for new outputs with five semantic field reviews and unscored link provenance. Read frozen legacy contracts without rewriting their evidence or scores. |
| USR-119 | 1.0.0 | approved 2026-12-03 plan | ACTIVE | — | One-time main takeaway Markdown migration removes only Links field Verification lines; preserve other bytes and evaluation artifacts. Journal hash changes for safe resume. |
| USR-120 | 1.0.0 | approved 2026-12-03 plan | ACTIVE | — | Evaluation series is closed. Remove only proven evaluation-owned files outside tests/model evaluation and restore Terra/standard/low production settings. |
| OLD-009 | 1.0.0 | contract 2.0.0 link policy | SUPERSEDED | USR-117 | Model-selected relevant links, link claims and semantic scores are replaced by complete deterministic source extraction. |
| OLD-010 | 1.0.0 | contract 2.0.0 six-review gate | SUPERSEDED | USR-118 | Six scored reviews remain historical data only; new runs review five semantic fields. |
| OLD-011 | 1.0.0 | evaluation-only Luna settings | OBSOLETE | USR-102 | Luna medium/xhigh/max runs were evaluation overrides, not the production default. |
| OLD-012 | 1.0.0 | unordered generation prompts | SUPERSEDED | USR-116 | One combined generation response and inconsistent concept/link ordering are replaced by enforced stages. |

| USR-121 | 1.0.0 | approved empty-category refinement 2026-12-03 | ACTIVE | — | Either or both concept categories may be [] when genuinely absent from source. Never force terms or fabricate evidence. Empty arrays still receive an immediate omission review; material omissions remain flagged. |
| USR-122 | 1.0.0 | approved safe-resume refinement 2026-12-03 | ACTIVE | — | Save generated fields before review. Block later fields if review is unavailable/exhausted, persist REVIEW_PENDING, and resume the pending operation without regenerating completed fields. Version/fingerprint temporary execution checkpoints; output contract stays 3.0.0. Never retry a valid low score. |
| OLD-013 | 1.0.0 | previous staged implementation | SUPERSEDED | USR-116 | Generating all five fields before a separate review loop is replaced by one immediate generate-review cycle per field. |
| OLD-014 | 1.0.0 | repeated empty-array instructions | SUPERSEDED | USR-121 | Consolidate no-forced-concepts and omission-review rules in the shared semantic contract; dependent prompts reference it. |
| OLD-015 | 1.0.0 | ambiguous accepted-field terminology | SUPERSEDED | USR-116 | Structurally valid generation is GENERATED, not REVIEWED. Only reviewed values/outcomes become context for later stages. |

| USR-123 | 1.0.0 | approved historical refresh plan | ACTIVE | — | Reclassify only existing concept terms with immediate agentic then CS reviews; flag ambiguity, allow empty lists, preserve wording and calculate each decision once for both question and full-exam copies. |
| USR-124 | 1.0.0 | approved historical refresh plan | ACTIVE | — | Add missing indexed source links to historical Markdown, preserve and report unexpected or duplicate links, and keep link scores absent. |
| USR-125 | 1.0.0 | approved historical refresh plan | ACTIVE | — | Limit edits to concept and link section bodies; label affected scores historical, preserve evidence and other content, validate using isolated fixture tests, apply atomically with rollback, and record decisions and hash transitions in the migration receipt. |
| OLD-016 | 1.0.0 | prior migration-only cleanup restriction | SUPERSEDED IN PART | USR-125 | The earlier link-verification-only restriction is superseded solely for this approved concept and link migration. Historical evidence remains unchanged. |

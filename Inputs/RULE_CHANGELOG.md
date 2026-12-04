# Rule changelog

- 2026-12-01 — Replaced the earlier browser workflow with the authoritative Codex-only prompt.
- 2026-12-01 — Activated USR-101 through USR-109.
- 2026-12-01 — Marked browser automation and conversation-management rules obsolete and superseded fixed ranges, default-model controls, and chat-based merge rules.
- 2026-12-01 — Activated USR-110 through USR-113 after explicit approval of the refined asynchronous plan.
- 2026-12-01 — Superseded sequential 15-question execution, durable intermediate question artifacts, and durable JSON matrix outputs with five asynchronous jobs, temporary intermediates, minimal deliverables, and one exam-level CSV matrix.
- 2026-12-01 — Preserved the completed five-range pilot but superseded dynamic production range sizing with fixed 15-question batches and a fixed maximum asynchronous job size of three.
- 2026-12-01 — Activated USR-114 and USR-115: completed-job cleanup hooks now delete non-deliverable files, future worker threads are ephemeral, and recorded legacy worker conversations are permanently deleted.

- 2026-12-03 — Approved USR-116–120: five ordered semantic stages; deterministic unscored links; versioned v3 writes with legacy reads; targeted Markdown migration; evaluation-only cleanup and Terra/low restoration. Superseded OLD-009–012 and corrected the duplicate rule template that omitted the full-exam takeaway. Canonical rules now live only in Inputs/RULES.md.

- 2026-12-03 — Approved immediate-review refinement: USR-116 v2 interleaves generation/validation/review/checkpoint per field. Added USR-121 for genuinely empty categories and USR-122 for versioned pending-review resumption. Superseded OLD-013–015 (separate review loop, duplicate empty-list wording, ambiguous accepted-field meaning). Shared stage execution replaces duplicate runtime loops; final contract stays 3.0.0 and complete-document audit remains last.

- 2026-12-03 — Approved USR-123–125 for the one-time historical takeaway refresh. Existing terms alone may be reclassified; historical scores are labeled, evidence stays immutable, full-exam copies share decisions, missing links are extracted deterministically, and isolated tests precede an explicit rollback-protected application. OLD-016 records the narrow exception to the earlier Markdown cleanup restriction. The approved plan is retained in `tests/historical_takeaway_refresh/APPROVED_PLAN.md`.
# Architecture migration in progress (2026-12-04)

Approved relocation of shared Python code under `src/` supersedes old module
locations. The prompt's path references were updated; the historic manifest
retains its original prompt hash as a historical record. The field-evidence CSV,
native-agent replacement and new cleanup ownership rules are not yet fully wired
into production and must not be reported as complete.

- 2026-12-04 — Resolved rule-ID collisions: the historical refresh retains
  USR-124 and USR-125; architecture portability and field-evidence rules are
  renumbered USR-129 and USR-130. Updated their replacement references without
  changing either rule's scope or implementation status.


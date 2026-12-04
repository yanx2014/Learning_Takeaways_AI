# Architecture migration rule ledger

Status: approved design; implementation is pending. The historical plans remain
unchanged. This ledger records intended changes, not claims that they have
already been implemented or verified.

| Existing rule or behavior | Approved resolution | Verification before activation |
| --- | --- | --- |
| First-party Python is distributed across several roots | Move maintained Python and Python tests under `src/`; preserve supported CLI behavior. Inventory unrelated course material separately. | Package import, CLI and fixture integration tests |
| Definitions and thresholds are duplicated | Maintain authoritative shared contracts and refer to them from skills and adapters. | Contract and package-reference tests |
| Some instructions describe six reviews including links | Five semantic fields receive immediate review; links use deterministic extraction. | Stage-order and link-isolation tests |
| Persistent conversations are used as workers | Use native subagents where supported; report unavailable capabilities. | Adapter capability and mocked dispatch tests |
| Semantic calls share a global lock | Investigate the lock, then introduce bounded concurrency without weakening state and output locks. | Duplicate-dispatch and concurrent-commit tests |
| Fresh context is treated as independent verification | Record actual review provenance. | Evidence provenance tests |
| Historical and architecture rules reused USR-124 and USR-125 | Preserve historical IDs and assign the later portability and reporting rules USR-129 and USR-130; keep their existing status. | Rule-ID uniqueness test and changelog |
| Legacy cleanup may archive active chats and retry deletion | Remove that fallback. Only verified inactive matching worker chats are eligible for scoped deletion. | Mocked ownership, active-status and main-chat checks |
| Cleanup may remove unrecognized files | Remove only registered run-owned temporary artifacts. | Unknown-file preservation and path containment tests |
| Execution matrices are required | Replace with field-evidence CSV after coverage and provenance validation. Six production reports were validated and legacy exam matrices retired with recovery receipts. The standalone aggregate command now routes through the guarded report migration, and standalone question runs no longer write matrices. | Fixture migration, CSV escaping, production audit and standalone aggregate integration |
| Historical evidence and corrected Markdown may differ | Preserve both and expose the difference in provenance. | Receipt-to-output consistency checks |
| Repository preparation can include private runtime material | Use an ignored preparation folder and an explicit staging inventory. | Inspect staged files and package contents before commit |
| Prior plan excluded course material and generated outputs from repository packaging | The later user instruction requests the course and four output types in the repository after security review. Course example Python remains a separate `src/` layout exception; do not stage nested Git metadata. | Inventory and scan each selected file, inspect binary content as applicable, and verify no nested gitlink is staged |
| Terminal guidance may duplicate rules or imply unsupported provider options | Maintain a shared terminal reference with tested Codex and Claude Code examples for each skill; keep contracts authoritative and label unverified capabilities. | Fixture CLI tests, shell checks and bounded provider smoke tests when available |
| Existing CLI examples reference pre-migration paths | Keep existing behavior until compatibility tests pass, then update README and examples together. | Installed CLI and documentation checks |

An approved rule is not operational until its dependent code, documentation,
and tests are updated together. Preserve prior evidence and plans as historical
records; report unverifiable historical decisions as uncertain.

The original manifest recorded `Inputs/PROMPT.md` with SHA-256
`90bd9fee98335e239926b7031d5da7712ab4cb8a9c58aef4574f5e6832797cbe`.
Relocating code references and documenting the transitional runtime changed that file to
`02afc00ec3ddba6bdbf85ec8f44a11036ebc0a29261ca2eb2f42b1795f15cd15`;
the historical manifest is preserved rather than rewritten.

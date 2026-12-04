# Latest approved implementation plan

The plan and amendment below were approved by the user. References to waiting for approval are historical. The user subsequently requested inclusion of the four output types and the CCDV course where publication is safe, and commits only at the approved checkpoint boundaries. Preserve historical plans and inspect security-sensitive content before staging.

---

The revised plan below replaces the earlier architecture proposal once you approve it. **This turn was read-only:** I inspected the saved plan, project layout, test imports, Git state, and `.gitignore`. Implementation remains paused.

I interpret “bash commands … a folder for GitHub repository filling which will be gitignored” as a request for documented Bash commands and a local, ignored folder used to prepare repository uploads. That preparation folder will contain no unique implementation files.

### 1. Establish the architecture and Python placement

**All first-party Python files will live under `src/`, including tests, migration helpers, packaging tools, and executable Python fixtures.** New implementation will not begin until this layout is approved.

```text
Learning Takeways/
├── src/
│   ├── learning_takeaways/
│   │   ├── __main__.py
│   │   ├── extraction/
│   │   ├── generation/
│   │   ├── verification/
│   │   ├── reporting/
│   │   ├── orchestration/
│   │   ├── hooks/
│   │   ├── adapters/
│   │   │   ├── codex/
│   │   │   ├── claude_code/
│   │   │   └── chatgpt/
│   │   ├── migrations/
│   │   └── tooling/
│   └── tests/
│       ├── unit/
│       ├── integration/
│       ├── security/
│       └── fixtures/
├── skills/
│   ├── create-learning-takeaways/
│   └── review-takeaway-evidence/
├── schemas/
├── config/
├── docs/
├── scripts/bash/
├── .github/workflows/
├── .repo-preparation/          # Gitignored local preparation
├── pyproject.toml
├── Inputs/
├── Outputs/
├── State/
└── Runtime/Temporary/
```

Move first-party Python from the root, `Source/`, `Runtime/Skill/`, and existing test directories into this layout. Update imports, entry points, configuration, subprocess commands, documentation, and test discovery together.

Preserve command behavior through installed entry points or non-Python launchers; do not leave Python compatibility wrappers outside `src/`.

The course-material directory contains separate example Python files. Inventory its ownership before moving anything. Keep unrelated course material and model-evaluation artifacts outside this migration and repository packaging; report any resulting exception to a literal workspace-wide “all Python” rule.

Historical approved plans remain unchanged. Record the new approval separately.

### 2. Establish authoritative rules and migration boundaries

Create a rule ledger identifying each rule’s source, status, replacement, affected components, and acceptance tests.

Use one authoritative definition for:

- Concept categories and permitted empty categories.
- Field execution order and immediate review.
- Evidence requirements, scoring, and verdicts.
- Deterministic link extraction.
- Output contracts, cleanup ownership, and checkpoint compatibility.

Inventory and hash protected outputs before migration. Preserve historical evidence and previously corrected Markdown, including their documented differences.

### 3. Separate the two skills

**Create learning takeaways** coordinates extraction, generation, immediate review, checkpointing, and finalization.

**Review takeaway evidence** reviews one generated semantic field and returns structured findings.

Both reference shared contracts. Python handles extraction, validation, score calculation, links, rendering, and reporting.

Keep skill instructions concise and package required references explicitly. Source-tree Python stays under `src/`; generated distributable packages may contain copied runtime code and will be validated separately.

### 4. Support Codex, Claude Code, and ChatGPT honestly

Implement adapters around the shared core. Each checks:

- File and script execution access.
- Native subagent availability.
- Structured responses.
- Model and effort support.
- Persistent checkpoints.
- Cancellation and execution status.

Keep Terra/low as the accepted Codex baseline. Do not claim equivalent support in another runtime without testing its available capabilities.

Unsupported mandatory capabilities block the affected workflow with an actionable explanation. Persistent user conversations must not substitute for native subagents.

### 5. Implement native subagent orchestration

Preserve:

- Up to 15 questions per batch.
- Five logical jobs, each covering up to three consecutive questions.
- One native subagent per active job.
- Sequential question execution within each job.
- Queuing when the runtime permits fewer concurrent agents.

The parent owns assignments, shared state, output commits, aggregation, and cleanup. Workers return structured results for assigned questions.

For every question:

```text
Agentic concepts → immediate review
CS concepts → immediate review
Situation → immediate review
Solution → immediate review
Recommendations → immediate review
Deterministic links → final validation
```

Bind jobs and checkpoints to source hashes, contract versions, and runtime identity. Reject duplicate assignments and stale results.

Investigate the current global semantic lock before replacing it with bounded concurrency. Retain appropriate shared-state and write locks.

### 6. Enforce hooks and security guardrails

Hooks return `ALLOW`, `BLOCK`, or `REVIEW_REQUIRED`. Critical protections also run in core code.

| Boundary | Required protection |
|---|---|
| Run startup | Configuration, capabilities, protected paths, exclusive ownership |
| Extraction | Supported format, size limits, question boundaries, source hash |
| Dispatch | Assignment ownership, range, permissions, concurrency |
| Model call | Minimum context; source content treated as untrusted data |
| Generated response | Schema, quotations, claim coverage, assigned question |
| Immediate review | Complete claim coverage; deterministic score calculation |
| Output commit | Resolved destination containment, expected hashes, allowed artifacts |
| Commit readback | File integrity and durable checkpoint |
| Cleanup | Registered, run-owned temporary files only |
| Aggregation | Unique questions, completeness, individual/full consistency |
| Conversation deletion | Ownership, literal match, inactivity, main-chat exclusion |
| Release | Tested package, complete references, sensitive-data exclusion |

Use argument arrays for subprocess execution. Do not interpolate source content into shell commands.

Reject traversal and unsafe symlink/junction paths. Extraction must not automatically fetch links.

Distinguish quota, authentication, transient transport, malformed-response, and uncertain-delivery failures. Preserve recoverable state and prevent duplicate submissions.

### 7. Replace execution matrices safely

Create:

```text
Outputs/<exam>/takeaway_field_evidence.csv
```

Columns:

```text
exam,question_number,field_path,claim_id,claim_text,
quotation,quotation_source,text_match_verdict,
semantic_status,relevance_score,claim_score,claim_verdict,
field_score,field_verdict,field_issues,
contract_version,evidence_json_path,classification_provenance
```

Generate one row per claim, with status rows for empty or unassessed fields.

Preserve recorded scores and verdicts. Keep links unscored. Expose historical classification provenance without presenting old scores as fresh reviews.

Handle multiline evidence and spreadsheet formula injection without modifying canonical JSON.

Generate and validate replacements before deleting verified legacy matrices. Update consumers, cleanup rules, tests, and the completion verifier together.

Retain the three established per-question deliverables.

### 8. Restrict legacy conversation cleanup

Use supported conversation tools for a one-time migration.

A candidate must:

1. Belong to the verified Learning Takeways project or worker registry.
2. Contain literal `Asynchronous job ` in its title or accessible messages.
3. Be inactive.
4. Be different from this main chat.

Check whether deletion would also remove attached or child chats before acting.

Keep a compact receipt of ownership, match location, ID, and outcome. Leave uncertain candidates untouched. Remove the archive-and-retry fallback for active chats.

Normal future execution uses native subagents and requires no persistent worker-chat deletion.

### 9. Add comments and operational documentation

Document interfaces, trust boundaries, ownership, failure recovery, checkpoint compatibility, and historical-score handling.

Remove obsolete comments and duplicated instructions. Comments should explain consequential decisions rather than repeat the code.

Provide architecture, adapter capability, hooks, migration, testing, and release documentation.

### 10. Add explicit unit and integration coverage

All Python tests live under `src/tests/`. Normal tests use fixtures and temporary directories, excluding model evaluation and real exam outputs.

| Area | Unit tests | Integration tests |
|---|---|---|
| Package migration | Import and entry-point contracts | Installed package runs outside the repository directory |
| Extraction | MD/HTML boundaries, links, malformed inputs | Equivalent question extraction through the CLI |
| Semantic stages | Order, empty categories, quotation and review validation | Complete question through all five immediate reviews |
| Subagents | Range partitioning, concurrency, duplicate rejection | Fifteen-question batch through a fake native-agent adapter |
| Checkpoints | Fingerprints, incompatible state, retry decisions | Interrupted execution resumes without repeating accepted work |
| Output commits | Hash checks, permitted destinations, unchanged files | Fault injection, recovery, and individual/full consistency |
| CSV reporting | Claims, empty fields, provenance, escaping | Fixture migration, consumer validation, and safe rerun |
| Cleanup | Ownership and protected-path decisions | Unknown files survive; registered temporary files are removed |
| Adapters | Capability and failure classification | Contract tests for supported execution paths |
| Skills | References and package contents | Build, unpack, and validate both packages |
| Conversation cleanup | Main/active/unowned candidate rejection | Mocked inventory, eligibility, deletion, and receipt |
| Security | Injection, traversal, symlinks/junctions | Attempts cannot cross filesystem or tool boundaries |

Also test quota exhaustion, uncertain delivery, locked unchanged outputs, and concurrent commits.

Use a separate read-only integration audit against real outputs to check counts, links, consistency, and preservation. Production migration requires explicit apply mode.

Live runtime tests remain separately authorized and bounded. Mock tests do not establish live platform compatibility.

### 11. Add Bash commands and ignored preparation storage

Create documented Bash commands for:

- Environment setup and package installation.
- Unit, integration, and security tests.
- Skill-package builds.
- Repository content preparation and inspection.
- Git checkpoints and PR preparation.

Store maintained Bash scripts in `scripts/bash/`.

Use `.repo-preparation/` for temporary manifests and staged upload previews, and add it to `.gitignore`. It must never hold the only copy of required code or documentation.

Use an explicit inclusion policy when preparing repository contents. Check for credentials, runtime data, personal paths, caches, and unintended exam/course content before staging.

Test Bash scripts in CI; document Windows Git Bash/WSL prerequisites. Python CLI behavior must not depend on Bash availability.

### 12. Introduce CI/CD

| Trigger | Required workflow |
|---|---|
| Pull request | Architecture checks, formatting/lint, unit, fixture integration, security, schema and skill validation |
| `main` update | Repeat validation and build packages |
| Version tag | Publish tested packages and release notes |
| Explicit evaluation request | Bounded live-model evaluation |

Test Windows and Linux. Verify that tracked first-party Python files are under `src/`.

Use controlled dependencies, SHA-pinned external actions, minimal permissions, and isolated release credentials.

Ordinary CI must not process real exams, delete chats, or consume inference quota.

### 13. Resolve conflicting, duplicate, and obsolete rules

| Existing issue | Resolution |
|---|---|
| Python spread across root, `Source/`, runtime, tools, and tests | Consolidate first-party Python under `src/` |
| Earlier plan places Python tests/helpers in `tests/` or `tools/` | Supersede those placements; preserve historical plan text |
| Existing imports depend on path injection | Replace with package imports and installed entry points |
| Multiple copies of definitions and thresholds | Keep one authoritative contract |
| Six-field or semantic link review instructions | Replace with five semantic reviews and deterministic links |
| Persistent worker conversations | Replace with native subagents |
| Global lock defeats asynchronous execution | Separate bounded model concurrency from state/write locking |
| Fresh context described as independent verification | Record actual review provenance |
| Blanket deletion prohibition versus approved worker cleanup | Apply only the narrow, verified cleanup exception |
| Archive-and-retry deletion | Remove |
| Delete every unexpected output file | Delete only registered owned artifacts |
| Legacy matrix requirement | Replace with validated field-evidence CSV |
| Corrected Markdown differs from historical evidence | Preserve divergence and expose provenance |
| Packaging duplicates maintained Python sources | Build copies from `src/`; never maintain separate implementations |
| Ignored repository-preparation folder could hide required files | Keep authoritative sources tracked outside it |
| Earlier implementation approval versus this refinement | Pause implementation until this revised plan is approved |

Update the ledger, changelog, documentation, and relevant tests before applying each superseding rule.

### 14. Execute and commit at tested checkpoints

First inspect remote `create_lessons` and reconcile it safely with the local checkout. **Current local Git state is `master`, no remote, and untracked project files**, so a blanket add or checkout is inappropriate.

| Checkpoint | Commit scope | Required evidence |
|---|---|---|
| 1 | Approved rules, package layout, Python migration | Import, CLI compatibility, discovery and baseline tests |
| 2 | Shared contracts, hooks, adapters, native orchestration | Unit, integration, security and recovery tests |
| 3 | Evidence CSV migration and scoped cleanup | Preview/apply validation, preservation audit, cleanup receipts |
| 4 | Skills, Bash tooling, CI/CD and documentation | Package tests, Windows/Linux checks, final regression report |

Commit and push to `create_lessons` after each checkpoint passes. Do not commit unrelated local artifacts.

Finish by opening a pull request to `main` describing changes, tests, migration results, and remaining limitations. **You will approve and merge it manually.**

Completion requires passing applicable checks, preserved outputs, validated CSV replacements, documented runtime support, verified cleanup outcomes, and honest reporting of anything that cannot be established.

**What I did:** reviewed the existing architecture and Git state, consolidated Python placement into `src/`, expanded unit/integration acceptance coverage, added Bash and ignored preparation-folder requirements, and revised the conflict strategy and commit checkpoints. No files, conversations, or Git history were changed. Implementation awaits your approval.


---

# Plan amendment: Codex and Claude Code terminal controls

This amendment extends the approved architecture plan and its later refinement.
It does not replace the historical plan or claim that the commands exist today.

## Scope and documentation

Provide a single maintained terminal reference in `docs/terminal-controls.md`,
linked from both skill entry points and the project README. Document both
`create-learning-takeaways` and `review-takeaway-evidence` for Codex CLI and
Claude Code CLI. Keep shared workflow rules in the contracts rather than
copying them into each platform section.

Verify actual installed CLI versions, supported invocation syntax, skill
discovery and relevant official documentation at implementation time. Clearly
distinguish project commands from provider commands, interactive skill invocation
from non-interactive execution, and supported capabilities from proposed ones.
Do not present placeholders, unsupported flags, or an untested command as a
working invocation. Record versions and any platform limitations.

## Terminal reference requirements

For each platform and each skill include copyable, tested examples for:

1. Prerequisites, installation or discovery, working directory and capability
   checks; show how to inspect help and configuration without exposing secrets.
2. Explicit selection of the intended skill and a bounded fixture or question;
   explain how the reviewer receives its field and evidence without allowing it
   to bypass immediate review or rewrite unrelated fields.
3. Supported options for source and destination, question range, batch/job
   limits, model and effort, permissions, and structured output. Explain defaults,
   valid values, precedence, quoting paths with spaces, and unsupported options.
4. Preview or validation, actual execution, status, logs, cancellation, safe
   resume, failure interpretation, and output verification. Document exit codes
   only when implemented and tested. Keep destructive operations explicitly
   separate from read-only examples.
5. Bash and PowerShell examples where syntax differs, including Windows paths;
   use placeholders for user-specific paths and no embedded credentials.

Explain each command and its effect, including whether it calls a model, writes
files, or requires native subagents. Do not promise control of a setting that the
underlying runtime does not expose. Never instruct users to disable security
controls merely to make a run work.

## Comments and validation

Add concise comments in shell examples and relevant code explaining non-obvious
options, trust boundaries, and recovery. Keep executable commands separately
copyable and avoid restating shared business rules in comments.

Add fixture-based tests for project CLI options, argument handling, path quoting,
read-only modes, invalid options, exit status, and both skill routes. Validate
shell examples where practical with fake provider executables and no model calls;
perform separately authorized, bounded real CLI smoke tests where available.
Record unavailable environments as unverified, not passing.

## Reconciliation

- The existing Bash-command requirement remains; PowerShell examples supplement
  it for Windows. Python implementation and Python tests remain under `src/`.
- Platform skill-invocation syntax is documented per runtime; shared field order,
  scoring and security rules remain authoritative in the core contracts.
- The existing CLI is preserved until its replacement passes compatibility tests;
  old README examples are updated only when the replacement is verified.
- Native subagent capability must be checked; CLI documentation must not imply
  that persistent conversations are equivalent to native subagents.
- Codex's Terra/low baseline applies only when the installed runtime supports it;
  Claude Code settings are verified independently. No provider model equivalence
  or cost guarantee is assumed.
- Read-only preview and production execution are distinct. No documented command
  silently deletes chats, unknown files, or existing exam artifacts.

Add terminal documentation and tests to the skill/adapters checkpoint, run the
relevant checks before that commit, and include limitations in the final PR.

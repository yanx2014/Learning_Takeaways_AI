# Terminal controls and verification status

This reference covers both skills on Codex CLI and Claude Code CLI. Shared stage order, evidence rules, scores and security controls remain in the core contracts; see [portability](portability.md). Provider CLI flags are not project CLI flags.

## What was verified

On 2026-12-04, this Windows environment returned `codex-cli 0.173.0` and `2.1.246 (Claude Code)`. The following local commands exited successfully without model calls:

```powershell
codex --version
codex --help
codex exec --help
codex exec resume --help
claude --version
claude --help
```

The same commands are valid Bash argument forms. Codex emitted denied temporary-alias cleanup warnings in the restricted environment; its help still returned. No credential file was read or printed. Do not dump provider configuration wholesale to diagnose a command.

Local help confirms Codex's `--model`, `--sandbox`, `-C`, `-c`, `exec --json`, `--output-schema`, `--ephemeral` and explicit-ID resume syntax. Claude help confirms `--model`, `--effort`, `--permission-mode`, `--tools`, `--print`, `--output-format`, `--json-schema` and `--resume`. Claude's installed effort values are `low`, `medium`, `high`, `xhigh`, `max`; these are not a guarantee that every selected model accepts all values.

Fixture integration tests build and extract both actual source bundles into a
temporary path containing spaces, then import the packaged generation and
extraction modules and validate the packaged output schema in an isolated
Python process. That check uses the test environment's installed dependencies;
it does not install dependencies or establish provider discovery. Both skill
frontmatter files also passed the skill-creator validator.

**Model invocation, authentication, installed skill discovery, native-subagent production execution, and Linux shell execution have not been verified by these checks.** No inference was consumed. Do not report the examples below as successful semantic runs. A source bundle is incomplete until release checks establish adapters and the other runtime capabilities.

Provider documentation checked at implementation time describes Codex skill discovery and explicit skill selection in [Build skills](https://learn.chatgpt.com/docs/build-skills), and Claude's `.claude/skills/<name>/SKILL.md` discovery and `/name` invocation in [Extend Claude with skills](https://code.claude.com/docs/en/skills). Provider option semantics are documented in the [Claude CLI reference](https://code.claude.com/docs/en/cli-reference). Recheck installed help when versions change.

## Project setup and read-only checks

Run from the checkout root. Quote paths containing spaces. These commands create an isolated Python environment and install this project's declared dependencies; installation can access the package index but does not invoke models.

PowerShell:

```powershell
Set-Location -LiteralPath 'C:\path with spaces\Learning Takeways'
python -m venv .venv
& .\.venv\Scripts\python.exe -m pip install -e .
```

Bash:

```bash
cd '/path with spaces/Learning Takeways'
python -m venv .venv
.venv/bin/python -m pip install -e .
```

Installation commands are documented standard setup, not an assertion that the current migration has completed. Tests need pytest separately installed using the repository's tested dependency setup. Ordinary tests must use fixtures, never real exam processing or conversation deletion.

After setup, `python -m learning_takeaways.tooling.build_skills --help` displays project packaging options. Packaging takes `--project` (default current directory) and required `--output`; it writes ZIPs and fails with exit 2 on invalid or incomplete resources. It has no model, effort, source-question or subagent switches. Synthetic packaging tests establish reproducibility and rejection of missing runtime resources; they do not establish native runtime support.

The transitional `src/learning_takeaways/orchestration/codex_pipeline.py` is the legacy project entry point. Its `status` command reads state; `run`, `aggregate`, `setup`, migration and cleanup commands can write files or invoke models. Its previous worker implementation is not proof of native-subagent compliance. Use the README for transition status. Do not use a production `run` command to test skill installation. A replacement CLI with source/destination/range/status routes is pending; no invented `--source`, `--destination`, `--question-range`, `--batch-size` or `--job-size` flags are provided here.

## Install and discover the two skills

The canonical source folders are `skills/create-learning-takeaways` and `skills/review-takeaway-evidence`. Raw copies have checkout-relative documentation links. Release ZIPs rewrite those links and bundle the common source/schema snapshots. Do not copy the raw folders to an unrelated directory and assume their references still resolve.

Once release validation passes, build and extract the source bundles to a staging directory. Install the complete extracted skill folders into the provider's project skill directory: `.agents/skills/` for Codex or `.claude/skills/` for Claude Code. Preserve each folder's `references/` and `runtime/` directories. Do not overwrite an existing same-named installation without comparing it first. This operation changes discovery files, not exam outputs. The two skills can be installed together; the shared core remains one maintained source in the checkout.

Start the provider in the trusted checkout and inspect its skill picker/help before using a skill. In Codex, check `/skills` or the `$` picker for both names. In Claude Code, check command completion for `/create-learning-takeaways` and `/review-takeaway-evidence`. These discovery steps are documented provider behavior, **not locally exercised installations**. If either skill is absent, stop rather than treating a natural-language request as evidence of discovery.

## Explicit interactive skill requests

Start Codex from the checkout:

```powershell
# Single quotes preserve the literal TOML string; no sandbox bypass is used.
codex -C "$PWD" --sandbox read-only --model gpt-6.1-terra -c 'model_reasoning_effort="low"'
```

```bash
codex -C "$PWD" --sandbox read-only --model gpt-6.1-terra -c 'model_reasoning_effort="low"'
```

The Terra/low selection is the project's accepted Codex baseline, subject to runtime availability. `-c` is a provider configuration override, not a way to bypass the project's model allow-list. The read-only sandbox does not permit production artifact commits. Once discovery and native-subagent checks pass, a deliberately bounded **readiness request** in the Codex composer is:

```text
$create-learning-takeaways
For Question 1 only, inspect this synthetic source and report whether this host can execute the required native-subagent workflow. Do not write artifacts or call external tools. Stop if capabilities are missing.
Question: Which transport protects an HTTP connection in transit?
Correct answer: HTTPS.
Explanation: Use HTTPS to encrypt the connection in transit.
```

For the reviewer route, paste this independent field request in the same provider's composer only after the skill is discovered:

```text
$review-takeaway-evidence
Review only takeaway.solution for synthetic Question 1; do not generate or rewrite other fields.
Source explanation: Use HTTPS to encrypt the connection in transit.
Value: Use HTTPS to encrypt the connection in transit.
Evidence: [{"claim_id":"q1_solution_1","field_path":"takeaway.solution","claim_type":"fact","claim_text":"Use HTTPS to encrypt the connection in transit.","quotation":"Use HTTPS to encrypt the connection in transit.","quotation_source":"explanation"}]
Return the verifier response only. No tools, writes, or network access.
```

These are requests for semantic execution and may consume quota. They are **not executed smoke-test results**. A standalone reviewer request tests that skill's shape; it cannot substitute for or retroactively certify immediate review in a production question.

For Claude Code, start an interactive session from the checkout:

```powershell
# Plan mode is a readiness boundary; it is not permission to commit production output.
claude --permission-mode plan
```

```bash
claude --permission-mode plan
```

Use the same bounded source/request text above, replacing the first line with `/create-learning-takeaways` or `/review-takeaway-evidence`. This is Claude's documented skill syntax, distinct from Codex's `$name` syntax. Do not pass `gpt-6.1-terra` as a Claude model. This project has not verified a Claude model/effort pair as semantically equivalent to Terra/low.

## Non-interactive execution and option boundaries

Codex `exec` and Claude `--print` can invoke models. No non-interactive skill execution has been smoke-tested for this project; batch production through these provider commands remains unverified. In particular, CLI flags do not prove the host exposes the native-subagent mechanism required by the production scheduler.

| Concern | Codex provider control | Claude provider control | Project boundary |
|---|---|---|---|
| Working directory | `-C` | Start in the intended directory | Resolve project root before loading state |
| Model/effort | `--model`, `-c` configuration | `--model`, `--effort` | Verify support; no silent model substitution |
| Structured output | `exec --json` is event JSONL; `--output-schema` constrains the response | `--output-format` selects envelope; `--json-schema` constrains the response | Event JSON is not finalized evidence |
| Permissions | `--sandbox read-only` for readiness | `--permission-mode plan` for readiness | Do not disable safeguards to make a run pass |
| Source/destination/range | No project-specific CLI flags | No project-specific CLI flags | Typed project adapter routes pending |
| Batch/jobs | Provider flags do not establish project batching | Same | Five logical jobs, up to three sequential questions, constrained by real native capacity |

Provider explicit arguments override their defaults only as documented by that installed version. Project rules and hook checks still apply. Read-only readiness and actual output commits must be separate operations. Quota status and reset controls are not exposed by the help commands above; do not invent a quota-resume flag.

## Status, logs, cancellation and safe resume

For help/readiness checks, inspect the terminal exit status immediately (`$LASTEXITCODE` in PowerShell, `$?` in Bash). Do not assign production exit-code meanings to provider failures without inspecting their structured result and actual delivery state. Project packaging uses 0 for success and 2 for invalid/incomplete input; other pending CLI routes have no promised exit contract.

Stop a foreground local CLI with Ctrl+C and confirm it is no longer active before resuming. Interrupting a provider does not prove that a remote model turn or native worker stopped; check actual host status. Never launch a second implementation run merely because output stopped appearing.

The installed help supports `codex exec resume SESSION_ID PROMPT` and `claude --resume SESSION_ID`. These are **provider conversation** resume forms, not validated project-checkpoint resume. Do not use `--last`/`--continue` when exact ownership matters. Do not use a persistent provider session as a native-subagent substitute. The project must validate source/runtime/sequence fingerprints and prior output hashes before resuming a saved stage.

Keep logging limited to IDs, timestamps, status, hashes, token counts, and bounded errors. Do not enable verbose provider logging as a default or paste credentials into prompts. After execution, verify all question artifacts and the exam-level field-evidence CSV through the project validator; a successful provider turn alone is insufficient. Production validation/status/log commands for the replacement CLI remain pending and must be documented only after implemented tests pass.

## Destructive maintenance is separate

None of the examples above deletes conversations, unknown files, or existing exam artifacts. Legacy conversation deletion is a separately authorized exact-ID maintenance operation with ownership, literal-text, inactive-status and main-chat checks. It is not a terminal setup, readiness, or resume step. Never archive an active chat to force deletion.

## Remaining verification work

- Complete shared runtime migration and resource loading, then test editable installation and extracted bundles.
- Implement and fixture-test the replacement project CLI, argument quoting, both skill routes, explicit source/destination/range options, read-only modes and failure codes.
- Test actual skill discovery and bounded model execution separately on Codex and Claude Code where authorized and quota is available.
- Test native subagent capability, cancellation, status and recovery through each adapter; reject unsupported environments.
- Run Bash examples on Linux; the present verification host is Windows.

Until these checks pass, provider help compatibility is verified while end-to-end skill execution remains unverified.

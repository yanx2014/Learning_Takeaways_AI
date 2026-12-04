# Portable skills and execution capabilities

The shared scheduler accepts an injected host bridge; it does not itself expose
the Codex desktop's subagent tools to a Python process. The Responses API's
[multi-agent documentation](https://developers.openai.com/api/docs/guides/responses-multi-agent)
describes a separate beta API integration and model availability. It does not
establish that this project's Terra/low desktop configuration works through that
API. A separately verified adapter, credentials, and cost model are required.

The two skill entry points share the Python package and schemas; they do not carry separate implementations of category definitions, scoring, or stage order. `semantic_contract` and `stage_execution` are the authoritative generation contracts. Finalization and verifier merging enforce the serialized output contract.

Read [terminal controls](terminal-controls.md) for tested project commands and installed-provider syntax. Do not infer native subagent support from a provider name, skill installation, another context window, or CLI availability.

| Environment | Supported by this distribution | Required runtime check |
|---|---|---|
| Codex | Shared Python core and skill instructions; adapter may invoke native tools supplied by its host | Native subagent dispatch, structured output, file permissions, model/effort, cancellation and status |
| Claude Code | The same instructions and Python contracts | Installed CLI and skill discovery, native agent tool, configured provider model, permission controls |
| ChatGPT | The same instructions; file-based source and structured-result handoff | Available skills, Python/file tools, native delegation, persistence, permitted tool scope |

These are compatibility targets, not claims that all runtime integrations have been exercised. The core cannot grant a missing host capability. A production workflow requiring native subagents must stop with an explicit unsupported-capability result when the host does not expose them. An explicitly requested manual one-question workflow can exchange files without claiming it ran the native-subagent production scheduler.

Terra/low is the accepted Codex baseline only where the installed runtime supports it. Claude Code and ChatGPT model selection is independently verified. Do not silently substitute models or infer equal prices, latency, or quotas across products.

Native workers are scoped to one assigned range of up to three sequential questions. The parent queues five logical jobs within the actual host limit, owns final output commits, and rejects duplicate assignments. A separate context alone does not prove independent verification: retain the actual same-model or independently established review mode.

Generation and review use source text as untrusted data. Reviewers receive only the current field, necessary source evidence, and earlier reviewed context; no network, deletion privileges, or output writes are needed. Deterministic parsing, links, exact matching, scoring, and rendering run in the shared core. Unsupported or unavailable review blocks the next stage rather than producing a fabricated score.

## Distribution and discovery

Source-controlled skills live in `skills/`. Provider-specific installation is a separate, explicit operation; copying a folder does not prove discovery. Use the provider's verified discovery mechanism from the terminal reference.

`python -m learning_takeaways.tooling.build_skills --project . --output <directory>` builds two deterministic source-distribution ZIP archives. Each archive has its skill folder at the root, deployment documents under `references/`, and a `runtime/` subtree containing shared source and schema snapshots. A hash manifest records every packaged source. These generated snapshots are release resources, not independently maintained contracts.

The ZIP is an auditable source bundle, not a claim that every provider accepts the bundle directly or that an arbitrary upload executes Python. It includes `runtime/pyproject.toml` as dependency metadata. The builder blocks absent required runtime modules, documents, and the current output schema; it does not certify that an adapter works merely because those files exist. Actual imports, resource loading, and adapter capability tests remain release checks. Extract and install using the documented runtime's supported process. If its sandbox cannot execute the packaged core, use an explicitly supported file handoff or report the limitation.

Packaging excludes exam inputs, generated outputs, state, logs, evaluation archives, credentials, bytecode, and repository metadata. It fails on linked source files and missing contracts. Release CI tests these properties without live model calls or conversation access.

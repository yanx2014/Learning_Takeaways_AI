> Historical v2 workflow reference. For new runs, SKILL.md and semantic_contract.py define contract 3.0.0: five ordered semantic stages, then deterministic unscored links. Six-review/link-selection instructions below are superseded.

# Standalone Python orchestrator

This runtime executes the complete skill without Claude Code, Codex, or MCP. Its default provider is local Ollama using `qwen3.5:4b` at `http://localhost:11434`.

The local defaults allow 900 seconds per request, cap output at 3,072 tokens so the Q3 prompt and response fit the observed 4,096-token context, and request `think: false` because this pipeline needs schema-constrained JSON rather than a separate reasoning trace. Override the first two values with `--timeout-seconds` and `--max-output-tokens` or TOML settings when the selected model requires different limits.

Run commands from the `Runtime/Skill` directory so the existing deterministic modules are importable.

```powershell
python -m takeaway_orchestrator validate-config
python -m takeaway_orchestrator dry-run --source tests/fixtures/q3_extraction.json --questions 3
python -m takeaway_orchestrator run --source tests/fixtures/q3_extraction.json --questions 3
```

`dry-run` performs no model call and writes no run output. A real run writes exactly three deliverables under `orchestrator_outputs/question_N`: `question_N_evidence.json`, `question_N_takeaways.md`, and `question_N_evidence.md`. Temporary responses, the typed JSON matrix, and a resumable manifest are stored under `.orchestrator_runs`. The single durable `execution_matrix.csv` is written at the output root.

To resume a run:

```powershell
python -m takeaway_orchestrator resume --run-id RUN_ID
```

Use `--config orchestrator.example.toml` to load TOML settings. Provider credentials are referenced only by an environment-variable name through `api_key_env`; secret values are never written to the manifest.

Supported provider kinds are `ollama`, `openai-compatible`, `openai`, and `anthropic`. The latter three are optional overrides. Ollama remains the default.


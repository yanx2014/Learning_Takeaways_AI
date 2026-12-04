"""Command-line interface for the standalone takeaway orchestrator."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from learning_takeaways.generation import finalize_takeaway as finalizer

from .config import OrchestratorConfig, ProviderConfig, load_config
from .workflow import Orchestrator, load_source
from .matrix import write_csv


def _common(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("--config", help="Optional TOML configuration file.")
    parser.add_argument("--provider", dest="kind", choices=["ollama", "openai-compatible", "openai", "anthropic"])
    parser.add_argument("--model", help="Model name. Default: qwen3.5:4b")
    parser.add_argument("--base-url", help="Provider base URL. Default: http://localhost:11434")
    parser.add_argument("--api-key-env", help="Environment-variable name containing a provider key; the key is never persisted.")
    parser.add_argument("--timeout-seconds", type=float, help="Per-model-request timeout. Local Ollama default: 900.")
    parser.add_argument("--max-output-tokens", type=int, help="Maximum generated tokens. Local Ollama default: 3072.")
    parser.add_argument("--output-root")
    parser.add_argument("--state-root")


def _config(args: argparse.Namespace) -> OrchestratorConfig:
    return load_config(args.config, {
        "kind": getattr(args, "kind", None), "model": getattr(args, "model", None),
        "base_url": getattr(args, "base_url", None), "api_key_env": getattr(args, "api_key_env", None),
        "timeout_seconds": getattr(args, "timeout_seconds", None),
        "max_output_tokens": getattr(args, "max_output_tokens", None),
        "output_root": getattr(args, "output_root", None), "state_root": getattr(args, "state_root", None),
    })


def _result(value: Any) -> None:
    print(json.dumps(value, ensure_ascii=False, indent=2, default=str))


def validate_config(args: argparse.Namespace) -> int:
    config = _config(args)
    _result({
        "valid": True, "generator": config.generator.public_dict(), "verifier": config.verifier.public_dict(),
        "output_root": config.output_root, "state_root": config.state_root,
        "credentials_present": {
            "generator": not config.generator.api_key_env or bool(config.generator.api_key),
            "verifier": not config.verifier.api_key_env or bool(config.verifier.api_key),
        },
    })
    return 0


def dry_run(args: argparse.Namespace) -> int:
    config = _config(args)
    records = load_source(args.source, args.questions)
    _result({
        "valid": True, "mode": "DRY_RUN", "model_calls_executed": 0,
        "questions": [item["question_number"] for item in records],
        "planned_calls_per_question": {"generator": 1, "field_verifiers": 6},
        "generator": config.generator.public_dict(), "verifier": config.verifier.public_dict(),
    })
    return 0


def run_command(args: argparse.Namespace) -> int:
    config = _config(args)
    result = Orchestrator(config).run(args.source, args.questions)
    _result({
        "run_id": result.run_id, "completed": result.completed, "failed": result.failed,
        "output_root": result.output_root, "state_dir": result.state_dir,
    })
    return 2 if result.failed else 0


def resume_command(args: argparse.Namespace) -> int:
    manifest_path = Path(args.state_root) / args.run_id / "manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    generator_values = dict(manifest["generator"])
    verifier_values = dict(manifest["verifier"])
    if args.timeout_seconds is not None:
        generator_values["timeout_seconds"] = args.timeout_seconds
        verifier_values["timeout_seconds"] = args.timeout_seconds
    if args.max_output_tokens is not None:
        generator_values["max_output_tokens"] = args.max_output_tokens
        verifier_values["max_output_tokens"] = args.max_output_tokens
    generator = ProviderConfig(**generator_values)
    verifier = ProviderConfig(**verifier_values)
    config = OrchestratorConfig(
        generator=generator, verifier=verifier, output_root=Path(manifest["output_root"]),
        state_root=Path(manifest["state_root"]), max_attempts=args.max_attempts,
        group_size=args.group_size, max_workers=args.max_workers,
    )
    result = Orchestrator(config).run(
        manifest["source"], manifest["questions"], run_id=args.run_id,
        resume_completed=[int(x) for x in manifest.get("completed", [])],
    )
    _result({"run_id": result.run_id, "completed": result.completed, "failed": result.failed})
    return 2 if result.failed else 0


def aggregate_command(args: argparse.Namespace) -> int:
    documents = [json.loads(Path(path).read_text(encoding="utf-8")) for path in args.inputs]
    schema = Path(finalizer.__file__).with_name("takeaway_output_schema.json")
    for document in documents:
        finalizer.validate_final_document(document, schema)
    documents.sort(key=lambda item: item["question_number"])
    output = Path(args.output_root)
    output.mkdir(parents=True, exist_ok=True)
    matrix_path = output / "execution_matrix.csv"
    rows = write_csv([Path(path) for path in args.inputs], matrix_path, args.expected_count)
    _result({"question_count": len(documents), "matrix": matrix_path, "rows": rows})
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    validate = sub.add_parser("validate-config", help="validate configuration without a network request")
    _common(validate); validate.set_defaults(func=validate_config)
    dry = sub.add_parser("dry-run", help="validate source and show the planned calls without writing or calling a model")
    _common(dry); dry.add_argument("--source", required=True); dry.add_argument("--questions", nargs="+", type=int, required=True)
    dry.set_defaults(func=dry_run)
    run = sub.add_parser("run", help="process one or more questions")
    _common(run); run.add_argument("--source", required=True); run.add_argument("--questions", nargs="+", type=int, required=True)
    run.set_defaults(func=run_command)
    resume = sub.add_parser("resume", help="continue an interrupted run without repeating completed questions")
    resume.add_argument("--run-id", required=True); resume.add_argument("--state-root", default=".orchestrator_runs")
    resume.add_argument("--max-attempts", type=int, default=4); resume.add_argument("--group-size", type=int, default=3)
    resume.add_argument("--max-workers", type=int, default=5)
    resume.add_argument("--timeout-seconds", type=float)
    resume.add_argument("--max-output-tokens", type=int)
    resume.set_defaults(func=resume_command)
    aggregate = sub.add_parser("aggregate", help="validate finalized question files and rebuild the execution matrix")
    aggregate.add_argument("--inputs", nargs="+", required=True); aggregate.add_argument("--output-root", required=True)
    aggregate.add_argument("--expected-count", type=int)
    aggregate.set_defaults(func=aggregate_command)
    return parser


def main() -> int:
    try:
        args = build_parser().parse_args()
        return int(args.func(args))
    except (OSError, ValueError, RuntimeError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2


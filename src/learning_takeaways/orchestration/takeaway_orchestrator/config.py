"""Configuration loading without storing credentials in files or run manifests."""
from __future__ import annotations

import os
try:
    import tomllib
except ModuleNotFoundError:  # Python 3.10 uses the compatible backport.
    import tomli as tomllib
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class ProviderConfig:
    kind: str = "ollama"
    model: str = "qwen3.5:4b"
    base_url: str = "http://localhost:11434"
    api_key_env: str | None = None
    timeout_seconds: float = 900.0
    temperature: float = 0.0
    max_output_tokens: int = 3072
    ollama_think: bool = False

    @property
    def api_key(self) -> str | None:
        return os.environ.get(self.api_key_env) if self.api_key_env else None

    def public_dict(self) -> dict[str, Any]:
        return asdict(self)

    def validate(self) -> None:
        if self.kind not in {"ollama", "openai-compatible", "openai", "anthropic"}:
            raise ValueError(f"Unsupported provider kind: {self.kind}")
        if not self.model.strip() or not self.base_url.startswith(("http://", "https://")):
            raise ValueError("Provider model and absolute HTTP(S) base_url are required.")
        if self.timeout_seconds <= 0 or self.max_output_tokens < 1:
            raise ValueError("timeout_seconds and max_output_tokens must be positive.")
        if self.api_key_env and not self.api_key:
            raise ValueError(f"Required environment variable is not set: {self.api_key_env}")


@dataclass(frozen=True)
class OrchestratorConfig:
    generator: ProviderConfig
    verifier: ProviderConfig
    output_root: Path
    state_root: Path
    max_attempts: int = 4
    group_size: int = 3
    max_workers: int = 5

    def validate(self) -> None:
        self.generator.validate()
        self.verifier.validate()
        if not 1 <= self.max_attempts <= 10:
            raise ValueError("max_attempts must be between 1 and 10.")
        if not 1 <= self.group_size <= 3 or not 1 <= self.max_workers <= 5:
            raise ValueError("group_size must be 1-3 and max_workers must be 1-5.")


def _provider(data: dict[str, Any], defaults: ProviderConfig | None = None) -> ProviderConfig:
    base = defaults.public_dict() if defaults else ProviderConfig().public_dict()
    base.update(data)
    return ProviderConfig(**base)


def load_config(path: str | Path | None, overrides: dict[str, Any]) -> OrchestratorConfig:
    data: dict[str, Any] = {}
    if path:
        with Path(path).open("rb") as handle:
            data = tomllib.load(handle)
    common = data.get("provider", {})
    generator = _provider({**common, **data.get("generator", {})})
    verifier = _provider({**common, **data.get("verifier", {})}, generator)
    if overrides.get("kind"):
        generator = _provider({"kind": overrides["kind"]}, generator)
        verifier = _provider({"kind": overrides["kind"]}, verifier)
    if overrides.get("model"):
        generator = _provider({"model": overrides["model"]}, generator)
        verifier = _provider({"model": overrides["model"]}, verifier)
    if overrides.get("base_url"):
        generator = _provider({"base_url": overrides["base_url"]}, generator)
        verifier = _provider({"base_url": overrides["base_url"]}, verifier)
    if overrides.get("api_key_env"):
        generator = _provider({"api_key_env": overrides["api_key_env"]}, generator)
        verifier = _provider({"api_key_env": overrides["api_key_env"]}, verifier)
    if overrides.get("timeout_seconds") is not None:
        generator = _provider({"timeout_seconds": float(overrides["timeout_seconds"])}, generator)
        verifier = _provider({"timeout_seconds": float(overrides["timeout_seconds"])}, verifier)
    if overrides.get("max_output_tokens") is not None:
        generator = _provider({"max_output_tokens": int(overrides["max_output_tokens"])}, generator)
        verifier = _provider({"max_output_tokens": int(overrides["max_output_tokens"])}, verifier)
    runtime = data.get("runtime", {})
    config = OrchestratorConfig(
        generator=generator,
        verifier=verifier,
        output_root=Path(overrides.get("output_root") or runtime.get("output_root", "orchestrator_outputs")),
        state_root=Path(overrides.get("state_root") or runtime.get("state_root", ".orchestrator_runs")),
        max_attempts=int(runtime.get("max_attempts", 4)),
        group_size=int(runtime.get("group_size", 3)),
        max_workers=int(runtime.get("max_workers", 5)),
    )
    config.validate()
    return config


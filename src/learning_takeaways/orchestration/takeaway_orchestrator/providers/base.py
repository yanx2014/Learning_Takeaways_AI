from __future__ import annotations

from typing import Any, Protocol


class ProviderError(RuntimeError):
    """A model request or response could not be completed."""


class ModelProvider(Protocol):
    def generate_json(self, *, system_prompt: str, payload: dict[str, Any], schema: dict[str, Any]) -> dict[str, Any]:
        """Perform one stateless request and return one JSON object."""


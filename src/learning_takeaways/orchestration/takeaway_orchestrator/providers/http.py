"""Minimal stateless HTTP adapters for Ollama, OpenAI-compatible, and Anthropic APIs."""
from __future__ import annotations

import json
import urllib.error
import urllib.request
from dataclasses import dataclass
from typing import Any

from ..config import ProviderConfig
from .base import ProviderError


def _decode_object(value: Any) -> dict[str, Any]:
    if isinstance(value, dict):
        return value
    if not isinstance(value, str):
        raise ProviderError("Model response did not contain JSON text.")
    text = value.strip()
    if text.startswith("```"):
        lines = text.splitlines()
        text = "\n".join(lines[1:-1] if lines and lines[-1].strip() == "```" else lines[1:])
    try:
        parsed = json.loads(text)
    except json.JSONDecodeError:
        start = text.find("{")
        if start < 0:
            raise ProviderError("Model response did not contain a JSON object.")
        try:
            parsed, _ = json.JSONDecoder().raw_decode(text[start:])
        except json.JSONDecodeError as exc:
            raise ProviderError(f"Model returned invalid JSON: {exc}") from exc
    if not isinstance(parsed, dict):
        raise ProviderError("Model response JSON must be an object.")
    return parsed


@dataclass
class _HttpProvider:
    config: ProviderConfig

    def _post(self, path: str, body: dict[str, Any], headers: dict[str, str] | None = None) -> dict[str, Any]:
        url = self.config.base_url.rstrip("/") + path
        request_headers = {"Content-Type": "application/json", **(headers or {})}
        request = urllib.request.Request(
            url, data=json.dumps(body).encode("utf-8"), headers=request_headers, method="POST"
        )
        try:
            with urllib.request.urlopen(request, timeout=self.config.timeout_seconds) as response:
                parsed = json.loads(response.read().decode("utf-8"))
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
            raise ProviderError(f"Request to {url} failed: {exc}") from exc
        if not isinstance(parsed, dict):
            raise ProviderError(f"Provider at {url} returned a non-object response.")
        return parsed


class OllamaProvider(_HttpProvider):
    def generate_json(self, *, system_prompt: str, payload: dict[str, Any], schema: dict[str, Any]) -> dict[str, Any]:
        response = self._post("/api/chat", {
            "model": self.config.model,
            "stream": False,
            "think": self.config.ollama_think,
            "format": schema,
            "options": {"temperature": self.config.temperature, "num_predict": self.config.max_output_tokens},
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": json.dumps(payload, ensure_ascii=False)},
            ],
        })
        return _decode_object(response.get("message", {}).get("content"))


class OpenAICompatibleProvider(_HttpProvider):
    def generate_json(self, *, system_prompt: str, payload: dict[str, Any], schema: dict[str, Any]) -> dict[str, Any]:
        headers = {"Authorization": f"Bearer {self.config.api_key}"} if self.config.api_key else {}
        response = self._post("/chat/completions", {
            "model": self.config.model,
            "temperature": self.config.temperature,
            "max_tokens": self.config.max_output_tokens,
            "response_format": {"type": "json_object"},
            "messages": [
                {"role": "system", "content": system_prompt + "\nReturn JSON matching this schema: " + json.dumps(schema)},
                {"role": "user", "content": json.dumps(payload, ensure_ascii=False)},
            ],
        }, headers)
        choices = response.get("choices")
        if not isinstance(choices, list) or not choices:
            raise ProviderError("OpenAI-compatible response has no choices.")
        return _decode_object(choices[0].get("message", {}).get("content"))


class AnthropicProvider(_HttpProvider):
    def generate_json(self, *, system_prompt: str, payload: dict[str, Any], schema: dict[str, Any]) -> dict[str, Any]:
        headers = {"anthropic-version": "2023-06-01"}
        if self.config.api_key:
            headers["x-api-key"] = self.config.api_key
        response = self._post("/v1/messages", {
            "model": self.config.model,
            "max_tokens": self.config.max_output_tokens,
            "temperature": self.config.temperature,
            "system": system_prompt + "\nReturn JSON matching this schema: " + json.dumps(schema),
            "messages": [{"role": "user", "content": json.dumps(payload, ensure_ascii=False)}],
        }, headers)
        content = response.get("content")
        if not isinstance(content, list):
            raise ProviderError("Anthropic response has no content array.")
        text = "".join(x.get("text", "") for x in content if isinstance(x, dict) and x.get("type") == "text")
        return _decode_object(text)


def provider_from_config(config: ProviderConfig):
    if config.kind == "ollama":
        return OllamaProvider(config)
    if config.kind in {"openai-compatible", "openai"}:
        return OpenAICompatibleProvider(config)
    if config.kind == "anthropic":
        return AnthropicProvider(config)
    raise ValueError(f"Unsupported provider kind: {config.kind}")


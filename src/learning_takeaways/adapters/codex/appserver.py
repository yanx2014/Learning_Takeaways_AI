from __future__ import annotations

import json
import queue
import subprocess
import threading
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any


class CodexRuntimeError(RuntimeError):
    def __init__(self, message, *, provider_error=None):
        super().__init__(message)
        self.provider_error = provider_error


@dataclass(frozen=True)
class TurnResult:
    thread_id: str
    turn_id: str
    notifications: list[dict[str, Any]]
    token_usage: dict[str, Any] | None
    final_message: str


class CodexAppServer:
    """Minimal JSONL client for the Codex app-server v2 protocol."""

    def __init__(
        self,
        *,
        cwd: Path,
        model: str,
        effort: str,
        sandbox: str = "workspace-write",
    ) -> None:
        self.cwd = cwd.resolve()
        self.model = model
        self.effort = effort
        self.sandbox = sandbox
        self._next_id = 1
        self._messages: queue.Queue[dict[str, Any]] = queue.Queue()
        self._stderr_lines: list[str] = []
        command = [
            "codex",
            "app-server",
            "--stdio",
            "--strict-config",
            "-c",
            f'model="{model}"',
            "-c",
            f'model_reasoning_effort="{effort}"',
        ]
        self.process = subprocess.Popen(
            command,
            cwd=self.cwd,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            encoding="utf-8",
            errors="replace",
            bufsize=1,
        )
        assert self.process.stdout is not None
        assert self.process.stderr is not None
        self._stdout_thread = threading.Thread(target=self._read_stdout, daemon=True)
        self._stderr_thread = threading.Thread(target=self._read_stderr, daemon=True)
        self._stdout_thread.start()
        self._stderr_thread.start()
        self._initialize()

    def _read_stdout(self) -> None:
        assert self.process.stdout is not None
        for line in self.process.stdout:
            stripped = line.strip()
            if not stripped:
                continue
            try:
                self._messages.put(json.loads(stripped))
            except json.JSONDecodeError:
                self._messages.put({"_invalid_jsonl": stripped})

    def _read_stderr(self) -> None:
        assert self.process.stderr is not None
        for line in self.process.stderr:
            self._stderr_lines.append(line.rstrip())

    def _send(self, payload: dict[str, Any]) -> None:
        if self.process.poll() is not None:
            raise CodexRuntimeError(self._process_failure("app-server exited"))
        assert self.process.stdin is not None
        self.process.stdin.write(json.dumps(payload, ensure_ascii=False) + "\n")
        self.process.stdin.flush()

    def _process_failure(self, prefix: str) -> str:
        detail = "\n".join(self._stderr_lines[-30:])
        return f"{prefix} (exit={self.process.poll()}): {detail}".strip()

    def _next_message(self, timeout: float) -> dict[str, Any]:
        try:
            message = self._messages.get(timeout=timeout)
        except queue.Empty as exc:
            if self.process.poll() is not None:
                raise CodexRuntimeError(self._process_failure("app-server exited")) from exc
            raise CodexRuntimeError(f"Timed out after {timeout:.0f}s waiting for app-server") from exc
        if "_invalid_jsonl" in message:
            raise CodexRuntimeError(f"Non-JSON app-server stdout: {message['_invalid_jsonl']}")
        return message

    def request(
        self,
        method: str,
        params: dict[str, Any],
        *,
        timeout: float = 120.0,
        captured: list[dict[str, Any]] | None = None,
    ) -> dict[str, Any]:
        request_id = self._next_id
        self._next_id += 1
        self._send({"jsonrpc": "2.0", "id": request_id, "method": method, "params": params})
        deadline = time.monotonic() + timeout
        while True:
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                raise CodexRuntimeError(f"Timed out waiting for response to {method}")
            message = self._next_message(remaining)
            if message.get("id") == request_id:
                if "error" in message:
                    raise CodexRuntimeError(f"{method} failed: {json.dumps(message['error'], ensure_ascii=False)}", provider_error=message['error'])
                return message.get("result", {})
            if captured is not None:
                captured.append(message)
            if "id" in message and "method" in message:
                self._send(
                    {
                        "jsonrpc": "2.0",
                        "id": message["id"],
                        "error": {"code": -32601, "message": "Client does not support server requests"},
                    }
                )

    def notify(self, method: str, params: dict[str, Any] | None = None) -> None:
        payload: dict[str, Any] = {"jsonrpc": "2.0", "method": method}
        if params is not None:
            payload["params"] = params
        self._send(payload)

    def _initialize(self) -> None:
        self.request(
            "initialize",
            {
                "clientInfo": {
                    "name": "learning-takeaways-orchestrator",
                    "title": "Learning Takeaways Orchestrator",
                    "version": "1.0.0",
                },
                "capabilities": {"experimentalApi": True},
            },
        )
        self.notify("initialized")

    def start_thread(self, *, read_only: bool = False, ephemeral: bool = True) -> str:
        sandbox = "read-only" if read_only else self.sandbox
        result = self.request(
            "thread/start",
            {
                "model": self.model,
                "cwd": str(self.cwd),
                "sandbox": sandbox,
                "approvalPolicy": "never",
                "approvalsReviewer": "auto_review",
                "allowProviderModelFallback": False,
                "ephemeral": ephemeral,
                "serviceTier": "default",
                "config": {
                    "model_reasoning_effort": self.effort,
                    "service_tier": "default",
                },
            },
        )
        thread = result.get("thread", result)
        thread_id = thread.get("id") if isinstance(thread, dict) else None
        if not thread_id:
            raise CodexRuntimeError(f"thread/start returned no thread id: {result}")
        return str(thread_id)

    def delete_thread(self, thread_id: str) -> None:
        self.request("thread/delete", {"threadId": thread_id}, timeout=120.0)

    def archive_thread(self, thread_id: str) -> None:
        self.request("thread/archive", {"threadId": thread_id}, timeout=120.0)

    def run_turn(
        self,
        thread_id: str,
        prompt: str,
        *,
        output_schema: dict[str, Any] | None = None,
        timeout: float = 3600.0,
    ) -> TurnResult:
        captured: list[dict[str, Any]] = []
        params: dict[str, Any] = {
            "threadId": thread_id,
            "input": [{"type": "text", "text": prompt}],
            "model": self.model,
            "effort": self.effort,
            "serviceTierForTurn": "default",
            "approvalPolicy": "never",
            "approvalsReviewer": "auto_review",
        }
        if output_schema is not None:
            params["outputSchema"] = output_schema
        result = self.request(
            "turn/start",
            params,
            timeout=120.0,
            captured=captured,
        )
        turn = result.get("turn", result)
        turn_id = str(turn.get("id", "")) if isinstance(turn, dict) else ""
        deadline = time.monotonic() + timeout
        token_usage: dict[str, Any] | None = None
        final_message = ""
        while True:
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                raise CodexRuntimeError(f"Timed out waiting for turn {turn_id or '<unknown>'}")
            message = self._next_message(remaining)
            captured.append(message)
            method = message.get("method")
            params = message.get("params", {})
            if method == "thread/tokenUsage/updated" and params.get("threadId") == thread_id:
                token_usage = params.get("tokenUsage")
            if method == "item/completed" and params.get("threadId") == thread_id:
                item = params.get("item", {})
                if item.get("type") == "agentMessage" and item.get("phase") == "final_answer":
                    final_message = str(item.get("text", ""))
            if method == "turn/completed" and params.get("threadId") == thread_id:
                completed = params.get("turn", {})
                if not turn_id or completed.get("id") == turn_id:
                    status = completed.get("status")
                    if status != "completed":
                        raise CodexRuntimeError(f"Turn {turn_id} ended with status {status}: {completed.get('error')}", provider_error=completed.get('error'))
                    return TurnResult(
                        thread_id,
                        turn_id or str(completed.get("id", "")),
                        captured,
                        token_usage,
                        final_message,
                    )
            if "id" in message and "method" in message:
                self._send(
                    {
                        "jsonrpc": "2.0",
                        "id": message["id"],
                        "error": {"code": -32601, "message": "Client does not support server requests"},
                    }
                )

    def compact(self, thread_id: str, *, timeout: float = 600.0) -> list[dict[str, Any]]:
        captured: list[dict[str, Any]] = []
        self.request("thread/compact/start", {"threadId": thread_id}, timeout=120.0, captured=captured)
        deadline = time.monotonic() + timeout
        saw_compaction_item = any(self._is_compaction_event(item) for item in captured)
        saw_completed = False
        while not (saw_compaction_item and saw_completed):
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                raise CodexRuntimeError(
                    "Compaction did not produce both a contextCompaction item and a completed turn"
                )
            message = self._next_message(remaining)
            captured.append(message)
            saw_compaction_item = saw_compaction_item or self._is_compaction_event(message)
            params = message.get("params", {})
            if message.get("method") == "turn/completed" and params.get("threadId") == thread_id:
                saw_completed = params.get("turn", {}).get("status") == "completed"
        return captured

    @staticmethod
    def _is_compaction_event(message: dict[str, Any]) -> bool:
        if message.get("method") not in {"item/started", "item/completed"}:
            return False
        return message.get("params", {}).get("item", {}).get("type") == "contextCompaction"

    def close(self) -> None:
        if self.process.poll() is None:
            self.process.terminate()
            try:
                self.process.wait(timeout=10)
            except subprocess.TimeoutExpired:
                self.process.kill()
                self.process.wait(timeout=5)

    def __enter__(self) -> "CodexAppServer":
        return self

    def __exit__(self, exc_type: object, exc: object, traceback: object) -> None:
        self.close()

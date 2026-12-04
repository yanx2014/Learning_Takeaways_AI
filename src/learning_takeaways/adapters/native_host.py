"""Require observed host capabilities rather than inferring them from a brand."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Awaitable, Callable, TYPE_CHECKING

if TYPE_CHECKING:
    from learning_takeaways.orchestration.native_jobs import JobAssignment, JobResult


class UnsupportedCapability(RuntimeError):
    """The selected host cannot satisfy the production execution contract."""


@dataclass(frozen=True)
class HostCapabilities:
    native_subagents: bool = False
    structured_results: bool = False
    read_only_workers: bool = False
    cancellation: bool = False
    execution_status: bool = False
    max_active_jobs: int = 0
    observation: str = "unverified"

    def require_production(self) -> None:
        required = ("native_subagents", "structured_results", "read_only_workers",
                    "cancellation", "execution_status")
        missing = [name for name in required if getattr(self, name) is not True]
        if type(self.max_active_jobs) is not int or self.max_active_jobs < 1:
            missing.append("positive concurrency limit")
        if not self.observation.strip() or self.observation == "unverified":
            missing.append("observed capability evidence")
        if missing:
            raise UnsupportedCapability("Missing host capabilities: " + ", ".join(missing))


class NativeHostAdapter:
    """An injected native-tool bridge; this class does not start provider chats.

    A concrete integration must provide dispatch, cancel and status using actual
    native host operations. It must not pass a persistent-chat CLI as dispatch.
    Capability reporting is supplied by the integration, not discovered here.
    """

    def __init__(self, runtime: str, capabilities: HostCapabilities,
                 dispatch: Callable[["JobAssignment"], Awaitable["JobResult"]] | None = None,
                 cancel: Callable[[str], Awaitable[None]] | None = None,
                 status: Callable[[str], Awaitable[str]] | None = None):
        if runtime not in {"codex", "claude_code", "chatgpt"}:
            raise ValueError("Unknown runtime")
        self.runtime = runtime
        self.capabilities = capabilities
        self._dispatch, self._cancel, self._status = dispatch, cancel, status

    def require_production(self) -> None:
        self.capabilities.require_production()
        if not all(callable(value) for value in (self._dispatch, self._cancel, self._status)):
            raise UnsupportedCapability("Native dispatch, cancel and status bridges are required")

    async def dispatch(self, assignment: "JobAssignment") -> "JobResult":
        self.require_production()
        return await self._dispatch(assignment)

    async def cancel(self, assignment_id: str) -> None:
        self.require_production()
        await self._cancel(assignment_id)

    async def status(self, assignment_id: str) -> str:
        self.require_production()
        return await self._status(assignment_id)

"""Fail-closed eligibility decisions for legacy worker-chat cleanup.

This module does not access or delete conversations. A host must independently
obtain reliable status, project ownership and child-chat metadata, and the
supported deletion tool must enforce its own approval requirements.
"""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ChatCandidate:
    chat_id: str
    title: str
    project_id: str | None
    status: str | None
    # All chats that deletion would also remove, including attached side chats.
    # None means that the host could not establish the deletion scope.
    children: tuple[str, ...] | None
    match_in_accessible_messages: bool = False


@dataclass(frozen=True)
class Eligibility:
    allowed: bool
    reason: str
    match_location: str | None = None


def assess(candidate: ChatCandidate, *, project_id: str, main_chat_id: str) -> Eligibility:
    """Evaluate exact, independently observed facts; unknown metadata blocks."""
    if not project_id or not main_chat_id or not candidate.chat_id:
        return Eligibility(False, 'Missing trusted project or chat identity')
    if candidate.chat_id == main_chat_id:
        return Eligibility(False, 'Main chat is protected')
    if candidate.project_id != project_id:
        return Eligibility(False, 'Project ownership not confirmed')
    if candidate.status != 'idle':
        return Eligibility(False, 'Inactivity not confirmed')
    if candidate.children is None:
        return Eligibility(False, 'Child-chat scope not confirmed')
    if candidate.children:
        return Eligibility(False, 'Deletion would affect child chats')
    if 'Asynchronous job ' in candidate.title:
        return Eligibility(True, 'Eligible for host approval', 'title')
    if candidate.match_in_accessible_messages is True:
        return Eligibility(True, 'Eligible for host approval', 'message')
    return Eligibility(False, 'Literal worker marker not found')

# Question 34

## Situation

A support-desk app using the Claude Agent SDK needs screenshots, follow-up details during a run, and interruption within the same continuing session.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Switch to streaming input mode, passing an async generator of messages to query, to support images, queued messages, and interrupts in a persistent session.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- async generator

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- streaming input mode
- persistent, interactive session
- conversation context across turns

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use streaming input mode. | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Streaming Input – Streaming Input Mode (Recommended)](https://code.claude.com/docs/en/agent-sdk/streaming-vs-single-mode#streaming-input-mode-recommended) (source: references)
- [Claude Code documentation: Streaming Input – Limitations](<https://code.claude.com/docs/en/agent-sdk/streaming-vs-single-mode#limitations>) (source: references)
- [Claude Code documentation: Streaming Input – When to Use Single Message Input](<https://code.claude.com/docs/en/agent-sdk/streaming-vs-single-mode#when-to-use-single-message-input>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

# Question 44

## Situation

A team needs a long-running research agent whose users can disconnect and return later, with reviewer preferences carrying over between sessions.

Verification: **SUPPORTED** (100/100)

## Solution

Anthropic runs the agent loop and keeps each session's event history server-side, while the team chooses a cloud or self-hosted sandbox and attaches the memory store.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- event history
- memory store
- cloud sandbox
- self-hosted sandbox
- storage layer

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- agent loop
- agent harness
- file tools

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| No recommendations identified. | N/A |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Claude Managed Agents overview – How it works](https://platform.claude.com/docs/en/managed-agents/overview#how-it-works) (source: references)
- [Claude Platform documentation: Claude Managed Agents overview – When to use Claude Managed Agents](https://platform.claude.com/docs/en/managed-agents/overview#when-to-use-claude-managed-agents) (source: references)
- [Claude Platform documentation: Using agent memory – Overview](https://platform.claude.com/docs/en/managed-agents/memory#overview) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (100/100): Fields: 6 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

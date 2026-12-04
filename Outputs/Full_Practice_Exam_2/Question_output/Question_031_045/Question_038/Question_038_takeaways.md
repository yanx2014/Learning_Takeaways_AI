# Question 38

## Situation

A product team without platform engineers needs agents that run for up to an hour per task in isolated sandboxes and let users check back later, without the team running container scheduling, session storage, or an agent loop.

Verification: **SUPPORTED** (100/100)

## Solution

Use Claude Managed Agents, defining the agent and its environment once and starting a session per task, then fetch results from the persisted event history later.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- container scheduling
- session storage
- API

Verification: **SUPPORTED** (90/100)

## Agentic Engineering Concepts

- Claude Managed Agents
- agent harness
- agent loop
- tool execution
- isolated sandboxes
- session per task
- persisted event history
- asynchronous work

Verification: **SUPPORTED** (95/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use Claude Managed Agents, defining the agent and its environment once and starting a session per task, then fetch results from the persisted event history later | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Claude Managed Agents overview – When to use Claude Managed Agents](https://platform.claude.com/docs/en/managed-agents/overview#when-to-use-claude-managed-agents) (source: references)
- [Claude Platform documentation: Claude Managed Agents overview – How it works](https://platform.claude.com/docs/en/managed-agents/overview#how-it-works) (source: references)
- [Claude Code documentation: Agent SDK overview – Compare the Agent SDK to other Claude tools](https://code.claude.com/docs/en/agent-sdk/overview#compare-the-agent-sdk-to-other-claude-tools) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (90/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

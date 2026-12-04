# Question 15

## Situation

A team is building a scheduled Python repository maintenance service that needs file and command tools, permission controls, an existing agent loop, and a session that can resume the next day.

Verification: **SUPPORTED** (100/100)

## Solution

Use the Claude Agent SDK's query function with an explicit allowed-tools list and a permission mode so its built-in loop runs the file and command tools, and resume the stored session ID on the next run.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- scheduling
- tests

Verification: **SUPPORTED** (90/100)

## Agentic Engineering Concepts

- agent loop
- built-in tools
- allowed-tools list
- permission mode
- tool execution
- sessions

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use the Claude Agent SDK's query function with an explicit allowed-tools list and a permission mode, so its built-in loop runs the file and command tools, and resume the stored session ID on the next run. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: How the agent loop works – The loop at a glance](https://code.claude.com/docs/en/agent-sdk/agent-loop#the-loop-at-a-glance) (source: explanation)
- [Claude Code documentation: How the agent loop works – Tool execution](https://code.claude.com/docs/en/agent-sdk/agent-loop#tool-execution) (source: explanation)
- [Claude Code documentation: Agent SDK overview – Capabilities](https://code.claude.com/docs/en/agent-sdk/overview#capabilities) (source: references)
- [Claude Code documentation: Agent SDK overview – Compare the Agent SDK to other Claude tools](https://code.claude.com/docs/en/agent-sdk/overview#compare-the-agent-sdk-to-other-claude-tools) (source: references)
- [Claude Code documentation: How the agent loop works – Sessions and continuity](https://code.claude.com/docs/en/agent-sdk/agent-loop#sessions-and-continuity) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

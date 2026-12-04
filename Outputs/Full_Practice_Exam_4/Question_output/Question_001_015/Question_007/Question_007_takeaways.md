# Question 7

## Situation

Multi-step inventory tasks stop halfway when a subsequent lookup never runs.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Keep looping while stop_reason is tool_use, appending Claude's assistant turn and a user message with the tool results each time, and stop on end_turn or another stop reason.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- while loop
- maximum-iteration guard

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- Messages API
- client tools
- stop_reason
- tool_use
- tool_result
- end_turn
- SDK tool runner
- running message list

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Keep looping while stop_reason is tool_use, appending Claude's assistant turn and a user message with the tool results each time, and stop on end_turn or another stop reason. | `DOCUMENTATION_GUIDANCE` |
| Keep a running message list so each turn sees the full history. | `DOCUMENTATION_BASED_PRACTICE` |
| Use a maximum-iteration guard to prevent runaway loops. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: How tool use works – The agentic loop (client tools)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works#the-agentic-loop-client-tools) (source: references)
- [Claude Platform documentation: Build a tool-using agent – Ring 2: The agentic loop](https://platform.claude.com/docs/en/agents-and-tools/tool-use/build-a-tool-using-agent#ring-2-the-agentic-loop) (source: references)
- [Claude Platform documentation: Handling stop reasons – tool_use](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons#tool-use) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

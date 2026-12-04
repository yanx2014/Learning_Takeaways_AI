# Question 18

## Situation

The API rejects a tool result because the stored history omits the assistant turn containing its tool call.

Verification: **SUPPORTED** (100/100)

## Solution

Store Claude's assistant turn exactly as returned, including its tool_use block, and send it between the user request and the user message carrying the tool_result, with tool_use_id copied from that block's id.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- tool_use block
- tool result
- assistant turn
- stored history

Verification: **SUPPORTED** (95/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Store the assistant message exactly as returned, including its tool_use block, and send it before the user message that carries the tool_result. | `PRACTICAL_GUIDANCE` |
| Copy tool_use_id from the tool_use block's id in the response rather than inventing it. | `PRACTICAL_GUIDANCE` |
| Keep the full assistant turn in stored history to prevent the same error on later tool calls. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Handle tool calls – Handling results from client tools](https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls#handling-results-from-client-tools) (source: references)
- [Claude Platform documentation: How tool use works – The agentic loop (client tools)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works#the-agentic-loop-client-tools) (source: references)
- [Claude Platform documentation: Using the Messages API – Multiple conversational turns](https://platform.claude.com/docs/en/build-with-claude/working-with-messages#multiple-conversational-turns) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (95/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

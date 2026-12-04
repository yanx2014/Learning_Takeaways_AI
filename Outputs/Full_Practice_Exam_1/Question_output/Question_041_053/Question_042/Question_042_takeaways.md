# Question 42

## Situation

Claude's response has stop_reason tool_use and contains one tool_use block for a client-side inventory lookup, preceded by a short text block, while the application defines the tool and runs it in its own code.

Verification: **SUPPORTED** (100/100)

## Solution

Run the lookup with the block's input, then send a new user message containing a tool_result block whose tool_use_id matches the block's id, and call the API again.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- client-side inventory lookup
- API

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Agentic Engineering Concepts

- tool_use block
- tool_result block
- tool_use_id
- client-tool pattern

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Run the lookup with the block's input. | `PRACTICAL_GUIDANCE` |
| Send a new user message containing a tool_result block whose tool_use_id matches the block's id. | `PRACTICAL_GUIDANCE` |
| Call the API again. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: How tool use works – The agentic loop (client tools)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works#the-agentic-loop-client-tools) (source: references)
- [Claude Platform documentation: Handle tool calls – Handling results from client tools](https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls#handling-results-from-client-tools) (source: references)
- [Claude Platform documentation: How tool use works – Where tools run](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works#where-tools-run) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

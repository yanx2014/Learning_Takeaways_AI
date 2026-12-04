# Question 2

## Situation

A courier availability service times out several times a day, causing the scheduling assistant to sometimes incorrectly say no delivery is possible.

Verification: **SUPPORTED** (100/100)

## Solution

Define an explicit input schema, describe when Claude should call the tool, and return meaningful error results when the availability service fails.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- input schema
- timeout

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- custom tool
- tool descriptions
- tool_result
- is_error

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Define an explicit input schema, describe when Claude should call the tool, and return meaningful error results when the availability service fails. | `PRACTICAL_GUIDANCE` |
| Return a tool_result with is_error set to true and a clear message when the lookup fails. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Handle tool calls – Handling errors with is_error](https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls#handling-errors-with-is-error) (source: references)
- [Claude Platform documentation: Define tools – Best practices for tool definitions](https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools#best-practices-for-tool-definitions) (source: references)
- [Anthropic Engineering: Writing effective tools for AI agents—using AI agents – Returning meaningful context from your tools](https://www.anthropic.com/engineering/writing-tools-for-agents#returning-meaningful-context-from-your-tools) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

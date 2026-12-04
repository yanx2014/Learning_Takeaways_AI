# Question 1

## Situation

An address-update tool returns a success-shaped string when a locked customer record or validation failure prevents saving, causing Claude to falsely confirm the update.

Verification: **SUPPORTED** (100/100)

## Solution

Return a tool_result with is_error set to true and a message naming the failure category, so Claude can retry, ask for a fix, or explain it.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- validation

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Agentic Engineering Concepts

- tool_result
- is_error

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| When a tool fails, its result should say so. | `DOCUMENTATION_BASED_PRACTICE` |
| Return a tool_result with is_error set to true and a message naming the failure category. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Handle tool calls – Handling errors with is_error](https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls#handling-errors-with-is-error) (source: references)
- [Claude Platform documentation: Build a tool-using agent – Ring 4: Error handling](https://platform.claude.com/docs/en/agents-and-tools/tool-use/build-a-tool-using-agent#ring-4-error-handling) (source: references)
- [Anthropic Engineering: Writing effective tools for AI agents—using AI agents](https://www.anthropic.com/engineering/writing-tools-for-agents) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 3 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

# Question 49

## Situation

A recurring recoverable tool error can keep the agent loop running for hours without a predictable cost bound or clear early-stop signal while recovery from occasional failures must remain possible.

Verification: **SUPPORTED** (92/100)

## Solution

Count iterations and stop with an explicit max-turns error once a set limit is reached, while still returning tool failures to Claude as is_error results so that it can retry or adapt its approach.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- agent loop
- max_turns
- error_max_turns
- tool_result blocks
- is_error
- maximum number of iterations
- upper bound on calls and cost
- explicit max-turns error

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Count iterations and stop with an explicit max-turns error once a set limit is reached. | `PRACTICAL_GUIDANCE` |
| Return tool failures as tool_result blocks with is_error set to true to preserve recovery behavior. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: How the agent loop works – Turns and budget](https://code.claude.com/docs/en/agent-sdk/agent-loop#turns-and-budget) (source: references)
- [Claude Platform documentation: Build a tool-using agent – Ring 4: Error handling](https://platform.claude.com/docs/en/agents-and-tools/tool-use/build-a-tool-using-agent#ring-4-error-handling) (source: references)
- [Claude Platform documentation: Build a tool-using agent – Ring 2: The agentic loop](https://platform.claude.com/docs/en/agents-and-tools/tool-use/build-a-tool-using-agent#ring-2-the-agentic-loop) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (90/100): Fields: 6 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

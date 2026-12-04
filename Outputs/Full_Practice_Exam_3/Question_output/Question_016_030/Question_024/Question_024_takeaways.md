# Question 24

## Situation

An Agent SDK supplier research service returns free-form reports that break database parsing when wording changes, and some runs produce no usable data.

Verification: **SUPPORTED** (100/100)

## Solution

Set outputFormat with a JSON schema, read structured_output from the result message, and treat error_max_structured_output_retries and a success result without structured_output as failures.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- JSON schema
- typed data
- parsing

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- structured outputs
- outputFormat
- structured_output
- error_max_structured_output_retries

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Set outputFormat with a JSON schema, read structured_output from the result message, and treat error_max_structured_output_retries as a failure. | `PRACTICAL_GUIDANCE` |
| Treat a success result with no structured_output value as a failure. | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Structured outputs in the SDK – Output format configuration](https://code.claude.com/docs/en/agent-sdk/structured-outputs#output-format-configuration) (source: references)
- [Claude Code documentation: Structured outputs in the SDK – Error handling](https://code.claude.com/docs/en/agent-sdk/structured-outputs#error-handling) (source: references)
- [Claude Code documentation: Structured outputs in the SDK – Why structured outputs?](https://code.claude.com/docs/en/agent-sdk/structured-outputs#why-structured-outputs) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

# Question 6

## Situation

TypeScript code reads stop_reason as null and output_tokens near zero from message_start, although the billing dashboard and truncation alert depend on correct values.

Verification: **SUPPORTED** (100/100)

## Solution

Read stop_reason and cumulative usage from the last message_delta event near the end of the stream, or read both values from the final Message accumulated by the SDK helper.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- streamed response
- message_start
- message_delta
- cumulative usage
- incremental counts
- Message object

Verification: **UNSUPPORTED** (65/100)

## Agentic Engineering Concepts

- None

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Read stop_reason and cumulative usage from the last message_delta event near the end of the stream, or read both values from the final Message accumulated by the SDK helper. | `PRACTICAL_GUIDANCE` |
| Use the SDK's final-message helper to read both values and avoid errors from summing incremental counts by hand. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Streaming messages – Event types](https://platform.claude.com/docs/en/build-with-claude/streaming#event-types) (source: references)
- [Claude Platform documentation: Streaming messages – Get the final message without handling events](https://platform.claude.com/docs/en/build-with-claude/streaming#get-the-final-message-without-handling-events) (source: references)
- [Claude Platform documentation: TypeScript SDK – Streaming helpers](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/typescript#streaming-helpers) (source: references)

## Overall Verification

**FAIL** (65/100): Fields: 4 supported, 0 needing review, 1 unsupported/quotation-not-found; verification status: FAIL; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

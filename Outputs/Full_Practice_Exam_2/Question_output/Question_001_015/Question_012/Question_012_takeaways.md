# Question 12

## Situation

A Claude writing assistant takes up to forty seconds to generate drafts, leaving users staring at a spinner and assuming it has frozen.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Use response streaming to send output increments to users as Claude generates the response content, appending content_block_delta events to the visible draft and handling completion and errors, including an error event after an initial success.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- server-sent events
- content_block_delta events
- error event

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- None

Verification: **NEEDS_HUMAN_REVIEW** (0/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use response streaming to send output increments to users as Claude generates the response content. | `PRACTICAL_GUIDANCE` |
| Handle completion and errors that can occur after the stream has started, because an error event can follow an initial success. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Streaming messages – Streaming with SDKs](https://platform.claude.com/docs/en/build-with-claude/streaming#streaming-with-sdks) (source: references)
- [Claude Platform documentation: Streaming messages – Event types](https://platform.claude.com/docs/en/build-with-claude/streaming#event-types) (source: references)
- [Claude Platform documentation: Streaming messages – Error events](https://platform.claude.com/docs/en/build-with-claude/streaming#error-events) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (0/100): Fields: 3 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

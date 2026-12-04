# Question 48

## Situation

A producer fills an unbounded asyncio queue faster than a slow browser connection drains it, causing memory growth and streams to continue after users close the page.

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Solution

Use a bounded asyncio.Queue so the producer waits when it is full, and close the Claude stream when the browser disconnects.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- backpressure
- asyncio.Queue
- unbounded queue

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- stream

Verification: **UNSUPPORTED** (65/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use a bounded asyncio.Queue so the producer waits when it is full. | `DOCUMENTATION_BASED_PRACTICE` |
| Close the Claude stream when the browser disconnects. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Python documentation: asyncio Queues](https://docs.python.org/3/library/asyncio-queue.html) (source: references)
- [Claude Platform documentation: Python SDK – Streaming helpers](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/python#streaming-helpers) (source: references)
- [Claude Platform documentation: Streaming messages – Streaming with SDKs](https://platform.claude.com/docs/en/build-with-claude/streaming#streaming-with-sdks) (source: references)


## Overall Verification

**FAIL** (65/100): Fields: 3 supported, 2 needing review, 1 unsupported/quotation-not-found; verification status: FAIL; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

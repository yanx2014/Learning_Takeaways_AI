# Question 51

## Situation

Synchronous Claude calls inside async request handlers block the event loop, causing unrelated requests to time out under load.

Verification: **SUPPORTED** (100/100)

## Solution

Use AsyncAnthropic in the async handlers and await each Messages call, so the event loop serves other requests while responses are pending.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- async framework
- async request handlers
- synchronous call
- event loop
- asynchronous code
- Awaiting
- concurrently

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- None

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use AsyncAnthropic in the async handlers and await each Messages call, so the event loop serves other requests while responses are pending | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Python SDK – Async usage](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/python#async-usage) (source: references)
- [Claude Platform documentation: Python SDK – Using aiohttp for better concurrency](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/python#using-aiohttp-for-better-concurrency) (source: references)
- [Claude Platform documentation: Python SDK – Usage](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/python#usage) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (95/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

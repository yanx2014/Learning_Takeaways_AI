# Question 28

## Situation

A lightweight Go service calls the Messages API over raw HTTP and frequently hits 429 errors during its hourly bulk run.

Verification: **SUPPORTED** (100/100)

## Solution

Read the anthropic-ratelimit remaining and reset response headers to pace each request, and honor the retry-after header whenever a 429 still occurs, without adding an SDK.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- raw HTTP
- 429 errors
- response headers
- anthropic-ratelimit remaining and reset response headers
- retry-after header
- proactive pacing

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- None

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Read the anthropic-ratelimit remaining and reset response headers to pace each request. | `PRACTICAL_GUIDANCE` |
| Honor the retry-after header whenever a 429 still occurs. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Rate limits – Response headers](https://platform.claude.com/docs/en/api/rate-limits#response-headers) (source: references)
- [Claude Platform documentation: Rate limits – About rate limits](https://platform.claude.com/docs/en/api/rate-limits#about-rate-limits) (source: references)
- [Claude Platform documentation: Claude API errors – HTTP errors](https://platform.claude.com/docs/en/api/errors#http-errors) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (100/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

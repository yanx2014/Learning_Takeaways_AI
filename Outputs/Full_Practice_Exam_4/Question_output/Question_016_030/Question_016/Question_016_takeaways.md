# Question 16

## Situation

A Claude route-planning service pages at the same severity for successfully retried API errors and outages that stop dispatchers working.

Verification: **SUPPORTED** (100/100)

## Solution

Classify failures by operational impact and recoverability, route urgent incidents to on-call paging, and retain lower-severity events in diagnostic logs for later investigation and trend review.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- API error
- 429
- 529
- rate limit
- backoff
- 400 invalid request

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- None

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Combine error type with retry outcome and dispatcher impact to determine each event's response. | `PRACTICAL_GUIDANCE` |
| Review escalation rules as the service changes. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Errors – HTTP errors](https://platform.claude.com/docs/en/api/errors#http-errors) (source: references)
- [Claude Platform documentation: Errors – SDK error types](https://platform.claude.com/docs/en/api/errors#sdk-error-types) (source: references)
- [Claude Platform documentation: Python SDK – Retries](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/python#retries) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

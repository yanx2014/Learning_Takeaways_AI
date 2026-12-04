# Question 43

## Situation

A service receives rate_limit_error responses after launch traffic jumps from about 50 to 2,000 requests per minute, although valid requests succeed when replayed later.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Use the official Python SDK's built-in retries with exponential backoff that honors the retry-after header when present for individual 429s, and ramp launch traffic up gradually to avoid acceleration limits.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- rate limits
- exponential backoff
- retry-after header
- acceleration limits

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- None

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Let the SDK's built-in retries handle individual 429s with exponential backoff that honors the retry-after header when present. | `PRACTICAL_GUIDANCE` |
| Ramp launch traffic up gradually to avoid acceleration limits, for example by releasing to customer groups over several hours. | `PRACTICAL_GUIDANCE` |
| Use the request_id for support if errors persist. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Claude API errors – HTTP errors](https://platform.claude.com/docs/en/api/errors#http-errors) (source: explanation, references)
- [Claude Platform documentation: Python SDK – Retries](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/python#retries) (source: references)
- [Claude Platform documentation: Rate limits – About rate limits](https://platform.claude.com/docs/en/api/rate-limits#about-rate-limits) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

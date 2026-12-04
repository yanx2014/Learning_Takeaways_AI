# Question 11

## Situation

A museum's cataloging service experiences 429 errors during weekend import bursts, and immediate retries also fail.

Verification: **SUPPORTED** (100/100)

## Solution

Identify the applicable request and token limits, regulate peak traffic within those limits, and apply exponential backoff that honors retry-after when throttling occurs.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## CS Concepts

- requests per minute
- input tokens per minute
- output tokens per minute
- concurrency
- acceleration limits
- exponential backoff
- retry-after

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- None

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Identify the request and token limits that apply. | `DOCUMENTATION_BASED_PRACTICE` |
| Regulate peak traffic within those limits. | `DOCUMENTATION_BASED_PRACTICE` |
| Apply exponential backoff that honors retry-after when throttling occurs. | `DOCUMENTATION_BASED_PRACTICE` |
| Check configured limits. | `PRACTICAL_GUIDANCE` |
| Control concurrency during imports. | `PRACTICAL_GUIDANCE` |
| Ramp traffic up gradually. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Rate limits – Rate limits](https://platform.claude.com/docs/en/api/rate-limits#rate-limits) (source: references)
- [Claude Platform documentation: Rate limits – About rate limits](https://platform.claude.com/docs/en/api/rate-limits#about-rate-limits) (source: references)
- [Claude Platform documentation: Rate limits – Response headers](https://platform.claude.com/docs/en/api/rate-limits#response-headers) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

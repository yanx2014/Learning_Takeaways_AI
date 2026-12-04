# Question 5

## Situation

A team launching a Claude support assistant needs its rate limits to absorb a forecast peak of 600 requests per minute.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Estimate peak requests, uncached input tokens, and output tokens per minute, compare each with its limit, and request higher limits before launch.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- rate limits
- requests per minute
- input tokens per minute
- output tokens per minute
- 429

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- cached system prompt

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Estimate peak requests, uncached input tokens, and output tokens per minute, compare each with its limit, and request higher limits before launch. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Rate limits – Rate limits](https://platform.claude.com/docs/en/api/rate-limits#rate-limits) (source: references)
- [Claude Platform documentation: Rate limits – Cache-aware ITPM](https://platform.claude.com/docs/en/api/rate-limits#cache-aware-itpm) (source: references)
- [Claude Platform documentation: Rate limits – Requesting higher limits](https://platform.claude.com/docs/en/api/rate-limits#requesting-higher-limits) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

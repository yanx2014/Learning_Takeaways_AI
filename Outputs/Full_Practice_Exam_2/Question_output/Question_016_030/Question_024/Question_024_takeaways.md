# Question 24

## Situation

A nightly Claude product-tagging job hardcodes its prompt and model ID, catches no SDK exceptions, and lacks integration checks.

Verification: **SUPPORTED** (100/100)

## Solution

Before approving the pull request, request configurable prompt and model settings, explicit handling for Claude API failures including catching typed exceptions most specific first, and integration checks.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- integration checks
- connection errors
- 429s
- server errors
- backoff
- typed exceptions
- contract
- regressions

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- configurable prompt and model settings

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Request configurable prompt and model settings, explicit handling for Claude API failures, and integration checks before merging the feature. | `PRACTICAL_GUIDANCE` |
| Review configuration ownership, API failure behavior, and evidence that the integration works beyond one successful request. | `PRACTICAL_GUIDANCE` |
| Catch typed exceptions, most specific first. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Errors – SDK error types](https://platform.claude.com/docs/en/api/errors#sdk-error-types) (source: references)
- [Claude Platform documentation: Python SDK – Retries](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/python#retries) (source: references)
- [Claude Platform documentation: Python SDK – Handling errors](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/python#handling-errors) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

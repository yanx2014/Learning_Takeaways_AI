# Question 1

## Situation

A Python service pinned to an older anthropic SDK cannot pass a new optional request parameter to its create method, and its scheduled SDK upgrade is three weeks away.

Verification: **SUPPORTED** (100/100)

## Solution

Pass the parameter through extra_body with trusted values in a test environment, and move it to the named argument after the upgrade.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- optional request parameter
- unexpected keyword argument
- typed responses
- retries
- timeouts

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- None

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Pass the parameter through extra_body with trusted values in a test environment, and move it to the named argument after the upgrade. | `PRACTICAL_GUIDANCE` |
| Use extra_ parameters only with trusted input data. | `DOCUMENTATION_GUIDANCE` |
| Keep the call inside the SDK to preserve its retries, timeouts, and typed responses. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Python SDK – Undocumented request params](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/python#undocumented-request-params) (source: references)
- [Claude Platform documentation: Python SDK – Making custom/undocumented requests](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/python#making-custom-undocumented-requests) (source: references)
- [Claude Platform documentation: Python SDK – Semantic versioning](<https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/python#semantic-versioning>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (80/100): Fields: 3 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

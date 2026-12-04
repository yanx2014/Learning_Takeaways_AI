# Question 19

## Situation

A lost payment-provider response caused a retried charge_card tool call to charge a customer twice, although charges must take effect at most once.

Verification: **SUPPORTED** (100/100)

## Solution

Generate an idempotency key for each intended charge, store its outcome durably, and have retries reuse the key so the stored result is returned.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- idempotency key
- idempotent operations
- unique client request identifier
- retries

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- charge_card tool

Verification: **UNSUPPORTED** (70/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Generate an idempotency key for each intended charge, store its outcome durably, and have retries reuse the key so the stored result is returned. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Amazon Builders' Library: Making retries safe with idempotent APIs](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/) (source: references)
- [Claude Code documentation: Give Claude custom tools – Add tool annotations](<https://code.claude.com/docs/en/agent-sdk/custom-tools#add-tool-annotations>) (source: references)
- [Claude Platform documentation: Python SDK – Retries](<https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/python#retries>) (source: references)

## Overall Verification

**FAIL** (70/100): Fields: 4 supported, 1 needing review, 1 unsupported/quotation-not-found; verification status: FAIL; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

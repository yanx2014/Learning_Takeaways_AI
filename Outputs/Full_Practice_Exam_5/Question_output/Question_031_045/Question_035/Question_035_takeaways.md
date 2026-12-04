# Question 35

## Situation

A research assistant's billing report reads only top-level usage and assumes the requested model produced each response, causing invoice discrepancies when server-side fallback handles refusals.

Verification: **SUPPORTED** (100/100)

## Solution

Record each entry in usage.iterations at its own model's rates because top-level usage covers only the returned attempt, and log the response's model field and each fallback content block.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- usage.iterations array
- top-level usage
- model field

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- server-side fallback
- fallback content block

Verification: **SUPPORTED** (95/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Record each entry in usage.iterations at its own model's rates. | `DOCUMENTATION_BASED_PRACTICE` |
| Log the response's model field and each fallback content block. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Refusals and fallback – What the response contains](https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback#what-the-response-contains) (source: references)
- [Claude Platform documentation: Refusals and fallback – Billing and rate limits](https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback#billing-and-rate-limits) (source: references)
- [Claude Platform documentation: Refusals and fallback – Server-side fallback](https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback#server-side-fallback) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (95/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

# Question 8

## Situation

The analyst's forecast applied the input rate to all tokens and understated the bill by about a third.

Verification: **SUPPORTED** (100/100)

## Solution

Model actual input and output usage separately using the selected model's documented rates and applicable discounts, accounting for output tokens' typically higher base price than ordinary uncached input tokens.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- input tokens
- output tokens

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- cache reads
- batch usage

Verification: **SUPPORTED** (95/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| The estimate should use actual input and output usage from each response and apply each documented rate, plus any discounts. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Prompt caching – Pricing](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#pricing) (source: references)
- [Claude Platform documentation: Batch processing – Pricing](https://platform.claude.com/docs/en/build-with-claude/batch-processing#pricing) (source: references)
- [Claude Platform documentation: Rate limits – Rate limits](<https://platform.claude.com/docs/en/api/rate-limits#rate-limits>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (95/100): Fields: 6 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

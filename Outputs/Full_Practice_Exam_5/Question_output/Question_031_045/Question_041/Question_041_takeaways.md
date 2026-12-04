# Question 41

## Situation

A Claude publishing application's token bill is growing faster than its traffic, but aggregate usage logging prevents engineers from identifying which feature is driving the increase.

Verification: **SUPPORTED** (100/100)

## Solution

Record token usage by feature so engineers can identify the main cost drivers and evaluate targeted changes using actual workload evidence.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- cache read and write tokens
- API key

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- None

Verification: **NEEDS_HUMAN_REVIEW** (0/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Record token usage by feature so engineers can identify the main cost drivers and evaluate targeted changes using actual workload evidence. | `PRACTICAL_GUIDANCE` |
| Give each feature its own API key to make attribution available at the organization level. | `PRACTICAL_GUIDANCE` |
| Test targeted changes for their effect on quality, latency, and cost. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Usage and Cost API – Filter usage by API keys and workspaces](https://platform.claude.com/docs/en/build-with-claude/usage-cost-api#filter-usage-by-api-keys-and-workspaces) (source: references)
- [Claude Platform documentation: Usage and Cost API – Usage API](https://platform.claude.com/docs/en/build-with-claude/usage-cost-api#usage-api) (source: references)
- [Claude Platform documentation: Prompt caching – Tracking cache performance](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#tracking-cache-performance) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (0/100): Fields: 3 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

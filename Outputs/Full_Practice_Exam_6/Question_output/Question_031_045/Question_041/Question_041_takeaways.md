# Question 41

## Situation

A team's monthly Claude bill was 40% above a forecast that ignored prompt caching, batch jobs, and server tool usage, leaving the cause of the gap unclear.

Verification: **SUPPORTED** (95/100)

## Solution

Pull usage from the Usage and Cost API grouped by workspace and model, split into uncached input, cache reads and writes, output, and server tools, and compare it with the forecast before changing settings.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- batch jobs

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- prompt caching
- server tool usage

Verification: **SUPPORTED** (95/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Pull usage from the Usage and Cost API grouped by workspace and model, split into uncached input, cache reads and writes, output, and server tools, and compare it with the forecast | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Usage and Cost API – Key concepts](https://platform.claude.com/docs/en/manage-claude/usage-cost-api#key-concepts) (source: references)
- [Claude Platform documentation: Usage and Cost API – Cost API](https://platform.claude.com/docs/en/manage-claude/usage-cost-api#cost-api) (source: references)
- [Claude Platform documentation: Pricing – Prompt caching](https://platform.claude.com/docs/en/about-claude/pricing#prompt-caching) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (95/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

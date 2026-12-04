# Question 20

## Situation

A support platform must reduce model spend across 400,000 daily routine ticket classifications while preserving careful multi-step reasoning for a few hundred policy appeals ahead of a new model generation next quarter.

Verification: **SUPPORTED** (96/100)

## Solution

Evaluate candidate tiers separately on representative ticket and appeal sets, route each family to the cheapest tier that meets its bar, and re-run both evaluations before a model change.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- ticket classifications

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- candidate tiers
- use-case-specific evaluation set
- model-selection guidance
- multi-step reasoning
- behavior changes

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Measure the two task families separately. | `PRACTICAL_GUIDANCE` |
| Center model selection and changes on a use-case-specific evaluation set. | `DOCUMENTATION_GUIDANCE_AND_ANTHROPIC_RECOMMENDATION` |
| Route each task family to the cheapest tier that meets its bar. | `PRACTICAL_GUIDANCE` |
| Re-run both evaluations before adopting the new model generation. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (96/100)

## Links

- [Claude Platform documentation: Choosing the right model – Decide whether to upgrade or change models](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model#decide-whether-to-upgrade-or-change-models) (source: references)
- [Claude Platform documentation: Choosing the right model – Combine models](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model#combine-models) (source: references)
- [Claude Platform documentation: Choosing the right model – Establish key criteria](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model#establish-key-criteria) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (96/100): Fields: 6 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

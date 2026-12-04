# Question 8

## Situation

A team is comparing Claude models for retail support ticket routing under competing quality, latency, and cost constraints that the product owner has not ranked.

Verification: **SUPPORTED** (100/100)

## Solution

Assess quality, latency, and cost together by evaluating candidate models on the actual routing workload, then select a model whose tradeoffs satisfy the feature's combined requirements.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Verification: **NEEDS_HUMAN_REVIEW** (0/100)

## Agentic Engineering Concepts

- model choice
- effort parameter
- evaluation set

Verification: **UNSUPPORTED** (45/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Assess quality, latency, and cost together and select a model whose tradeoffs satisfy the feature's combined requirements. | `PRACTICAL_GUIDANCE` |
| Evaluate candidate models on the actual routing workload. | `PRACTICAL_GUIDANCE` |
| Build a good evaluation set from real tickets to compare options. | `PRACTICAL_GUIDANCE` |
| Revisit the model choice if priorities change later. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Choosing the right model – Establish key criteria](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model#establish-key-criteria) (source: references)
- [Claude Platform documentation: Choosing the right model – Model selection matrix](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model#model-selection-matrix) (source: references)
- [Claude Platform documentation: Choosing the right model – Decide whether to upgrade or change models](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model#decide-whether-to-upgrade-or-change-models) (source: references)

## Overall Verification

**FAIL** (0/100): Fields: 3 supported, 1 needing review, 1 unsupported/quotation-not-found; verification status: FAIL; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

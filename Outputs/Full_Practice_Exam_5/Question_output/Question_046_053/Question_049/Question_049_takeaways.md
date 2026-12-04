# Question 49

## Situation

A logistics team needs to classify millions of short shipment-status messages daily under tight latency and budget constraints.

Verification: **SUPPORTED** (100/100)

## Solution

Start efficiency-first with a fast, low-cost model such as Haiku, test it against an evaluation set built from the use case, and upgrade only for a measured gap.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- classifier
- latency
- evaluation set

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- efficiency-first approach

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| For high-volume, straightforward tasks with tight latency requirements and cost sensitivity, begin with a fast, cost-effective model such as Claude Haiku 5.5, test the use case thoroughly, and upgrade only for specific capability gaps. | `ANTHROPIC_RECOMMENDATION` |
| Build a good evaluation set from actual prompts and data when deciding whether to change models. | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Choosing the right model – Option 1: Start efficiency-first](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model#option-1-start-efficiency-first) (source: references)
- [Claude Platform documentation: Choosing the right model – Decide whether to upgrade or change models](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model#decide-whether-to-upgrade-or-change-models) (source: references)
- [Claude Platform documentation: Choosing the right model – Establish key criteria](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model#establish-key-criteria) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (100/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

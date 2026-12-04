# Question 47

## Situation

A multilingual help desk handles about two million routine requests a day and a few thousand billing disputes requiring careful multi-step reasoning, while seeking to reduce model spend without lowering measured dispute quality.

Verification: **SUPPORTED** (100/100)

## Solution

Classify each request first, route routine requests to a fast, low-cost model and disputes to a more capable model, and confirm each route against its own evaluation set before release.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- classification
- evaluation set

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- Routing
- multi-step reasoning

Verification: **SUPPORTED** (95/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use routing when distinct categories are better handled separately. | `ANTHROPIC_RECOMMENDATION` |
| Classify each request and route routine ones to a fast, low-cost model and disputes to a more capable model. | `PRACTICAL_GUIDANCE` |
| Confirm each route against its own evaluation set before release. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Anthropic Engineering: Building Effective AI Agents – Workflow: Routing](https://www.anthropic.com/engineering/building-effective-agents#workflow-routing) (source: explanation, references)
- [Claude Platform documentation: Choosing the right model – Combine models](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model#combine-models) (source: references)
- [Claude Platform documentation: Choosing the right model – Decide whether to upgrade or change models](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model#decide-whether-to-upgrade-or-change-models) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (95/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

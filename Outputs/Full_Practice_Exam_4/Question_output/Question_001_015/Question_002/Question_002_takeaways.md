# Question 2

## Situation

A database migration assistant must resolve schema differences found when testing a generated script against a disposable copy.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Use an evaluator-optimizer loop to propose the migration script, evaluate the resulting schema against the target, and revise using specific differences until it passes or reaches a retry limit.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## CS Concepts

- database migration
- schema
- retry limit

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- evaluator-optimizer loop
- iterative refinement

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use an evaluator-optimizer workflow when evaluation criteria are clear and iterative refinement adds measurable value. | `ANTHROPIC_RECOMMENDATION` |
| Use a retry limit so a migration that cannot converge stops for human review. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Anthropic Engineering: Building effective agents – Workflow: Evaluator-optimizer](https://www.anthropic.com/engineering/building-effective-agents#workflow-evaluator-optimizer) (source: references)
- [Anthropic Engineering: Building effective agents – Agents](<https://www.anthropic.com/engineering/building-effective-agents#agents>) (source: references)
- [Anthropic Engineering: Building effective agents – Workflow: Prompt chaining](<https://www.anthropic.com/engineering/building-effective-agents#workflow-prompt-chaining>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

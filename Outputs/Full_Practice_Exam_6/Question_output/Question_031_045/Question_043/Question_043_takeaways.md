# Question 43

## Situation

A Claude shipping assistant needs reliable routine processing of export forms while handling unfamiliar layouts that require a choice of next step.

Verification: **SUPPORTED** (100/100)

## Solution

Use a workflow for routine checks and invoke an agent only when an unfamiliar layout requires a decision.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- parser
- predefined code paths

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Agentic Engineering Concepts

- workflow
- agent
- agentic decision-making
- escalate

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use a workflow for the routine checks and invoke an agent when an unfamiliar layout requires a decision. | `PRACTICAL_GUIDANCE` |
| Use the simplest solution that works, combining patterns where needed and adding agent flexibility only where it improves results. | `ANTHROPIC_RECOMMENDATION` |
| Define how the agent's decision returns to the workflow and when to escalate. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Anthropic Engineering: Building effective agents – What are agents?](https://www.anthropic.com/engineering/building-effective-agents#what-are-agents) (source: references)
- [Anthropic Engineering: Building effective agents – When (and when not) to use agents](https://www.anthropic.com/engineering/building-effective-agents#when-and-when-not-to-use-agents) (source: references)
- [Anthropic Engineering: Building effective agents – Combining and customizing these patterns](https://www.anthropic.com/engineering/building-effective-agents#combining-and-customizing-these-patterns) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 3 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

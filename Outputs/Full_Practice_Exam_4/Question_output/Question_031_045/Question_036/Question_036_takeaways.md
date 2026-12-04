# Question 36

## Situation

A security team's single Claude review pass sometimes misses vulnerabilities that a second reading catches.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Use parallelization by voting: run several independent reviews of the same change with different prompts, then flag the change based on how many reviews report a problem.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- Parallelization by voting

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Tune the vote threshold to balance missed issues against false positives. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Anthropic Engineering: Building effective agents – Workflow: Parallelization](https://www.anthropic.com/engineering/building-effective-agents#workflow-parallelization) (source: references)
- [Anthropic Engineering: Building effective agents – Workflow: Routing](<https://www.anthropic.com/engineering/building-effective-agents#workflow-routing>) (source: references)
- [Anthropic Engineering: Building effective agents – Combining and customizing these patterns](<https://www.anthropic.com/engineering/building-effective-agents#combining-and-customizing-these-patterns>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

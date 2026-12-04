# Question 47

## Situation

A streaming-media service needs twelve topic labels for about two million short programme descriptions weekly, with responses within a second and cost per classification a concern.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Choose a smaller, faster Claude model that meets classification-quality checks and the workload's end-to-end latency and per-request cost targets at the expected weekly volume.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- classification-quality checks
- labeled sample
- classification
- end-to-end latency

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- None

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| If the smaller model meets the quality bar at the required latency and cost, choose it; otherwise, compare larger models or adjust effort. | `PRACTICAL_GUIDANCE` |
| Make the decision for the specific workload rather than assuming smaller always wins. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Links

- [Claude Platform documentation: Choosing the right model – Option 1: Start efficiency-first](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model#option-1-start-efficiency-first) (source: references)
- [Claude Platform documentation: Choosing the right model – Model selection matrix](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model#model-selection-matrix) (source: references)
- [Claude Platform documentation: Define success criteria and build evaluations – Define your success criteria](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#define-your-success-criteria) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 3 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

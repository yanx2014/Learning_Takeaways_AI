# Question 52

## Situation

A coding service uses one capable model for frequent, simple lint explanations and rare, complex repository-wide debugging, creating routine cost and latency concerns.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Use low effort for lint explanations and higher effort for debugging on the current model, then compare quality, latency, and cost for each workload before adding a second model.

Verification: **SUPPORTED** (95/100)

## CS Concepts

- latency
- cache hits

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Agentic Engineering Concepts

- effort parameter
- tool calls
- thinking
- per-message effort changes

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use low effort for simple, speed-sensitive tasks and higher effort for complex reasoning, adjusted by task complexity. | `ANTHROPIC_RECOMMENDATION` |
| Evaluate each workload at its effort level for savings and unacceptable quality loss. | `PRACTICAL_GUIDANCE` |
| Keep effort constant within a conversation that relies on cache hits. | `DOCUMENTATION_GUIDANCE` |
| Consider tuning effort before switching models. | `ANTHROPIC_RECOMMENDATION` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Effort – How effort works](https://platform.claude.com/docs/en/build-with-claude/effort#how-effort-works) (source: references)
- [Claude Platform documentation: Effort – Best practices](https://platform.claude.com/docs/en/build-with-claude/effort#best-practices) (source: references)
- [Claude Platform documentation: Choosing the right model – Establish key criteria](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model#establish-key-criteria) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 1 supported, 5 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

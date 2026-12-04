# Question 45

## Situation

A fraud-analysis prompt performs well on ordinary cases but misses long chains of evidence across many transactions despite prompt improvements.

Verification: **SUPPORTED** (100/100)

## Solution

Enable adaptive thinking with a higher effort setting for the complex-case route only, then re-run the labeled set of complex cases to confirm the gap closes at an acceptable cost and latency.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- labeled set
- latency

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- multi-step reasoning
- adaptive thinking
- thinking blocks
- effort parameter
- complex-case route

Verification: **SUPPORTED** (95/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Enable adaptive thinking with a higher effort setting for the complex-case route only, then re-run the labeled set of complex cases to confirm the gap closes at an acceptable cost and latency. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Effort – How effort works](https://platform.claude.com/docs/en/build-with-claude/effort#how-effort-works) (source: references)
- [Claude Platform documentation: Effort – Effort with thinking](https://platform.claude.com/docs/en/build-with-claude/effort#effort-with-thinking) (source: references)
- [Claude Platform documentation: Extended thinking – Migrating to adaptive thinking](https://platform.claude.com/docs/en/build-with-claude/extended-thinking#migrating-to-adaptive-thinking) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (95/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

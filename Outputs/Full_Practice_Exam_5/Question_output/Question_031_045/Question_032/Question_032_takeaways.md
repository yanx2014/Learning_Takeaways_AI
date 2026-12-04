# Question 32

## Situation

A troubleshooting assistant’s top-ranked root cause sometimes changes for the same incident evidence, making it difficult to reliably compare two prompt revisions that looked better in a quick demo.

Verification: **SUPPORTED** (95/100)

## Solution

Run several trials per case for each revision using the same cases and trial counts, and compare their success rates and critical-failure rates.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- prompt revisions
- Outputs vary between runs

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Think in terms of success rates across trials rather than single results. | `ANTHROPIC_RECOMMENDATION` |
| Run several trials per case for each revision, and compare their success rates and critical-failure rates on the same set of cases. | `PRACTICAL_GUIDANCE` |
| Compare both revisions on the same cases and trial counts. | `PRACTICAL_GUIDANCE` |
| Reuse the same set for later revisions to make future comparisons cheap and consistent. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Anthropic Engineering: Demystifying evals for AI agents – How to think about non-determinism in evaluations for agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#how-to-think-about-non-determinism-in-evaluations-for-agents) (source: references)
- [Claude Platform documentation: Glossary – Temperature](https://platform.claude.com/docs/en/about-claude/glossary#temperature) (source: references)
- [Claude Platform documentation: Define success criteria and build evaluations – Build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#build-evaluations) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

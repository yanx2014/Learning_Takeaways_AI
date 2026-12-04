# Question 17

## Situation

A Claude-powered archive search service is used daily and requires ownership beyond launch as its model approaches deprecation.

Verification: **SUPPORTED** (100/100)

## Solution

Operate and maintain the service through monitoring, incident response, and planned improvements.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- monitoring
- incident response
- regression suite

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- evals
- capability tests

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Test applications with newer models well before the current model's retirement date. | `ANTHROPIC_RECOMMENDATION` |
| Maintain and run evals continuously after launch. | `DOCUMENTATION_GUIDANCE` |
| Set clear operational ownership for ongoing work. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Anthropic Engineering: Demystifying evals for AI agents – Maintain and use the eval long-term](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#maintain-and-use-the-eval-long-term) (source: references)
- [Claude Platform documentation: Model deprecations – Best practices](https://platform.claude.com/docs/en/about-claude/model-deprecations#best-practices) (source: references)
- [Anthropic Engineering: Demystifying evals for AI agents – How evals fit with other methods for a holistic understanding of agents](<https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#how-evals-fit-with-other-methods-for-a-holistic-understanding-of-agents>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

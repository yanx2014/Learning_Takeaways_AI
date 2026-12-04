# Question 4

## Situation

A newer model improves reasoning by 11 percent but breaks the required output structure in 4 percent of responses, while the current model meets it.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Revise the system prompt for the newer model, repeat representative and regression evaluations, and migrate only after the results resolve the observed formatting regression while retaining the reasoning improvement.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- output structure

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- system prompt
- regression evaluations
- capability evals
- model migration

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Adjust prompts for a new model. | `DOCUMENTATION_GUIDANCE_AND_ANTHROPIC_RECOMMENDATION` |
| Regression evals should pass at nearly 100 percent. | `PRACTICAL_GUIDANCE` |
| Migrate once the revised prompt resolves the regression and keeps the reasoning improvement. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Prompting best practices – Migration considerations](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#migration-considerations) (source: references)
- [Anthropic Engineering: Demystifying evals for AI agents – Capability vs. regression evals](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#capability-vs-regression-evals) (source: references)
- [Claude Platform documentation: Define success criteria and build evaluations – Build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#build-evaluations) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 3 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

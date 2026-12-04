# Question 14

## Situation

A claims-triage prompt succeeds on ten development examples but fails on real claims with multiple dates and conflicting adjuster notes, and the team cannot show which proposed wording fix helps.

Verification: **SUPPORTED** (100/100)

## Solution

Collect representative failing claims, record the correct decision for each, add them to the evaluation set, and compare each proposed wording against that set, including the ten original examples, to identify improvements and regressions.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- test cases
- evaluation set
- regressions

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- engineering prompts

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Collect representative failing claims, record the correct decision for each, add them to the evaluation set, and compare each proposed wording against that set. | `PRACTICAL_GUIDANCE` |
| Define success criteria and test against them before engineering prompts. | `ANTHROPIC_RECOMMENDATION` |
| Choose the winning wording based on evidence. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Define success criteria and build evaluations – Build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#build-evaluations) (source: references)
- [Claude Platform documentation: Prompting best practices – Use examples effectively](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#use-examples-effectively) (source: references)
- [Anthropic Engineering: Demystifying evals for AI agents – Collect tasks for the initial eval dataset](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#collect-tasks-for-the-initial-eval-dataset) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

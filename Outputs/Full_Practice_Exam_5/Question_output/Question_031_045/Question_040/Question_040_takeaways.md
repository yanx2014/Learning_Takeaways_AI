# Question 40

## Situation

A product-description prompt fails on conflicting or missing attributes, while twelve hand-written test cases are too few to assess revisions and expanding them by hand would take weeks.

Verification: **SUPPORTED** (95/100)

## Solution

Have Claude generate many edge cases from the twelve seed examples, including conflicting and missing attributes, review their expected outputs, and grade revisions with code.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- edge cases
- test cases
- expected outputs
- automated checks

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- prompt revision
- generate more test cases from a baseline set
- automated grading

Verification: **SUPPORTED** (90/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use more test cases with automated checks to assess prompt revisions. | `ANTHROPIC_RECOMMENDATION` |
| Use Claude to generate more test cases from a baseline set. | `ANTHROPIC_RECOMMENDATION` |
| Seed generation with the twelve examples and request conflicting and missing attributes. | `PRACTICAL_GUIDANCE` |
| Review the expected outputs to keep the test set trustworthy. | `PRACTICAL_GUIDANCE` |
| Compare each prompt revision on the same larger test set using automated grading. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Define success criteria and build evaluations – Eval design principles](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#eval-design-principles) (source: references)
- [Claude Platform documentation: Define success criteria and build evaluations – Example evals](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#example-evals) (source: references)
- [Anthropic Engineering: Demystifying evals for AI agents – Collect tasks for the initial eval dataset](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#collect-tasks-for-the-initial-eval-dataset) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (90/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

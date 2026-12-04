# Question 6

## Situation

An event organizer's Claude assistant handles ordinary attendee inquiries reliably but struggles with increasingly common accessibility requests.

Verification: **SUPPORTED** (100/100)

## Solution

Refine the prompt for accessibility inquiries, evaluate the revised behavior across relevant categories, and continue iterating on the results.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- regression

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- capability evals
- regression evals

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use the evaluation evidence to refine the instructions for accessibility inquiries. | `PRACTICAL_GUIDANCE` |
| Use an accessibility set to measure the gain and an ordinary-attendee set to catch any regression. | `PRACTICAL_GUIDANCE` |
| Continue iterating based on the measured results. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Anthropic Engineering: Demystifying evals for AI agents – Capability vs. regression evals](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#capability-vs-regression-evals) (source: references)
- [Claude Platform documentation: Define success criteria and build evaluations – Build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#build-evaluations) (source: references)
- [Claude Platform documentation: Define success criteria and build evaluations – Eval design principles](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#eval-design-principles) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

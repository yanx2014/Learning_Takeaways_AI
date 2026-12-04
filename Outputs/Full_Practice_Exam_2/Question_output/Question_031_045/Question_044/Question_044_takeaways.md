# Question 44

## Situation

A team is replacing a trusted but undocumented prototype document classifier with a production service that must match or beat it and support rollback.

Verification: **SUPPORTED** (100/100)

## Solution

First capture the prototype's behavior as a baseline evaluation set from representative labeled documents, then version the production candidate and compare it with that baseline before users move to it, keeping the prototype available until the candidate passes for rollback.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- baseline evaluation set
- representative labeled documents
- Versioning
- regression suite
- rollback

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- None

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Build a baseline evaluation set from representative labeled documents to make the prototype's behavior measurable. | `PRACTICAL_GUIDANCE` |
| Version the production candidate and compare it against the baseline before users move to it. | `PRACTICAL_GUIDANCE` |
| Use the baseline as a regression suite for later changes. | `PRACTICAL_GUIDANCE` |
| Keep the prototype available until the candidate passes to provide a rollback path. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Define success criteria and build evaluations – Build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#build-evaluations) (source: references)
- [Anthropic Engineering: Demystifying evals for AI agents – Capability vs. regression evals](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#capability-vs-regression-evals) (source: references)
- [Anthropic Engineering: Demystifying evals for AI agents – Collect tasks for the initial eval dataset](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#collect-tasks-for-the-initial-eval-dataset) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (95/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

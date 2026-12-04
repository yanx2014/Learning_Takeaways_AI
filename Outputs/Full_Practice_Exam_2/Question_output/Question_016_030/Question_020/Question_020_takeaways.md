# Question 20

## Situation

A support team editing its production system prompt directly cannot reproduce earlier behavior or determine whether new failures came from a prompt edit or another change.

Verification: **SUPPORTED** (100/100)

## Solution

Keep prompts as versioned files in source control, review changes like code, run the evaluation set in CI on each change, and record the prompt version used by each release.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- versioned files
- source control
- diff
- evaluation set
- CI
- regressions
- Rollback

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- production system prompt

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Keep prompts as versioned files in source control. | `PRACTICAL_GUIDANCE` |
| Review changes like code. | `PRACTICAL_GUIDANCE` |
| Run the evaluation set in CI on each change. | `PRACTICAL_GUIDANCE` |
| Record the prompt version used by each release. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Define success criteria and build evaluations – Build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#build-evaluations) (source: references)
- [Anthropic Engineering: Demystifying evals for AI agents – Maintain and use the eval long-term](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#maintain-and-use-the-eval-long-term) (source: references)
- [Anthropic Engineering: Demystifying evals for AI agents – Capability vs. regression evals](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#capability-vs-regression-evals) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

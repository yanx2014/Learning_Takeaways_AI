# Question 44

## Situation

After an operations agent’s model was upgraded based on public coding benchmarks without task-specific tests, some valid business requests called different tools and two refunds entered the wrong workflow.

Verification: **SUPPORTED** (100/100)

## Solution

Before promotion, run a task-specific evaluation of tool selection and argument accuracy on representative requests for both models and compare failures.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- public coding benchmarks
- edge-case handling

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Agentic Engineering Concepts

- tool selection
- argument accuracy
- task-specific evaluation

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Create benchmark tests specific to the use case, test with actual prompts and data, and compare accuracy and edge-case handling across models. | `ANTHROPIC_RECOMMENDATION` |
| Evaluate representative requests with expected tool choices and arguments for both the current and candidate model. | `DOCUMENTATION_BASED_PRACTICE` |
| Use a staged rollout after the evaluation as a further check against surprises in production. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Choosing the right model – Decide whether to upgrade or change models](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model#decide-whether-to-upgrade-or-change-models) (source: references)
- [Claude Platform documentation: Define success criteria and build evaluations – Build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#build-evaluations) (source: references)
- [Anthropic Engineering: Writing effective tools for AI agents—using AI agents](https://www.anthropic.com/engineering/writing-tools-for-agents) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 3 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

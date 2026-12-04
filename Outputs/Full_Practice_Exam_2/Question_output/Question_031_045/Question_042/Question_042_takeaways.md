# Question 42

## Situation

A code-modernization agent often declines migrations or stops early with a partial plan after a 20,000-token task budget was added, although max_tokens per request remains unchanged.

Verification: **SUPPORTED** (100/100)

## Solution

Raise the task budget to fit the measured length of these tasks, and keep max_tokens as the hard per-request ceiling on output tokens.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- Task budgets
- agentic loop

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Raise the task budget before debugging other parameters. | `DOCUMENTATION_GUIDANCE` |
| Size budgets from measured per-task token spend rather than a fixed default. | `DOCUMENTATION_GUIDANCE` |
| Keep max_tokens as the hard per-request ceiling on output tokens. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Task budgets – Task budgets are advisory, not enforced](https://platform.claude.com/docs/en/build-with-claude/task-budgets#task-budgets-are-advisory-not-enforced) (source: references)
- [Claude Platform documentation: Task budgets – Choosing a budget](https://platform.claude.com/docs/en/build-with-claude/task-budgets#choosing-a-budget) (source: references)
- [Claude Platform documentation: Task budgets – When to use task budgets](https://platform.claude.com/docs/en/build-with-claude/task-budgets#when-to-use-task-budgets) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (100/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

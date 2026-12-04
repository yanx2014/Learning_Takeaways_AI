# Question 35

## Situation

A coding agent migrating a large application across fresh context windows repeats work and can leave broken code for later sessions.

Verification: **SUPPORTED** (100/100)

## Solution

Have the agent work on one feature at a time, commit to git with descriptive messages, and update a progress file that the next session reads first.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- git

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- long-running agents
- progress file
- context window

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Work on one feature at a time, commit to git with descriptive messages, and update a progress file that the next session reads first. | `ANTHROPIC_RECOMMENDATION` |
| Review progress notes, tests, and git logs at the start of each fresh context window. | `DOCUMENTATION_GUIDANCE_AND_ANTHROPIC_RECOMMENDATION` |
| Commit after each feature. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Anthropic Engineering: Effective harnesses for long-running agents – Incremental progress](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents#incremental-progress) (source: references)
- [Anthropic Engineering: Effective harnesses for long-running agents – Getting up to speed](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents#getting-up-to-speed) (source: references)
- [Claude Platform documentation: Prompting best practices – Workflows across multiple context windows](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#workflows-across-multiple-context-windows) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

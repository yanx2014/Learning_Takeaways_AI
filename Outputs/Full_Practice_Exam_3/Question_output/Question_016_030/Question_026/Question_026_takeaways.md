# Question 26

## Situation

Developers spend many turns correcting results from short Claude Code requests for small tasks.

Verification: **SUPPORTED** (100/100)

## Solution

Scope each task by naming the file, scenario, and testing preferences, such as a specific edge case and no mocks, and point Claude to an existing implementation in the codebase as the pattern to follow.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- edge case
- mocks
- git history

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Agentic Engineering Concepts

- scoping the task
- referencing existing patterns

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Scope each task by naming the file, the scenario to cover, and any testing preferences, such as a specific edge case and no mocks. | `DOCUMENTATION_GUIDANCE` |
| Point Claude to an existing implementation in the codebase as the pattern to follow, such as a similar widget on the same page. | `DOCUMENTATION_GUIDANCE` |
| Point Claude to sources, such as a file's git history, for questions about why code looks the way it does. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Best practices for Claude Code – Provide specific context in your prompts](https://code.claude.com/docs/en/best-practices#provide-specific-context-in-your-prompts) (source: references)
- [Claude Code documentation: Best practices for Claude Code – Communicate effectively](https://code.claude.com/docs/en/best-practices#communicate-effectively) (source: references)
- [Claude Code documentation: Best practices for Claude Code – Avoid common failure patterns](<https://code.claude.com/docs/en/best-practices#avoid-common-failure-patterns>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

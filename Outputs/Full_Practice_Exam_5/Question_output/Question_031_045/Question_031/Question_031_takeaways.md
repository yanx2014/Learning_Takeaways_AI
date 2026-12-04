# Question 31

## Situation

A developer needs to find currency rounding in a large legacy codebase while keeping the main conversation focused on findings for subsequent implementation.

Verification: **SUPPORTED** (100/100)

## Solution

Let Claude delegate the search to the built-in Explore subagent, which reads files separately and returns only a summary of its findings to the conversation.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- currency rounding

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- subagents
- read-only agent
- context

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Let Claude delegate the search to the built-in Explore subagent, which reads files separately and returns only a summary of its findings to the conversation. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Create custom subagents – Built-in subagents](https://code.claude.com/docs/en/sub-agents#built-in-subagents) (source: references)
- [Claude Code documentation: Best practices – Use subagents for investigation](https://code.claude.com/docs/en/best-practices#use-subagents-for-investigation) (source: references)
- [Claude Code documentation: Best practices – Explore first, then plan, then code](https://code.claude.com/docs/en/best-practices#explore-first-then-plan-then-code) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (75/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

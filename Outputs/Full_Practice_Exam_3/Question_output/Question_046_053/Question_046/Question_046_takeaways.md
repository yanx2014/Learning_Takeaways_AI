# Question 46

## Situation

A long Claude Code session refactoring a payments module is near its context limit, while the team needs to retain the current objective, accepted design decisions, and one unresolved test failure.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Run /compact with focus instructions naming the current objective, accepted design decisions, and the one failing test, and record the accepted design decisions in the project CLAUDE.md or a committed notes file.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- context
- summary

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- /compact
- CLAUDE.md

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Run /compact with focus instructions that name the current objective, the accepted design decisions, and the one failing test the summary must keep. | `DOCUMENTATION_BASED_PRACTICE` |
| Record the accepted design decisions in the project CLAUDE.md or a committed notes file. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Manage sessions – Manage context within a session](https://code.claude.com/docs/en/sessions#manage-context-within-a-session) (source: references)
- [Claude Code documentation: How Claude remembers your project – Instructions seem lost after /compact](https://code.claude.com/docs/en/memory#instructions-seem-lost-after-/compact) (source: references)
- [Claude Code documentation: Best practices – Manage context aggressively](https://code.claude.com/docs/en/best-practices#manage-context-aggressively) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

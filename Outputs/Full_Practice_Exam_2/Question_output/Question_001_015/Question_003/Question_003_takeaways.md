# Question 3

## Situation

A monorepo's 600-line CLAUDE.md loads all frontend, backend, and database conventions in every Claude Code session, and backend rules get applied to React files.

Verification: **SUPPORTED** (100/100)

## Solution

Move each area's conventions into .claude/rules files with paths fields in YAML frontmatter so frontend, backend, and database rules load only when Claude reads or edits matching files, leave shared conventions without paths fields so they load unconditionally, and keep CLAUDE.md short.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- monorepo
- YAML frontmatter

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Agentic Engineering Concepts

- CLAUDE.md
- .claude/rules
- path-scoped rule

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Move each area's conventions into .claude/rules files with paths frontmatter so frontend, backend, and database rules load only for matching files. | `PRACTICAL_GUIDANCE` |
| Leave shared conventions in rules without a paths field so they load unconditionally. | `PRACTICAL_GUIDANCE` |
| Keep CLAUDE.md short. | `ANTHROPIC_RECOMMENDATION` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: How Claude remembers your project – Path-specific rules](https://code.claude.com/docs/en/memory#path-specific-rules) (source: references)
- [Claude Code documentation: How Claude remembers your project – Organize rules with .claude/rules/](https://code.claude.com/docs/en/memory#organize-rules-with-claude/rules/) (source: references)
- [Claude Code documentation: How Claude remembers your project – Import additional files](https://code.claude.com/docs/en/memory#import-additional-files) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 3 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

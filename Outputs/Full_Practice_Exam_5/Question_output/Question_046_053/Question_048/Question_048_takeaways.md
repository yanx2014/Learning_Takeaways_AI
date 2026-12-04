# Question 48

## Situation

A consulting team needs consistent coding standards across nine repositories while keeping project-specific build commands and architecture notes, but duplicated standards have drifted apart.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Put common coding standards in a shared CLAUDE.md scope that reaches all nine repositories, or use @path imports from each project file, while keeping each repository’s build commands and architecture notes in its local CLAUDE.md.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## CS Concepts

- None

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- CLAUDE.md
- scopes
- @path imports

Verification: **SUPPORTED** (95/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Put common coding standards in a shared CLAUDE.md scope that reaches all nine repositories, and keep each project's build commands and architecture notes in its own local CLAUDE.md file. | `DOCUMENTATION_BASED_PRACTICE` |
| Alternatively, use @path imports from each project file to pull shared standards from a common location. | `DOCUMENTATION_BASED_PRACTICE` |
| Review the combined instructions for conflicts. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: How Claude remembers your project – Choose where to put CLAUDE.md files](https://code.claude.com/docs/en/memory#choose-where-to-put-claude-md-files) (source: references)
- [Claude Code documentation: How Claude remembers your project – Import additional files](https://code.claude.com/docs/en/memory#import-additional-files) (source: references)
- [Claude Code documentation: How Claude remembers your project – Manage CLAUDE.md for large teams](https://code.claude.com/docs/en/memory#manage-claude-md-for-large-teams) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 3 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

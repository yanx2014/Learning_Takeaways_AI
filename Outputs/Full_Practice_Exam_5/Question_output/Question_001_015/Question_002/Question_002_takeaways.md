# Question 2

## Situation

Five service folders in a monorepo have drifted copies of shared API and testing conventions in their CLAUDE.md files.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Move the shared conventions into one file and import it with @path syntax from each service's CLAUDE.md, keeping service-specific rules local.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- monorepo
- Relative import paths

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- CLAUDE.md
- @path syntax

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Move the shared conventions into one file and import it with @path syntax from each service's CLAUDE.md, keeping service-specific rules local | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: How Claude remembers your project – Import additional files](https://code.claude.com/docs/en/memory#import-additional-files) (source: references)
- [Claude Code documentation: How Claude remembers your project – How CLAUDE.md files load](https://code.claude.com/docs/en/memory#how-claude-md-files-load) (source: references)
- [Claude Code documentation: How Claude remembers your project – Choose where to put CLAUDE.md files](https://code.claude.com/docs/en/memory#choose-where-to-put-claude-md-files) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (80/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

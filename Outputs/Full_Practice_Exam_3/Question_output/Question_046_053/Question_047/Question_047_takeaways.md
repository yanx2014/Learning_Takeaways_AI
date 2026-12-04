# Question 47

## Situation

After starting Claude Code at the monorepo root, a developer sees only the root CLAUDE.md under /context Memory files and concludes the packages/billing CLAUDE.md is broken.

Verification: **SUPPORTED** (100/100)

## Solution

Ask Claude to read a file in packages/billing and look for the Loaded line with its path, because subdirectory CLAUDE.md files load on demand rather than at launch.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Verification: **NEEDS_HUMAN_REVIEW** (0/100)

## Agentic Engineering Concepts

- CLAUDE.md
- Memory files
- /context

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Create the CLAUDE.md file from the shell, then ask Claude to read a file in that subdirectory and look for the Loaded line. | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: How Claude remembers your project – Troubleshoot memory issues](https://code.claude.com/docs/en/memory#troubleshoot-memory-issues) (source: references)
- [Claude Code documentation: How Claude remembers your project – How CLAUDE.md files load](https://code.claude.com/docs/en/memory#how-claude-md-files-load) (source: references)
- [Claude Code documentation: How Claude remembers your project – Choose where to put CLAUDE.md files](<https://code.claude.com/docs/en/memory#choose-where-to-put-claude-md-files>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (0/100): Fields: 3 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

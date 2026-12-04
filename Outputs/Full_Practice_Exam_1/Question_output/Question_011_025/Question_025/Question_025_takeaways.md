# Question 25

## Situation

A team keeps repeating the repository's test command, formatting rules, and architecture conventions to Claude Code at the start of each session.

Verification: **SUPPORTED** (100/100)

## Solution

Commit a concise CLAUDE.md at the repository root containing the project's test command, formatting rules, and architecture conventions so it loads in full at the start of every Claude Code session in that repository, is shared with teammates through source control, and does not apply to their other projects.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- test command
- formatting rules
- architecture conventions
- source control

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- project CLAUDE.md
- Claude Code session
- skills that load on demand

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use a project CLAUDE.md for build and test commands, coding standards, and architectural decisions. | `ANTHROPIC_RECOMMENDATION` |
| Keep the project CLAUDE.md concise because the full file is loaded every session. | `DOCUMENTATION_GUIDANCE` |
| Move longer reference material into skills that load on demand. | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: How Claude remembers your project – Choose where to put CLAUDE.md files](https://code.claude.com/docs/en/memory#choose-where-to-put-claude-md-files) (source: references)
- [Claude Code documentation: How Claude remembers your project – Set up a project CLAUDE.md](https://code.claude.com/docs/en/memory#set-up-a-project-claude-md) (source: references)
- [Claude Code documentation: Extend Claude Code – Understand how features load](https://code.claude.com/docs/en/features-overview#understand-how-features-load) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (95/100): Fields: 6 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

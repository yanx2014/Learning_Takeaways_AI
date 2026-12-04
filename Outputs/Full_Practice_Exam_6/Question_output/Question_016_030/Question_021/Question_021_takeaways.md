# Question 21

## Situation

A repository has a stable, eight-step release-review procedure that Claude Code should load only for matching tasks, with no external system access needed.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Package the eight-step release-review procedure as a project skill in .claude/skills with a description of when it applies, so Claude loads the full instructions only for release reviews without needing a server, tool code, or separate agent.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- version control

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- project skill
- Skills
- loads on demand
- short description
- full content loads when a task matches

Verification: **SUPPORTED** (95/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Package the procedure as a project skill in .claude/skills with a description of when it applies, so that Claude loads the full instructions only for release reviews | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Extend Claude Code – Compare similar features](https://code.claude.com/docs/en/features-overview#compare-similar-features) (source: references)
- [Claude Code documentation: Extend Claude Code – Understand how features load](https://code.claude.com/docs/en/features-overview#understand-how-features-load) (source: references)
- [Claude Code documentation: Extend Claude with skills – Choose where skills load](https://code.claude.com/docs/en/skills#where-skills-live) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

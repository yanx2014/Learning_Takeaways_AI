# Question 36

## Situation

A release-notes skill created in claude.ai settings appears in Claude Code sessions signed in with claude.ai but not for a teammate using an API key, while the whole team needs it in the repository.

Verification: **SUPPORTED** (100/100)

## Solution

Add the skill to the repository as a project skill in .claude/skills and commit it, so it loads for each teammate however they sign in.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- API key
- repository

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- project skill
- Skills synced from claude.ai

Verification: **SUPPORTED** (95/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Add the skill to the repository as a project skill in .claude/skills and commit it, so it loads for each teammate however they sign in | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Extend Claude with skills – Where synced skills load](https://code.claude.com/docs/en/skills#where-synced-skills-load) (source: references)
- [Claude Code documentation: Extend Claude with skills – Choose where skills load](https://code.claude.com/docs/en/skills#where-skills-live) (source: references)
- [Claude Code documentation: Extend Claude Code – Compare similar features](https://code.claude.com/docs/en/features-overview#compare-similar-features) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (95/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

# Question 32

## Situation

A repository needs shared Claude Code permission rules for every teammate and a developer-specific override that must never be committed.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Commit shared permission rules in .claude/settings.json and put the developer's personal override that loosens a rule in .claude/settings.local.json, which Claude Code keeps out of version control and applies over the project file for that developer only.

Verification: **SUPPORTED** (90/100)

## CS Concepts

- version control
- git excludes

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- permission rules
- Settings precedence

Verification: **SUPPORTED** (95/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Commit the shared rules in .claude/settings.json, and put the personal override in .claude/settings.local.json. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Settings files and precedence – Compare the scope of each settings file](https://code.claude.com/docs/en/settings#compare-the-scope-of-each-settings-file) (source: explanation, references)
- [Claude Code documentation: Settings files and precedence – Keep personal settings out of a repository](https://code.claude.com/docs/en/settings#keep-personal-settings-out-of-a-repository) (source: references)
- [Claude Code documentation: Settings files and precedence – Share settings with your team](https://code.claude.com/docs/en/settings#share-settings-with-your-team) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

# Question 31

## Situation

A release skill must run only when explicitly commanded, while a dependency-audit skill's extensive file exploration must stay out of the main conversation context.

Verification: **SUPPORTED** (100/100)

## Solution

Set disable-model-invocation to true in the release skill's frontmatter and add context: fork to the audit skill's frontmatter so it runs in a separate subagent that neither sees nor fills the main conversation history.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- frontmatter

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (0/100)

## Agentic Engineering Concepts

- skills
- subagent
- conversation history
- main context

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Set disable-model-invocation to true for workflows with side effects or timing a person should control. | `DOCUMENTATION_GUIDANCE` |
| Ensure the audit skill's instructions stand on their own. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Extend Claude with skills – Control who invokes a skill](https://code.claude.com/docs/en/skills#control-who-invokes-a-skill) (source: references)
- [Claude Code documentation: Extend Claude with skills – Run skills in a subagent](https://code.claude.com/docs/en/skills#run-skills-in-a-subagent) (source: references)
- [Claude Code documentation: Extend Claude with skills – Frontmatter reference](https://code.claude.com/docs/en/skills#frontmatter-reference) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (0/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

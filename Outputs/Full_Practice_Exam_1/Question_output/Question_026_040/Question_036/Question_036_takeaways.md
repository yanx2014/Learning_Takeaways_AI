# Question 36

## Situation

An Agent SDK service discovers specifically described project skills in .claude/skills, but Claude never invokes them for matching requests when its explicit tools list contains only Read, Grep, and Bash.

Verification: **SUPPORTED** (98/100)

## Solution

Add Skill to the explicit tools list so Claude can invoke the discovered skills while the session remains tightly scoped.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- explicit tools list
- skills allowlist

Verification: **UNSUPPORTED** (72/100)

## Agentic Engineering Concepts

- Agent SDK session
- Skill tool

Verification: **SUPPORTED** (95/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Include Skill whenever passing an explicit tools list in an Agent SDK session. | `DOCUMENTATION_GUIDANCE` |
| Check the skills allowlist and description quality when troubleshooting skills that are not being used. | `DOCUMENTATION_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Code documentation: Agent Skills in the SDK – Set up skills in a session](https://code.claude.com/docs/en/agent-sdk/skills#set-up-skills-in-a-session) (source: references)
- [Claude Code documentation: Agent Skills in the SDK – Skill not being used](https://code.claude.com/docs/en/agent-sdk/skills#skill-not-being-used) (source: references)
- [Claude Code documentation: Agent Skills in the SDK – How skills work with the Agent SDK](https://code.claude.com/docs/en/agent-sdk/skills#how-skills-work-with-the-agent-sdk) (source: references)


## Overall Verification

**FAIL** (72/100): Fields: 4 supported, 1 needing review, 1 unsupported/quotation-not-found; verification status: FAIL; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

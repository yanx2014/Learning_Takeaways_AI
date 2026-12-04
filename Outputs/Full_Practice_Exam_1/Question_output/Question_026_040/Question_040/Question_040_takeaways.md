# Question 40

## Situation

A general-purpose Claude assistant handling university application inquiries repeats completed work, loses track of which issue remains open, and must cover areas needing distinct tools and expertise.

Verification: **SUPPORTED** (100/100)

## Solution

Introduce an orchestrator that assigns the inquiry's admissions, scholarship, and housing tasks to dedicated subagents and reconciles their results.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- dedicated subagents
- own context
- orchestrator
- delegation
- tool restrictions

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Introduce an orchestrator that assigns the inquiry's admissions, scholarship, and housing tasks to dedicated subagents and reconciles their results. | `PRACTICAL_GUIDANCE` |
| The orchestrator still tracks progress so delegation does not create gaps. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Subagents in the SDK – Benefits of using subagents](https://code.claude.com/docs/en/agent-sdk/subagents#benefits-of-using-subagents) (source: references)
- [Claude Code documentation: Subagents in the SDK – Tool restrictions](https://code.claude.com/docs/en/agent-sdk/subagents#tool-restrictions) (source: references)
- [Anthropic Engineering: How we built our multi-agent research system – Architecture overview for Research](https://www.anthropic.com/engineering/multi-agent-research-system#architecture-overview-for-research) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (100/100): Fields: 6 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

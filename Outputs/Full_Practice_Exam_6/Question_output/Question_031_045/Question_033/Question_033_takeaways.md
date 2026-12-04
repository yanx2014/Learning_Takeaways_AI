# Question 33

## Situation

A localization service requires read-only subagent reviews, but one review subagent edited a release string file.

Verification: **SUPPORTED** (100/100)

## Solution

Define each review subagent with a tools list limited to read and search tools such as Read, Grep, and Glob, so that edit and shell tools are not in its session at all.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- subagents
- tools field
- read-only
- context
- coordinator

Verification: **SUPPORTED** (95/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Define each review subagent with a tools list limited to read and search tools such as Read, Grep, and Glob, so that edit and shell tools are not in its session at all | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Subagents in the SDK – Tool restrictions](https://code.claude.com/docs/en/agent-sdk/subagents#tool-restrictions) (source: references)
- [Claude Code documentation: Subagents in the SDK – Benefits of using subagents](https://code.claude.com/docs/en/agent-sdk/subagents#benefits-of-using-subagents) (source: references)
- [Claude Code documentation: Configure permissions – Allow and deny rules](https://code.claude.com/docs/en/agent-sdk/permissions#allow-and-deny-rules) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (95/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

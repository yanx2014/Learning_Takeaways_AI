# Question 14

## Situation

A demand-forecasting agent incurs high costs and rarely delegates cleaning tasks to its data-cleaning subagent.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

In the subagent's AgentDefinition, set the model field to a lower-cost model such as haiku, and replace the vague description with a specific statement of when Claude should use it.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Historical verification of previous classification: Verification: **UNSUPPORTED** (65/100)

## Agentic Engineering Concepts

- Claude Agent SDK
- subagent
- AgentDefinition
- model field
- description
- model ID

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Set the subagent's model field to a lower-cost model such as haiku. | `DOCUMENTATION_GUIDANCE` |
| Replace the vague description with a specific statement of when Claude should use it. | `ANTHROPIC_RECOMMENDATION` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Subagents in the SDK – AgentDefinition configuration](https://code.claude.com/docs/en/agent-sdk/subagents#agentdefinition-configuration) (source: references)
- [Claude Code documentation: Subagents in the SDK – Automatic invocation](https://code.claude.com/docs/en/agent-sdk/subagents#automatic-invocation) (source: references)
- [Claude Code documentation: Subagents in the SDK – Benefits of using subagents](<https://code.claude.com/docs/en/agent-sdk/subagents#benefits-of-using-subagents>) (source: references)

## Overall Verification

**FAIL** (65/100): Fields: 3 supported, 2 needing review, 1 unsupported/quotation-not-found; verification status: FAIL; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

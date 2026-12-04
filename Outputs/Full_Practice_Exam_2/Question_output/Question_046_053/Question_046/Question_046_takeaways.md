# Question 46

## Situation

A research agent loads full web pages and long PDFs into its main conversation, and its answers become less reliable after a dozen steps.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Define a source-analysis subagent that reads each page in its own context window and returns only concise, sourced findings to the main agent.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- source-analysis subagent
- context window
- intermediate tool calls
- concurrently

Verification: **NEEDS_HUMAN_REVIEW** (75/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Define a source-analysis subagent that reads each page in its own context window and returns only concise, sourced findings to the main agent. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Subagents in the SDK – Benefits of using subagents](https://code.claude.com/docs/en/agent-sdk/subagents#benefits-of-using-subagents) (source: references)
- [Claude Platform documentation: Context windows – How the context window works](https://platform.claude.com/docs/en/build-with-claude/context-windows#how-the-context-window-works) (source: references)
- [Anthropic Engineering: Effective context engineering for AI agents – Context engineering for long-horizon tasks](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents#context-engineering-for-long-horizon-tasks) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (75/100): Fields: 3 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

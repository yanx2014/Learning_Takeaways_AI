# Question 26

## Situation

A facilities-planning coordinator selects and sequences four specialists for renovation requests, then combines their concise findings into a plan.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Use a manager-supervisor architecture in which the central coordinator selects and sequences specialized subagents with separate toolsets and short conversation histories, then reconciles their concise results into a final plan.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- manager-supervisor architecture
- decomposition
- delegation
- sequencing
- synthesis
- specialized subagents
- context isolation
- separate toolsets and conversation histories
- orchestrator-worker structure

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use a manager-supervisor architecture in which the central coordinator delegates to specialized subagents that maintain separate toolsets and conversation histories, then reconciles their returned results into a final plan | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Subagents in the SDK – What subagents inherit](https://code.claude.com/docs/en/agent-sdk/subagents#what-subagents-inherit) (source: references)
- [Claude Code documentation: Subagents in the SDK – Benefits of using subagents](https://code.claude.com/docs/en/agent-sdk/subagents#benefits-of-using-subagents) (source: references)
- [Anthropic Engineering: How we built our multi-agent research system – Architecture overview for Research](https://www.anthropic.com/engineering/multi-agent-research-system#architecture-overview-for-research) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 3 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

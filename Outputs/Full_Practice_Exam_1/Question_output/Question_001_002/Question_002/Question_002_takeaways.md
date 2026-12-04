# Question 2

## Situation

A customer-service agent runs long sessions with many CRM searches and recently quoted a customer's superseded account status from an old search result still in context even though a newer result showed the current status.

Verification: **SUPPORTED** (100/100)

## Solution

Run account-status lookups in a subagent with its own context window and return only the verified current status and its source to the main agent's conversation; clear older CRM tool results with context editing once the context passes a set token threshold, but only after the agent has saved the verified current facts it still needs to a memory file.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- token threshold
- placeholders

Historical verification of previous classification: Verification: **SUPPORTED** (96/100)

## Agentic Engineering Concepts

- context editing
- subagent
- memory file
- context window

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Write the verified current facts to a memory file before clearing older tool results. | `PRACTICAL_GUIDANCE` |
| Use subagents with clean context and return condensed results so the main agent never sees superseded statuses. | `ANTHROPIC_RECOMMENDATION` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Context editing – Tool result clearing](https://platform.claude.com/docs/en/build-with-claude/context-editing#tool-result-clearing) (source: references)
- [Anthropic Engineering: Effective context engineering for AI agents – Context engineering for long-horizon tasks](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents#context-engineering-for-long-horizon-tasks) (source: references)
- [Claude Platform documentation: Context editing – Using with the memory tool](https://platform.claude.com/docs/en/build-with-claude/context-editing#using-with-the-memory-tool) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

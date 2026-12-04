# Question 2

## Situation

A research agent preloads up to 150,000 tokens of search results, causing wasted context, high latency, and missed files added during the task.

Verification: **NEEDS_HUMAN_REVIEW** (80/100)

## Solution

Give the agent lightweight references such as file paths and stored queries, and let it load the content it needs through tools as the task progresses.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- embedding search

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Agentic Engineering Concepts

- context engineering
- "just in time" context strategies
- lightweight identifiers
- use tools to load data into context at runtime
- hybrid designs

Verification: **SUPPORTED** (90/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Give the agent lightweight references such as file paths and stored queries, and let it load the content it needs through tools as the task progresses | `DOCUMENTATION_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Anthropic Engineering: Effective context engineering for AI agents – Context retrieval and agentic search](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents#context-retrieval-and-agentic-search) (source: references)
- [Anthropic Engineering: Effective context engineering for AI agents – Why context engineering is important to building capable agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents#why-context-engineering-is-important-to-building-capable-agents) (source: references)
- [Anthropic Engineering: Effective context engineering for AI agents – Context engineering for long-horizon tasks](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents#context-engineering-for-long-horizon-tasks) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (80/100): Fields: 2 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

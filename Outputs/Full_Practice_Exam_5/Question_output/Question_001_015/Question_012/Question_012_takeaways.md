# Question 12

## Situation

A new engineer treats prompt engineering and context engineering as interchangeable in a document review with many tool calls and findings carried between steps.

Verification: **SUPPORTED** (100/100)

## Solution

Prompt engineering shapes task instructions and examples, while context engineering selects and manages relevant instructions, data, and state across the review's turns and tool interactions.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- inference
- tokens
- task state

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- prompt engineering
- context engineering
- tool calls
- tool results
- retrieved data

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Choose what to retrieve, keep, summarize, or drop, aiming for the smallest set of high-signal tokens. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Anthropic Engineering: Effective context engineering for AI agents – Context engineering vs. prompt engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents#context-engineering-vs-prompt-engineering) (source: references)
- [Anthropic Engineering: Effective context engineering for AI agents – The anatomy of effective context](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents#the-anatomy-of-effective-context) (source: references)
- [Claude Platform documentation: Prompting best practices – Be clear and direct](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#be-clear-and-direct) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

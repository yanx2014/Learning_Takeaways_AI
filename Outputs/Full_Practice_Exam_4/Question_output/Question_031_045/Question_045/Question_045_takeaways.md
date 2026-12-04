# Question 45

## Situation

Cache reads on the conversation history are much lower than expected when tool_choice changes during a long conversation despite stable tool definitions and system prompt.

Verification: **SUPPORTED** (100/100)

## Solution

Keep tool_choice constant across the conversation and steer tool use through prompt guidance in the messages, as changing tool_choice invalidates cached message blocks.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- cache
- cache hits

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- tool_choice
- tool definitions
- system prompt
- prompt guidance

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Keep tool_choice constant across the conversation and steer tool use through prompt guidance in the messages. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Prompt caching – What invalidates the cache](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#what-invalidates-the-cache) (source: references)
- [Claude Platform documentation: Prompt caching – Structuring your prompt](<https://platform.claude.com/docs/en/build-with-claude/prompt-caching#structuring-your-prompt>) (source: references)
- [Claude Platform documentation: Prompt caching – Tracking cache performance](<https://platform.claude.com/docs/en/build-with-claude/prompt-caching#tracking-cache-performance>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

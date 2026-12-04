# Question 19

## Situation

A Claude tutoring application repeatedly resends shared instructions and growing conversation history, increasing input costs while requiring detailed content and real-time responses.

Verification: **SUPPORTED** (100/100)

## Solution

Apply prompt caching to the unchanged conversation prefix and instruction content so eligible repeated inputs reuse cached processing instead of incurring the ordinary input-token price on each new interactive tutoring request.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- Cache hits
- cache writes
- cache lifetime

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- prompt caching
- conversation history
- multi-turn conversations

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Apply prompt caching to the unchanged conversation prefix and instruction content so eligible repeated inputs reuse cached processing instead of incurring the ordinary input-token price on each new interactive tutoring request. | `PRACTICAL_GUIDANCE` |
| Track cache read and write tokens in usage to confirm the savings. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Prompt caching – How prompt caching works](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#how-prompt-caching-works) (source: references)
- [Claude Platform documentation: Prompt caching – How automatic caching works in multi-turn conversations](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#how-automatic-caching-works-in-multi-turn-conversations) (source: references)
- [Claude Platform documentation: Prompt caching – Pricing](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#pricing) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

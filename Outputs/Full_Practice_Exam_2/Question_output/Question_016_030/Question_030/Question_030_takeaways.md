# Question 30

## Situation

A document assistant sends about 70,000 input tokens per request and needs room for detailed output and tool results as the session continues.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Before each request, count the complete input with the token counting endpoint, including the system prompt, history, tools, and documents, and keep that total plus max_tokens and expected tool results within the context window, compacting history when needed.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- context window
- token counting endpoint
- tool results
- compacting history

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Count the complete input with the token counting endpoint, including system prompt, history, and tool definitions, and keep that total plus max_tokens and expected tool results within the window. | `PRACTICAL_GUIDANCE` |
| Check the total before each request and compact history when needed. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Context windows – How the context window works](https://platform.claude.com/docs/en/build-with-claude/context-windows#how-the-context-window-works) (source: references)
- [Claude Platform documentation: Token counting – How to count message tokens](https://platform.claude.com/docs/en/build-with-claude/token-counting#how-to-count-message-tokens) (source: references)
- [Claude Platform documentation: Context windows – Context window overflow behavior](https://platform.claude.com/docs/en/build-with-claude/context-windows#context-window-overflow-behavior) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 3 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

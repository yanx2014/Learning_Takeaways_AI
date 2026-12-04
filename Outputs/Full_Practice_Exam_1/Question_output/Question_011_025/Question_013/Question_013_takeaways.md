# Question 13

## Situation

A document service rejects some requests before calling Claude because its guard estimates size from characters while the complete requests also contain a system prompt, two tool definitions, and sometimes images.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Send the complete request, with its system prompt, tools, and images, to the token counting endpoint for the target model, then compare that count plus reserved output tokens with the limit.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- character guard
- different tokenizer

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- system prompt
- tools
- target model

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Send the complete request, with its system prompt, tools, and images, to the token counting endpoint for the target model, then compare that count plus reserved output tokens with the limit | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Token counting – How to count message tokens](https://platform.claude.com/docs/en/build-with-claude/token-counting#how-to-count-message-tokens) (source: explanation, references)
- [Claude Platform documentation: Context windows – Context window overflow behavior](<https://platform.claude.com/docs/en/build-with-claude/context-windows#context-window-overflow-behavior>) (source: references)
- [Claude Platform documentation: Token counting – Supported models](<https://platform.claude.com/docs/en/build-with-claude/token-counting#supported-models>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 3 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

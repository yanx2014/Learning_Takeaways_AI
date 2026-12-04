# Question 15

## Situation

A travel company's support assistant drifts to English when customers paste English booking confirmations or switch languages mid-chat, despite the app knowing their chosen language.

Verification: **SUPPORTED** (100/100)

## Solution

State the chosen language explicitly in the system prompt, interpolating the customer's selection instead of relying on Claude to infer it.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- inference

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- system prompt
- response language

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| State the target language explicitly in production applications. | `DOCUMENTATION_GUIDANCE_AND_ANTHROPIC_RECOMMENDATION` |
| Interpolate the user's runtime language choice into the system prompt rather than relying on inference from the user's message. | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Multilingual support – Set the response language](https://platform.claude.com/docs/en/build-with-claude/multilingual-support#set-the-response-language) (source: references)
- [Claude Platform documentation: Multilingual support – Best practices](https://platform.claude.com/docs/en/build-with-claude/multilingual-support#best-practices) (source: references)
- [Claude Platform documentation: Multilingual support – Overview](<https://platform.claude.com/docs/en/build-with-claude/multilingual-support#overview>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

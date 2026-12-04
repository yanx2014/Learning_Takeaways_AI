# Question 18

## Situation

After migrating a document pipeline from Claude Sonnet 4.6 to a newer Claude model while retaining old token counts and budgets, requests exceed the context window, max_tokens settings no longer fit, and costs rise faster than traffic.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Recount representative prompts with the token counting endpoint against the new model, then revise context, max_tokens, and cost budgets using the new counts rather than counts measured on the older model.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- tokenizer
- tokens

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- token counting endpoint
- system prompts
- tools
- max_tokens
- context window

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Recount representative prompts against the model you plan to use rather than reusing counts from earlier models. | `DOCUMENTATION_GUIDANCE` |
| Revise context, max_tokens, and cost budgets using the new counts rather than counts measured on the older model. | `PRACTICAL_GUIDANCE` |
| Monitor actual usage after the change to confirm that revised budgets match real traffic. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Token counting – Supported models](https://platform.claude.com/docs/en/build-with-claude/token-counting#supported-models) (source: references)
- [Claude Platform documentation: Token counting – How to count message tokens](https://platform.claude.com/docs/en/build-with-claude/token-counting#how-to-count-message-tokens) (source: references)
- [Claude Platform documentation: Context windows – How the context window works](https://platform.claude.com/docs/en/build-with-claude/context-windows#how-the-context-window-works) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 3 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

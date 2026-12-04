# Question 12

## Situation

Some reports end abruptly while the response handler treats every non-error response as finished.

Verification: **SUPPORTED** (100/100)

## Solution

Check stop_reason for model_context_window_exceeded and max_tokens, treat both as incomplete, and reduce or split the document when input plus output approaches the context window.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- max_tokens
- stop_reason
- truncation

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- context window

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (0/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Check stop_reason for model_context_window_exceeded and max_tokens and treat both as incomplete. | `DOCUMENTATION_BASED_PRACTICE` |
| Reduce or split the document when input approaches the window. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Stop reasons and fallback – model_context_window_exceeded](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons#model-context-window-exceeded) (source: references)
- [Claude Platform documentation: Context windows – Context window overflow behavior](https://platform.claude.com/docs/en/build-with-claude/context-windows#context-window-overflow-behavior) (source: references)
- [Claude Platform documentation: Token counting – How to count message tokens](<https://platform.claude.com/docs/en/build-with-claude/token-counting#how-to-count-message-tokens>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (0/100): Fields: 3 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

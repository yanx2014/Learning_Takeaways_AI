# Question 23

## Situation

A policy assistant’s user-visible summary stops mid-sentence despite the input using only a small fraction of the model’s context window.

Verification: **SUPPORTED** (100/100)

## Solution

The application should conclude that stop_reason "max_tokens" marks incomplete output at the request’s 80-token limit, branch on stop_reason before display or parsing, and raise max_tokens or request a continuation before showing the reply.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- stop_reason
- max_tokens
- context window
- output tokens
- truncation
- response handler

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| The handler should branch on stop_reason before displaying or parsing anything. | `PRACTICAL_GUIDANCE` |
| The application can raise the limit for this kind of request or ask Claude to continue from where it stopped. | `PRACTICAL_GUIDANCE` |
| Decide whether the summary prompt needs to change only after the handler treats truncation correctly. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Stop reasons and fallback – Ensuring complete responses](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons#ensuring-complete-responses) (source: explanation, references)
- [Claude Platform documentation: Stop reasons and fallback – max_tokens](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons#max-tokens) (source: references)
- [Claude Platform documentation: Context windows – Context window overflow behavior](https://platform.claude.com/docs/en/build-with-claude/context-windows#context-window-overflow-behavior) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (75/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

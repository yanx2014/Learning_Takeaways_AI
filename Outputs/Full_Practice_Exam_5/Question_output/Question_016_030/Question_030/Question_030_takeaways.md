# Question 30

## Situation

A response parser rewrite must be assessed for safe merge before Friday's release after the old parser crashed on non-text content.

Verification: **SUPPORTED** (100/100)

## Solution

Use table-driven tests that feed recorded responses with text, tool_use, refusal, and max_tokens stop reasons through the new parser and assert the expected handling for each case.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- Table-driven tests
- deterministic
- CI

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- tool_use
- stop_reason
- refusal
- max_tokens

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Check stop_reason for every response. | `ANTHROPIC_RECOMMENDATION` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Stop reasons and fallback – Always check stop_reason](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons#always-check-stop-reason) (source: references)
- [Claude Platform documentation: Stop reasons and fallback – refusal](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons#refusal) (source: references)
- [Claude Platform documentation: Stop reasons and fallback – max_tokens](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons#max-tokens) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

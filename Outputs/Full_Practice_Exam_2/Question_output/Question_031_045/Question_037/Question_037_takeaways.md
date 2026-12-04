# Question 37

## Situation

A claims application needs a stable contract for automatically applying Claude eligibility decisions while preventing malformed, refused, or cut-off responses from updating customer records.

Verification: **SUPPORTED** (100/100)

## Solution

Define the decision schema with structured outputs, check stop_reason for refusal or max_tokens before parsing, and validate the decision against business rules before updating customer records.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- decision schema
- parsing
- Business-rule validation
- stable contract

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- structured outputs
- stop_reason
- refusal
- max_tokens

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Define the decision schema with structured outputs, check stop_reason for refusal or max_tokens before parsing, and validate the decision against business rules before updating. | `PRACTICAL_GUIDANCE` |
| Retry rejected decisions or route them to a person so no record is updated on bad data. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Structured outputs – How it works](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#how-it-works) (source: references)
- [Claude Platform documentation: Structured outputs – Invalid outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#invalid-outputs) (source: references)
- [Claude Platform documentation: Stop reasons and fallback – Always check stop_reason](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons#always-check-stop-reason) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

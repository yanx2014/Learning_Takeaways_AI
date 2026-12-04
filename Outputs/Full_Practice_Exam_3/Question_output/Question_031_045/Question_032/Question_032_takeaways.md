# Question 32

## Situation

Malformed shipment records with unexpected fields, missing required values, or incompatible types can crash the Python routing worker.

Verification: **SUPPORTED** (100/100)

## Solution

Parse responses defensively, validate required fields and types, and route invalid records through controlled recovery before downstream workers consume them.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- defensive parsing
- required fields
- types
- schema
- bounded retry

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- Structured outputs
- stop_reason
- max_tokens

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Parse responses defensively, validate required fields and types, and route invalid records through controlled recovery before downstream workers consume them. | `PRACTICAL_GUIDANCE` |
| Check stop_reason first, then validate. | `DOCUMENTATION_BASED_PRACTICE` |
| Route invalid records to a bounded retry or a recorded failure path with enough context to diagnose them. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Structured outputs – Invalid outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#invalid-outputs) (source: references)
- [Claude Platform documentation: Handling stop reasons – Always check stop_reason](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons#always-check-stop-reason) (source: references)
- [Claude Platform documentation: Handling stop reasons – Handle truncated responses gracefully](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons#handle-truncated-responses-gracefully) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

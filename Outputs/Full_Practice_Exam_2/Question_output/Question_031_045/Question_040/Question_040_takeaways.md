# Question 40

## Situation

A Claude expense-coding service has caused two failed nightly imports with malformed JSON records, while some well-formed records have also broken accounting rules.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Define the required schema, constrain Claude's output to that structure, and use local validation including a stop_reason check and business-rule checks on each record before forwarding valid records to the accounting connector, routing invalid records through an explicit error path inside the service.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## CS Concepts

- JSON
- schema
- Local validation
- business-rule checks
- error path

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- Structured outputs
- refusal
- max_tokens
- stop_reason

Verification: **SUPPORTED** (90/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Define the required schema, constrain Claude's output to that structure, and validate each record against the schema before forwarding it to the accounting connector. | `PRACTICAL_GUIDANCE` |
| Include a stop_reason check in local validation and apply business-rule checks to catch well-formed records with wrong values. | `PRACTICAL_GUIDANCE` |
| Route invalid records through an explicit error path inside the service. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Structured outputs – Invalid outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#invalid-outputs) (source: references)
- [Claude Platform documentation: Structured outputs – Why use structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#why-use-structured-outputs) (source: references)
- [Claude Platform documentation: Handling stop reasons – refusal](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons#refusal) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 3 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

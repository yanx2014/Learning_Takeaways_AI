# Question 40

## Situation

A Python insurance service needs claim fields for downstream code, but its regular-expression extraction breaks when headings or punctuation change.

Verification: **SUPPORTED** (100/100)

## Solution

Define the claim category, confidence value, and short rationale as a Pydantic model, call the SDK's messages.parse with structured outputs, and validate business rules such as the confidence range on the parsed object.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- regular expressions
- schema
- typed object
- business rules
- numeric constraints

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- structured outputs

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Define the fields as a Pydantic model and call the SDK's messages.parse with structured outputs. | `PRACTICAL_GUIDANCE` |
| Validate business rules such as the confidence range on the parsed object after parsing. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Structured outputs – Usage](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#usage) (source: references)
- [Claude Platform documentation: Structured outputs – Why use structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#why-use-structured-outputs) (source: references)
- [Claude Platform documentation: Structured outputs – JSON Schema limitations](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#json-schema-limitations) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

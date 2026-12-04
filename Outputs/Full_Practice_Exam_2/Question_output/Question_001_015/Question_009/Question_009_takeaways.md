# Question 9

## Situation

A tool schema declares quantity as a string although the inventory executor needs a positive whole number, allowing malformed values that can cause reservation failures.

Verification: **SUPPORTED** (100/100)

## Solution

Declare quantity as an integer, set strict: true on the tool so inputs follow the schema, and check in the executor that quantity is at least 1 before any stock is reserved.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- input_schema
- integer
- numerical constraints
- validation failures

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- strict: true
- tool_use

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Declare quantity as an integer, set strict: true on the tool so inputs follow the schema, and check in the executor that quantity is at least 1 before any stock is reserved | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Strict tool use – How it works](https://platform.claude.com/docs/en/agents-and-tools/tool-use/strict-tool-use#how-it-works) (source: references)
- [Claude Platform documentation: Structured outputs – JSON Schema limitations](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#json-schema-limitations) (source: references)
- [Claude Platform documentation: Define tools – Best practices for tool definitions](https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools#best-practices-for-tool-definitions) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (100/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

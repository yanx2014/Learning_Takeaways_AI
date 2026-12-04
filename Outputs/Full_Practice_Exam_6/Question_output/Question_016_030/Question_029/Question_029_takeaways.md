# Question 29

## Situation

An onboarding service's structured output schema causes every signup request to fail with a 400 error before generation, while full names must be 2–60 characters and applicants must be adults.

Verification: **SUPPORTED** (100/100)

## Solution

Remove minLength, maxLength, and minimum from the schema, keep the email format, and check in application code after parsing each response that full names are 2–60 characters and applicants are adults.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- JSON Schema
- Numerical constraints
- string constraints
- email string format
- parsing
- validates the parsed response

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- structured outputs

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Take minLength, maxLength, and minimum out of the schema, keep the email format, and check name length and age in application code after parsing each response | `DOCUMENTATION_BASED_PRACTICE` |
| Validate the parsed response in application code and handle failures. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Structured outputs – JSON Schema limitations](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#json-schema-limitations) (source: references)
- [Claude Platform documentation: Structured outputs – How SDK transformation works](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#how-sdk-transformation-works) (source: references)
- [Claude Platform documentation: Structured outputs – Why use structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#why-use-structured-outputs) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (100/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

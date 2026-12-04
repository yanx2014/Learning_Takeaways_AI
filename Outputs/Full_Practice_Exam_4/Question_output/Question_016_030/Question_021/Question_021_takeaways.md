# Question 21

## Situation

A warehouse application’s downstream parser requires one raw JSON object per shipment with fixed fields and compatible value types.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Without structured outputs, specify required fields and value types in an explicit JSON schema and require Claude to return only an object matching it.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- JSON
- JSON schema
- value types

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- structured outputs
- output contract

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Specify the required fields and value types in an explicit JSON schema and require only an object matching it. | `DOCUMENTATION_BASED_PRACTICE` |
| Be specific about format and constraints, and say what to do rather than what not to do. | `ANTHROPIC_RECOMMENDATION` |
| Validate each response before use. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Prompting best practices – Control the format of responses](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#control-the-format-of-responses) (source: references)
- [Claude Platform documentation: Prompting best practices – Be clear and direct](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#be-clear-and-direct) (source: references)
- [Claude Platform documentation: Structured outputs – Why use structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#why-use-structured-outputs) (source: references)


## Overall Verification

**FAIL** (70/100): Fields: 3 supported, 2 needing review, 1 unsupported/quotation-not-found; verification status: FAIL; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

# Question 37

## Situation

Despite a valid schema and clear descriptions, Claude often nests packages wrongly or formats dates inconsistently for the create_shipment tool.

Verification: **SUPPORTED** (100/100)

## Solution

Add an input_examples array to the tool definition with complete examples showing correct nesting, optional fields, and date formats, each valid against the tool's input_schema to avoid a 400 error.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- nested objects
- optional parameters
- format-sensitive inputs

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- input_examples
- input_schema

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use two or three varied examples to cover common shapes. | `DOCUMENTATION_BASED_PRACTICE` |
| Validate examples against the schema before deploying them. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Define tools – Providing tool use examples](https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools#providing-tool-use-examples) (source: references)
- [Claude Platform documentation: Define tools – Requirements and limitations](https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools#requirements-and-limitations) (source: references)
- [Claude Platform documentation: Define tools – Best practices for tool definitions](<https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools#best-practices-for-tool-definitions>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

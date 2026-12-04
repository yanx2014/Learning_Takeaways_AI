# Question 38

## Situation

Claude's tool calls sometimes omit count or send zero, causing the executor to fail despite TypeScript reporting no type errors.

Verification: **SUPPORTED** (100/100)

## Solution

Define the tool's input_schema with count as a required integer, for example through a Zod schema in the SDK's tool helpers, and check in the executor that count is at least 1.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- Zod schema
- TypeScript types
- compile time
- required integer
- validation errors

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- input_schema
- tool helpers
- executor

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Define the tool's input_schema with count as a required integer, for example through a Zod schema in the SDK's tool helpers, and check in the executor that count is at least 1. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: TypeScript SDK – Tool helpers](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/typescript#tool-helpers) (source: references)
- [Claude Platform documentation: Define tools – Specifying client tools](https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools#specifying-client-tools) (source: references)
- [Claude Platform documentation: Strict tool use – How it works](https://platform.claude.com/docs/en/agents-and-tools/tool-use/strict-tool-use#how-it-works) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

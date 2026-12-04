# Question 18

## Situation

Eight TypeScript services use separate hand-written HTTP helpers that handle a new content block type inconsistently and require eight fixes.

Verification: **SUPPORTED** (100/100)

## Solution

Replace the helpers with one shared module built on the official TypeScript SDK and its typed responses, pinned to a tested SDK version that is upgraded deliberately.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- TypeScript
- type definitions
- request parameters
- response fields
- semantic versioning
- backward-incompatible changes
- schema

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- structured outputs
- content block type

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (75/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Replace the helpers with one shared module built on the official TypeScript SDK and its typed responses, pinned to a tested SDK version that is upgraded deliberately. | `DOCUMENTATION_BASED_PRACTICE` |
| Where a service needs responses that match its own schema, use structured outputs. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Structured outputs – Why use structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#why-use-structured-outputs) (source: explanation)
- [Claude Platform documentation: TypeScript SDK – Request and response types](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/typescript#request-and-response-types) (source: references)
- [Claude Platform documentation: TypeScript SDK – Semantic versioning](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/typescript#semantic-versioning) (source: references)
- [Claude Platform documentation: Using the Messages API – Basic request and response](<https://platform.claude.com/docs/en/build-with-claude/working-with-messages#basic-request-and-response>) (source: references)

## Overall Verification

**FAIL** (65/100): Fields: 3 supported, 2 needing review, 1 unsupported/quotation-not-found; verification status: FAIL; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

# Question 45

## Situation

A travel-planning agent's tool calls sometimes carry malformed dates, and its final JSON summary sometimes lacks required fields.

Verification: **SUPPORTED** (100/100)

## Solution

Set strict to true on the tool definitions to validate each tool call's parameters against its input schema, and add an output_config format with a JSON schema to guarantee the final summary includes the required fields.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- input schema
- JSON schema
- structured JSON

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- strict tool use
- tool calls
- agentic workflows

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Set strict to true on the tool definitions, so that each tool call's parameters are validated against that tool's input schema. | `DOCUMENTATION_GUIDANCE` |
| Add an output_config format with a JSON schema for the final summary, as JSON outputs control what Claude says in its response. | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Structured outputs – Using both features together](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#using-both-features-together) (source: references)
- [Claude Platform documentation: Structured outputs – Strict tool use](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#strict-tool-use) (source: references)
- [Claude Platform documentation: Structured outputs – Why use structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#why-use-structured-outputs) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (100/100): Fields: 6 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

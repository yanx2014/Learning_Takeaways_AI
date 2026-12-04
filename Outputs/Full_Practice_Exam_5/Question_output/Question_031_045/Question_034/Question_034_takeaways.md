# Question 34

## Situation

A coding agent's custom edit_file and run_command tools receive malformed arguments and recover poorly from errors.

Verification: **SUPPORTED** (100/100)

## Solution

Use the Anthropic-schema text_editor and bash tools instead of custom equivalents, while the team still executes each operation and controls what each command and edit is allowed to do.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## CS Concepts

- custom schemas
- shell commands

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- Messages API
- text_editor
- bash

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use the Anthropic-schema text_editor and bash tools instead of custom equivalents while the team still executes each operation. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: How tool use works – Anthropic-schema tools (client-executed)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works#anthropic-schema-tools-client-executed) (source: references)
- [Claude Platform documentation: How tool use works – Where tools run](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works#where-tools-run) (source: references)
- [Claude Platform documentation: Code execution tool – Networking and security](<https://platform.claude.com/docs/en/agents-and-tools/tool-use/code-execution-tool#networking-and-security>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 2 supported, 4 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

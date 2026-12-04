# Question 15

## Situation

A team using Claude Code needs safe repository file editing and a proprietary release-approval operation that calls its internal deployment API.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Use Claude Code's built-in file-editing tools for repository changes with permission rules controlling which edits run without prompting the developer, and implement release approval as a narrowly scoped custom tool or MCP server that calls the internal API with the required inputs and a defined input schema.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- API
- input schema

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- built-in file-editing tools
- permission rules
- custom tool
- MCP server

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use Claude Code's built-in file-editing tools for repository changes, with permission rules controlling which edits can run without prompting the developer. | `PRACTICAL_GUIDANCE` |
| Implement release approval as a narrowly scoped custom tool or MCP server that calls the internal API with the inputs the operation needs. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Extend Claude Code – Compare similar features](https://code.claude.com/docs/en/features-overview#compare-similar-features) (source: references)
- [Claude Code documentation: Give Claude custom tools – Create a custom tool](https://code.claude.com/docs/en/agent-sdk/custom-tools#create-a-custom-tool) (source: references)
- [Claude Code documentation: Connect Claude Code to tools via MCP](https://code.claude.com/docs/en/mcp) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

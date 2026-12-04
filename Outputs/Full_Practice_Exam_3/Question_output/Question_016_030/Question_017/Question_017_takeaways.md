# Question 17

## Situation

A platform team needs every developer's Claude Code sessions in one repository to use its internal deployment MCP server with personal tokens that are neither committed nor shared.

Verification: **SUPPORTED** (100/100)

## Solution

Add the server with project scope in a committed, shared repository-root .mcp.json, and reference each developer's personal token through environment variable expansion such as ${DEPLOY_TOKEN}.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- version control
- environment variable expansion

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- MCP servers
- project scope

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Add the server with project scope so its configuration is stored in a .mcp.json file at the repository root that is committed and shared with the team. | `DOCUMENTATION_BASED_PRACTICE` |
| Reference each developer's token in .mcp.json through environment variable expansion such as ${DEPLOY_TOKEN}, so each person supplies their own value. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Connect Claude Code to tools via MCP – Project scope](https://code.claude.com/docs/en/mcp#project-scope) (source: references)
- [Claude Code documentation: Connect Claude Code to tools via MCP – Environment variable expansion in .mcp.json](https://code.claude.com/docs/en/mcp#environment-variable-expansion-in-mcp-json) (source: references)
- [Claude Code documentation: Connect Claude Code to tools via MCP – Local scope](<https://code.claude.com/docs/en/mcp#local-scope>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

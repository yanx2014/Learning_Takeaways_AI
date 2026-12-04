# Question 37

## Situation

A shared ticketing MCP server configuration needs per-developer bearer tokens and different staging and production URLs, while pasted tokens were blocked by the repository's secret scanner.

Verification: **SUPPORTED** (100/100)

## Solution

Use ${TICKETS_TOKEN} in the Authorization header and ${TICKETS_URL:-https://tickets.example.com}/mcp as the url in the committed .mcp.json, with each developer setting both variables locally for their credentials and staging or production URL.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- environment variables
- Authorization header
- bearer token
- secret scanner
- ${VAR}
- ${VAR:-default}

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- MCP server

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use ${TICKETS_TOKEN} in the Authorization header and ${TICKETS_URL:-https://tickets.example.com}/mcp as the url, with each developer setting both variables. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Connect Claude Code to tools via MCP – Environment variable expansion in .mcp.json](https://code.claude.com/docs/en/mcp#environment-variable-expansion-in-mcp-json) (source: references)
- [Claude Code documentation: Connect Claude Code to tools via MCP – Project scope](https://code.claude.com/docs/en/mcp#project-scope) (source: references)
- [Claude Code documentation: Connect Claude Code to tools via MCP – Credential variables that read as empty](https://code.claude.com/docs/en/mcp#credential-variables-that-read-as-empty) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (95/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

# Question 44

## Situation

A developer needs to verify that a local MCP server lists engineering document resources and a document-conversion tool correctly and handles bad inputs before connecting team Claude clients.

Verification: **SUPPORTED** (100/100)

## Solution

Run the server over the stdio transport and connect the MCP Inspector, then list resources and tools and call the conversion tool with valid and invalid inputs.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- stdio transport
- input validation

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- MCP server
- resources
- tools
- MCP Inspector

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Run the server over the stdio transport and connect the MCP Inspector, then list resources and tools and call the conversion tool with valid and invalid inputs. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Model Context Protocol: MCP Inspector – Quickstart](https://modelcontextprotocol.io/docs/tools/inspector#quickstart) (source: references)
- [Claude Code documentation: Connect Claude Code to tools via MCP – Option 3: Add a local stdio server](https://code.claude.com/docs/en/mcp#option-3-add-a-local-stdio-server) (source: references)
- [Model Context Protocol: Tools – Security considerations](https://modelcontextprotocol.io/specification/2025-11-25/server/tools#security-considerations) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (80/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

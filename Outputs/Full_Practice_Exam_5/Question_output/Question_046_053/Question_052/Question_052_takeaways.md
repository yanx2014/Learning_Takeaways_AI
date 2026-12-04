# Question 52

## Situation

Finance analysts who do not write code need Claude to read, compare, and summarize files in a shared folder on their laptops, using their existing app without a budget to build or host an application.

Verification: **SUPPORTED** (98/100)

## Solution

Configure the filesystem MCP server in Claude Desktop's config file, limit it to the shared folder, and have analysts work in the existing app and approve each action, with no application to build or host.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- JSON file

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- filesystem MCP server
- approve each action

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Configure the filesystem MCP server in Claude Desktop's config file, pointed at the folder, so analysts work in the app and approve each action. | `PRACTICAL_GUIDANCE` |
| Limit the server to the specific shared folder, keeping other files out of reach. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Model Context Protocol: Connect to local MCP servers – Installing the Filesystem Server](https://modelcontextprotocol.io/docs/develop/connect-local-servers#installing-the-filesystem-server) (source: references)
- [Model Context Protocol: Connect to local MCP servers – How Approval Works](https://modelcontextprotocol.io/docs/develop/connect-local-servers#how-approval-works) (source: references)
- [Claude Platform documentation: MCP connector – Limitations](https://platform.claude.com/docs/en/agents-and-tools/mcp-connector#limitations) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

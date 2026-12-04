# Question 15

## Situation

A Messages API backend needs Claude to access only two read-only tools on a remote MCP server running over Streamable HTTP behind OAuth, without the team implementing an MCP client.

Verification: **SUPPORTED** (100/100)

## Solution

Add the server to the request's mcp_servers with its HTTPS URL and an OAuth token the service obtains and refreshes, and use an mcp_toolset that defaults to disabled and enables only the two tools.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- HTTPS
- OAuth
- allowlist
- Streamable HTTP

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- Messages API
- MCP connector
- MCP client
- mcp_servers
- authorization_token
- mcp_toolset

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Add the server to the request's mcp_servers with its HTTPS URL and an OAuth token the service obtains and refreshes. | `DOCUMENTATION_BASED_PRACTICE` |
| Use an mcp_toolset that sets the default to disabled and enables only the two read-only tools. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: MCP connector – MCP server configuration](https://platform.claude.com/docs/en/agents-and-tools/mcp-connector#mcp-server-configuration) (source: references)
- [Claude Platform documentation: MCP connector – Allowlist: enable only specific tools](https://platform.claude.com/docs/en/agents-and-tools/mcp-connector#allowlist-enable-only-specific-tools) (source: references)
- [Claude Platform documentation: MCP connector – Limitations](https://platform.claude.com/docs/en/agents-and-tools/mcp-connector#limitations) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 3 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

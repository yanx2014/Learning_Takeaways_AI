# Question 11

## Situation

Claude Code sessions routed through an internal gateway start with much of the context window consumed by MCP tool definitions.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Set ENABLE_TOOL_SEARCH to true to restore on-demand loading of MCP tools through the gateway, which forwards tool_reference blocks unchanged, without changing the servers.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- proxies

Verification: **SUPPORTED** (90/100)

## Agentic Engineering Concepts

- context window
- tool definitions
- MCP servers
- tool search
- tool_reference blocks
- server instructions
- on-demand loading

Verification: **SUPPORTED** (90/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Set ENABLE_TOOL_SEARCH to true to restore on-demand loading of MCP tools through the gateway. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Connect Claude Code to tools via MCP – Configure tool search](https://code.claude.com/docs/en/mcp#configure-tool-search) (source: references)
- [Claude Code documentation: Connect Claude Code to tools via MCP – Scale with MCP tool search](https://code.claude.com/docs/en/mcp#scale-with-mcp-tool-search) (source: references)
- [Claude Code documentation: How the agent loop works – Keep context efficient](https://code.claude.com/docs/en/agent-sdk/agent-loop#keep-context-efficient) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

# Question 3

## Situation

An Agent SDK agent calls an MCP tool that returns full audit logs as plain text, but the result is replaced by a message naming a file path, raising concern about data loss while the agent needs each roughly 40,000-token log in full.

Verification: **SUPPORTED** (100/100)

## Solution

Nothing is lost because a successful text result over the token limit is saved to a file the agent can read; a 40,000-token log far exceeds the 50,000-character inline threshold, but the server can keep it inline by declaring anthropic/maxResultSizeChars in the tool's metadata up to 500,000 characters, which applies to text content independently of MAX_MCP_OUTPUT_TOKENS.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- plain text
- file path

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- Agent SDK
- MCP tool
- MCP output limits
- anthropic/maxResultSizeChars
- MAX_MCP_OUTPUT_TOKENS

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| No recommendations identified. | N/A |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: MCP in the SDK – Tool output exceeds maximum allowed tokens](https://code.claude.com/docs/en/agent-sdk/mcp#tool-output-exceeds-maximum-allowed-tokens) (source: references)
- [Claude Code documentation: Connect Claude Code to tools via MCP – MCP output limits and warnings](https://code.claude.com/docs/en/mcp#mcp-output-limits-and-warnings) (source: references)
- [Claude Code documentation: Connect Claude Code to tools via MCP – Raise the limit for a specific tool](https://code.claude.com/docs/en/mcp#raise-the-limit-for-a-specific-tool) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

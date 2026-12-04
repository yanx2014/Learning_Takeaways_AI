# Question 6

## Situation

An internal MCP server must expose a versioned policy catalog that client applications can list and read by URI as context, and a risk-scoring operation that takes case details and returns a computed score.

Verification: **SUPPORTED** (100/100)

## Solution

Expose each catalog version as a resource with its own URI that clients can list and read as context, and expose risk scoring as a tool with an inputSchema that describes the required case details.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- URI
- deterministic
- read-only access

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- MCP resources
- Tools

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Expose each catalog version as a resource with its own URI that clients can list and read as context | `DOCUMENTATION_BASED_PRACTICE` |
| expose risk scoring as a tool with an inputSchema that describes the required case details | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Model Context Protocol: Understanding MCP servers – Core server features](https://modelcontextprotocol.io/docs/learn/server-concepts#core-server-features) (source: references)
- [Model Context Protocol: Resources – User interaction model](https://modelcontextprotocol.io/specification/2025-11-25/server/resources#user-interaction-model) (source: references)
- [Model Context Protocol: Tools – Tool](https://modelcontextprotocol.io/specification/2025-11-25/server/tools#tool) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

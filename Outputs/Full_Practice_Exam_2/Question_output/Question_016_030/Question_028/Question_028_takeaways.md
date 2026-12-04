# Question 28

## Situation

A document platform needs a browsable, changing read-only catalog for Claude’s context and document updates confirmed individually by a person.

Verification: **SUPPORTED** (100/100)

## Solution

Expose each catalog document as a resource with a URI that clients can list and read, support resource subscriptions so clients learn when documents change during the day, and expose document updates as a tool with a clear input schema while relying on the host to show each update call to a person who can deny it before it runs.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- URI
- input schema
- polling

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- MCP server
- resources
- read-only context
- tool
- human in the loop
- resource subscriptions

Verification: **SUPPORTED** (95/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Expose each catalog document as a resource with a URI that clients can list and read, and support resource subscriptions so that clients learn when documents change during the day. | `PRACTICAL_GUIDANCE` |
| Expose document updates as a tool with a clear input schema, and rely on the host to show each update call to a person who can deny it. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Model Context Protocol: Understanding MCP servers – Core server features](https://modelcontextprotocol.io/docs/learn/server-concepts#core-server-features) (source: references)
- [Model Context Protocol: Resources – Subscriptions](https://modelcontextprotocol.io/specification/2025-11-25/server/resources#subscriptions) (source: references)
- [Model Context Protocol: Tools – User interaction model](https://modelcontextprotocol.io/specification/2025-11-25/server/tools#user-interaction-model) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (95/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

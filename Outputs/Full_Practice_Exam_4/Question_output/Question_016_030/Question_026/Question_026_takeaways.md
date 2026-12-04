# Question 26

## Situation

A central inventory service must serve Claude clients across offices over a network, authenticate users through the corporate identity provider, and work with standard HTTP infrastructure.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Deploy the server with the Streamable HTTP transport on a single MCP endpoint, protect it with the MCP OAuth authorization flow, and validate Origin headers.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- HTTP POST and GET
- OAuth-based flow
- DNS rebinding attacks

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- MCP
- MCP endpoint
- MCP OAuth authorization flow

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Deploy the server with the Streamable HTTP transport on a single MCP endpoint. | `DOCUMENTATION_BASED_PRACTICE` |
| Protect it with the MCP OAuth authorization flow. | `DOCUMENTATION_BASED_PRACTICE` |
| Validate Origin headers. | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Model Context Protocol: Transports – Streamable HTTP](https://modelcontextprotocol.io/specification/2025-11-25/basic/transports#streamable-http) (source: references)
- [Model Context Protocol: Authorization – Overview](https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization#overview) (source: references)
- [Model Context Protocol: Authorization – Authorization Server Discovery](https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization#authorization-server-discovery) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 2 supported, 4 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

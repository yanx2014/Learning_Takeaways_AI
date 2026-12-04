# Question 39

## Situation

A multi-tenant agent uses a shared long-lived service token with access to all accounts and forwards it to the downstream ledger API.

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Solution

Use OAuth to issue each employee short-lived tokens scoped to needed finance actions and bound to the MCP server as audience, stop passing client tokens through, and obtain server credentials for the ledger API.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- OAuth
- least privilege
- audience claim
- confused deputy problem

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- MCP authorization
- Token passthrough

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use OAuth to issue each employee short-lived tokens scoped to needed finance actions and bound to the MCP server as audience, and stop passing tokens through. | `DOCUMENTATION_BASED_PRACTICE` |
| Request scopes with least privilege. | `DOCUMENTATION_GUIDANCE` |
| Verify that tokens were issued for the server using the audience claim. | `PRACTICAL_GUIDANCE` |
| Obtain server credentials for the ledger API. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Model Context Protocol: Authorization – Access Token Privilege Restriction](https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization#access-token-privilege-restriction) (source: references)
- [Model Context Protocol: Authorization – Token Theft](https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization#token-theft) (source: references)
- [Model Context Protocol: Authorization – Scope Selection Strategy](https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization#scope-selection-strategy) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 3 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

# Question 27

## Situation

A design platform's MCP server needs a template choice, project title, and sometimes a third-party asset service API key while create_project is running, but Claude knows none of them when calling the tool.

Verification: **UNSUPPORTED** (70/100)

## Solution

Use form mode elicitation with a requested schema for the template choice and project title while the tool is running, and use URL mode elicitation to send the user to a secure HTTPS page to enter the API key for storage bound to their identity.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- API key
- schema
- HTTPS

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- MCP server
- create_project
- form mode elicitation
- URL mode elicitation
- model context
- MCP client

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use form mode elicitation with a requested schema to ask the user for the template choice and the project title while the tool is running. | `DOCUMENTATION_GUIDANCE` |
| Use URL mode elicitation to send the user to a secure HTTPS page where they enter the API key, which the server then stores bound to their identity. | `DOCUMENTATION_GUIDANCE` |
| Servers must not use form mode for sensitive information such as passwords, API keys, or access tokens, and must use URL mode instead. | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Model Context Protocol: Elicitation – User Interaction Model](https://modelcontextprotocol.io/specification/2025-11-25/client/elicitation#user-interaction-model) (source: references)
- [Model Context Protocol: Elicitation – URL Mode Elicitation for Sensitive Data](https://modelcontextprotocol.io/specification/2025-11-25/client/elicitation#url-mode-elicitation-for-sensitive-data) (source: references)
- [Model Context Protocol: Elicitation – Form Mode Security](https://modelcontextprotocol.io/specification/2025-11-25/client/elicitation#form-mode-security) (source: references)


## Overall Verification

**FAIL** (70/100): Fields: 3 supported, 2 needing review, 1 unsupported/quotation-not-found; verification status: FAIL; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

# Question 22

## Situation

A library agent needs repeated model-driven catalog and reservation actions that retain state without a custom execution harness.

Verification: **SUPPORTED** (100/100)

## Solution

Define custom tools with a name, description, input schema, and handler, register them through an in-process MCP server, and let the Claude Agent SDK harness manage repeated execution, tool dispatch, permissions, and sessions while handlers provide catalog and reservation logic.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- input schema
- handler
- state

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- agent loop
- tool dispatch
- permissions
- sessions
- in-process MCP server

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Register tools through the SDK and let its built-in harness manage repeated execution, tool dispatch, and conversation state. | `DOCUMENTATION_BASED_PRACTICE` |
| Add custom infrastructure only for a demonstrated need. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Code documentation: Agent SDK overview – Capabilities](https://code.claude.com/docs/en/agent-sdk/overview#capabilities) (source: references)
- [Claude Code documentation: Give Claude custom tools – Create a custom tool](https://code.claude.com/docs/en/agent-sdk/custom-tools#create-a-custom-tool) (source: references)
- [Claude Code documentation: Work with sessions – Automatic session management](https://code.claude.com/docs/en/agent-sdk/sessions#automatic-session-management) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

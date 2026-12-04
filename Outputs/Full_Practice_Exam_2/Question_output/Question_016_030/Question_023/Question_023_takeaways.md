# Question 23

## Situation

A public-sector assistant must look up permit status and tax balances using existing Python services in the same process, without permission prompts for approved calls.

Verification: **SUPPORTED** (100/100)

## Solution

Define each Python function with the @tool decorator, including a name, description, input schema, and async handler; wrap the tools in create_sdk_mcp_server, pass the server through mcp_servers, and list their full names, following mcp__ plus the server key and tool name, in allowed tools so approved in-process calls run without a permission prompt.

Verification: **NEEDS_HUMAN_REVIEW** (75/100)

## CS Concepts

- in-process
- input schema
- async handler
- validated arguments
- correctly typed input

Verification: **SUPPORTED** (90/100)

## Agentic Engineering Concepts

- custom tools
- @tool decorator
- create_sdk_mcp_server
- mcp_servers
- allowed tools
- permission prompt

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Define each function with the @tool decorator, wrap them in create_sdk_mcp_server, pass that server through mcp_servers, and list the tool names in allowed tools | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Give Claude custom tools – Create a custom tool](https://code.claude.com/docs/en/agent-sdk/custom-tools#create-a-custom-tool) (source: references)
- [Claude Code documentation: Give Claude custom tools – Call a custom tool](https://code.claude.com/docs/en/agent-sdk/custom-tools#call-a-custom-tool) (source: references)
- [Claude Code documentation: Give Claude custom tools – Quick reference](https://code.claude.com/docs/en/agent-sdk/custom-tools#quick-reference) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (75/100): Fields: 3 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

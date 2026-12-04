# Question 23

## Situation

A support agent with about seventy vaguely defined tools from several MCP servers consumes tens of thousands of tokens per request and often selects the wrong tool for customer, order, and shipment lookups.

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Solution

Give each tool a distinct, action-oriented name and a detailed description, and enable tool search with defer_loading so only relevant tools load.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Verification: **NEEDS_HUMAN_REVIEW** (0/100)

## Agentic Engineering Concepts

- MCP servers
- tool selection
- tool search
- defer_loading

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Replace generic names like lookup and lookup2 with names and descriptions that say what each tool does and when to use it. | `PRACTICAL_GUIDANCE` |
| Use tool search for about seventy tools consuming tens of thousands of tokens. | `ANTHROPIC_RECOMMENDATION` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Tool search tool – When to use tool search](https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool#when-to-use-tool-search) (source: references)
- [Claude Platform documentation: Tool search tool – Deferred tool loading](https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool#deferred-tool-loading) (source: references)
- [Anthropic Engineering: Writing effective tools for AI agents—using AI agents](https://www.anthropic.com/engineering/writing-tools-for-agents) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (0/100): Fields: 3 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

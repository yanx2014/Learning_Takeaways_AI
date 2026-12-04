# Question 41

## Situation

A support team routes summarization and translation through Claude tool calls, parses replies with a regex for an escalation decision, and faces growing latency.

Verification: **SUPPORTED** (100/100)

## Solution

Let Claude summarize and translate directly in its reply, as those tasks need no tool round trip, keep the refund tool for the billing update, and turn the escalation decision into a tool call or schema field, as parsing free text with a regex signals that the structure belongs in a schema.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- regex
- schema
- structured output
- side effects

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- tool call
- model call
- tool round trip

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Let Claude summarize and translate directly in its reply, as those tasks need no tool round trip, and keep the refund tool for the billing update. | `ANTHROPIC_RECOMMENDATION` |
| Turn the escalation decision into a tool call or schema field, as parsing free text with a regex signals that the structure belongs in a schema. | `ANTHROPIC_RECOMMENDATION` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: How tool use works – When to use tools (and when not to)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works#when-to-use-tools-and-when-not-to) (source: references)
- [Claude Platform documentation: How tool use works – The tool-use contract](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works#the-tool-use-contract) (source: references)
- [Claude Platform documentation: How tool use works – Choosing between approaches](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works#choosing-between-approaches) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (100/100): Fields: 6 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

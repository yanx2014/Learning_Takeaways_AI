# Question 10

## Situation

A travel assistant with ambiguously named and described flight and booking tools often calls the wrong tool or omits required arguments.

Verification: **SUPPORTED** (100/100)

## Solution

Rename the tools to search_flights and get_booking, and write descriptions of several sentences stating what each returns, when to use it, and what each parameter means.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- tool selection
- tool descriptions
- tool performance

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Rename the tools to search_flights and get_booking, and write descriptions of several sentences stating what each returns, when to use it, and what each parameter means. | `PRACTICAL_GUIDANCE` |
| Describe when not to use each tool. | `PRACTICAL_GUIDANCE` |
| Use distinct, action-oriented tool names. | `PRACTICAL_GUIDANCE` |
| Provide input examples for tools with format-sensitive inputs such as dates. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Define tools – Best practices for tool definitions](https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools#best-practices-for-tool-definitions) (source: references)
- [Claude Platform documentation: Troubleshooting tool use – Claude calls the wrong tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/troubleshooting-tool-use#claude-calls-the-wrong-tool) (source: references)
- [Claude Platform documentation: Claude API errors – Forced tool use not supported](https://platform.claude.com/docs/en/api/errors#forced-tool-use-not-supported) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

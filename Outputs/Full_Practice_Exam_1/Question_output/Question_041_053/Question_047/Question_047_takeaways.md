# Question 47

## Situation

A long-running research agent on Claude Sonnet 5 makes many tool calls, and a developer plans to count tokens after each call and insert remaining-token notes so Claude can pace its work before the context window fills.

Verification: **SUPPORTED** (100/100)

## Solution

Sonnet 5 already receives its total budget in the system prompt of every request and a remaining-capacity update after each tool call from the API, so the custom note is unnecessary.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- context window
- system prompt
- tokens

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- research agent
- tool calls
- context awareness
- task budgets

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Remove the custom counting step to save the tokens each note would add. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Context windows – Context awareness](https://platform.claude.com/docs/en/build-with-claude/context-windows#context-awareness) (source: references)
- [Claude Platform documentation: Context windows – How it works](https://platform.claude.com/docs/en/build-with-claude/context-windows#how-it-works) (source: references)
- [Claude Platform documentation: Context windows – Context window sizes by model](<https://platform.claude.com/docs/en/build-with-claude/context-windows#context-window-sizes-by-model>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (100/100): Fields: 6 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

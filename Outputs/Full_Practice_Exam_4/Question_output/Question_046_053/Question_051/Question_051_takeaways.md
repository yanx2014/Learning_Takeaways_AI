# Question 51

## Situation

A warehouse agent sometimes reordered items when it should only have checked stock, and its developer proposes trimming tool definitions to save tokens.

Verification: **SUPPORTED** (100/100)

## Solution

Explain that descriptions tell Claude when and how to use each tool, clarifying preconditions and distinctions that a recognizable warehouse-tool name alone may not convey.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- preconditions
- access rules

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- tool description
- selection criteria

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use at least three to four sentences covering what the tool does, when to use it and when not to, and its caveats. | `ANTHROPIC_RECOMMENDATION` |
| If token cost matters, tighten wording without removing the selection criteria, while the implementation still enforces access rules. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Define tools – Best practices for tool definitions](https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools#best-practices-for-tool-definitions) (source: references)
- [Anthropic Engineering: Writing effective tools for AI agents—using AI agents](https://www.anthropic.com/engineering/writing-tools-for-agents) (source: references)
- [Claude Platform documentation: Define tools – Providing tool use examples](<https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools#providing-tool-use-examples>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

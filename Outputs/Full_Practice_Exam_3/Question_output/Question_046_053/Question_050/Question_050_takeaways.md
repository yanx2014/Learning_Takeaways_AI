# Question 50

## Situation

An Agent SDK coding assistant handles file and shell tools less carefully after its coding standards are passed as a custom systemPrompt string.

Verification: **SUPPORTED** (100/100)

## Solution

Use the claude_code system prompt preset and add the coding standards in its append field, keeping the default guidance.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- claude_code system prompt preset
- append
- tool guidance
- safety instructions
- systemPrompt
- system prompt
- file and shell tools

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use the claude_code system prompt preset with append for a coding tool that needs product-specific rules such as coding standards. | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Modifying system prompts – Decide on a starting point](https://code.claude.com/docs/en/agent-sdk/modifying-system-prompts#decide-on-a-starting-point) (source: references)
- [Claude Code documentation: Modifying system prompts – Append to the claude_code preset](https://code.claude.com/docs/en/agent-sdk/modifying-system-prompts#append-to-the-claude_code-preset) (source: references)
- [Claude Code documentation: Modifying system prompts – Custom system prompts](https://code.claude.com/docs/en/agent-sdk/modifying-system-prompts#custom-system-prompts) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

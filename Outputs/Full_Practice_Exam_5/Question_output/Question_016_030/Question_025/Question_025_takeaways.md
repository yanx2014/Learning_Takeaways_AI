# Question 25

## Situation

A coding agent's relative file paths lead to edits in the wrong files after it changes directories, despite detailed prompt instructions.

Verification: **SUPPORTED** (100/100)

## Solution

Require absolute paths in file tools so the argument format prevents the mistake wherever the agent is working.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- relative file paths
- absolute paths
- current working directory

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- poka-yoke tools
- tool definitions
- prompt engineering

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Give tool definitions as much prompt engineering attention as the main prompt. | `ANTHROPIC_RECOMMENDATION` |
| Change tool arguments to make mistakes harder to make. | `ANTHROPIC_RECOMMENDATION` |
| Require absolute paths in file tools to prevent errors regardless of the current directory. | `ANTHROPIC_RECOMMENDATION` |

Verification: **SUPPORTED** (100/100)

## Links

- [Anthropic Engineering: Building effective agents – Appendix 2: Prompt engineering your tools](https://www.anthropic.com/engineering/building-effective-agents#appendix-2-prompt-engineering-your-tools) (source: references)
- [Anthropic Engineering: Writing effective tools for agents – Prompt-engineering your tool descriptions](<https://www.anthropic.com/engineering/writing-tools-for-agents#prompt-engineering-your-tool-descriptions>) (source: references)
- [Claude Platform documentation: Define tools – Best practices for tool definitions](<https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools#best-practices-for-tool-definitions>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (100/100): Fields: 6 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

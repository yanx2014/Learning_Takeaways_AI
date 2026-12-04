# Question 4

## Situation

Claude Code stops before completing multi-part requests whose completion depends on reading the conversation rather than checking files or exit codes.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Configure a Stop hook of type prompt that sends the hook input and the team's prompt to a Claude model, which returns structured JSON with a decision on whether to continue based on whether the conversation's request is complete.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- structured JSON

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- Stop hook
- prompt-based hooks
- hook input
- Agent hooks

Verification: **UNSUPPORTED** (70/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use a Stop hook of type prompt to judge whether a conversation's request is complete when the check requires only configuration. | `DOCUMENTATION_BASED_PRACTICE` |
| Consider Agent hooks when the check needs tool access. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Hooks reference – Prompt-based hooks](https://code.claude.com/docs/en/hooks#prompt-based-hooks) (source: references)
- [Claude Code documentation: Hooks reference – How prompt-based hooks work](https://code.claude.com/docs/en/hooks#how-prompt-based-hooks-work) (source: references)
- [Claude Code documentation: Hooks reference – Hook events](https://code.claude.com/docs/en/hooks#hook-events) (source: references)

## Overall Verification

**FAIL** (70/100): Fields: 3 supported, 1 needing review, 1 unsupported/quotation-not-found; verification status: FAIL; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

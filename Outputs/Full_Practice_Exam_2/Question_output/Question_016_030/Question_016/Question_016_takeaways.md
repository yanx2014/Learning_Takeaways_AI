# Question 16

## Situation

A Claude Code maintenance agent runs a guardrail hook on every tool call, delaying routine reads and searches while enforcement remains necessary for destructive shell commands and restricted records.

Verification: **SUPPORTED** (100/100)

## Solution

Target guardrail hooks at destructive operations and restricted-data access, and drop unnecessary checks from low-risk reads and searches while preserving the required enforcement boundaries in production.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- if condition
- code 2

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- guardrail hooks
- matcher patterns
- PreToolUse hook

Verification: **SUPPORTED** (95/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Target guardrail hooks at destructive operations and restricted-data access, and drop unnecessary checks from low-risk reads and searches while preserving the required enforcement boundaries in production. | `PRACTICAL_GUIDANCE` |
| Run a hook where its decision is needed to enforce a boundary. | `PRACTICAL_GUIDANCE` |
| Test the new scope against realistic tool calls to confirm it still catches what it must. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Code documentation: Hooks reference – Matcher patterns](https://code.claude.com/docs/en/hooks#matcher-patterns) (source: references)
- [Claude Code documentation: Hooks reference – Exit code 2 behavior per event](https://code.claude.com/docs/en/hooks#exit-code-2-behavior-per-event) (source: references)
- [Claude Code documentation: Configure permissions – Precedence among rules, hooks, and mods](https://code.claude.com/docs/en/permissions#precedence-among-rules-hooks-and-mods) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 3 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

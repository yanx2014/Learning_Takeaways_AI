# Question 2

## Situation

A customer data-export feature has only a two-line ticket, while earlier attempts went off course when unstated edge cases surfaced after the session's context had filled with exploration.

Verification: **SUPPORTED** (100/100)

## Solution

Ask Claude to interview the developer using AskUserQuestion about implementation, UI, edge cases, and tradeoffs, write a self-contained SPEC.md naming files, interfaces, scope exclusions, and an end-to-end verification step, then implement it in a fresh session with the spec as its reference.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- edge cases
- interfaces
- end-to-end verification

Verification: **SUPPORTED** (90/100)

## Agentic Engineering Concepts

- AskUserQuestion
- self-contained SPEC.md
- fresh session
- clean context

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| For larger features, have Claude interview you using AskUserQuestion about implementation, UI, edge cases, and tradeoffs, then write a complete spec to SPEC.md. | `DOCUMENTATION_GUIDANCE_AND_ANTHROPIC_RECOMMENDATION` |
| Make specs self-contained by naming the files and interfaces involved, stating what is out of scope, and ending with an end-to-end verification step. | `PRACTICAL_GUIDANCE` |
| Implement the spec in a fresh session so Claude has clean context focused on the work, with the spec as its reference. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Best practices for Claude Code – Let Claude interview you](https://code.claude.com/docs/en/best-practices#let-claude-interview-you) (source: references)
- [Claude Code documentation: Best practices for Claude Code – Manage context aggressively](https://code.claude.com/docs/en/best-practices#manage-context-aggressively) (source: references)
- [Claude Code documentation: Best practices for Claude Code – Avoid common failure patterns](https://code.claude.com/docs/en/best-practices#avoid-common-failure-patterns) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (90/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

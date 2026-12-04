# Question 22

## Situation

A coding agent implementing a forty-feature backlog across many sessions repeatedly re-reads code, while features marked done later fail end-to-end testing.

Verification: **SUPPORTED** (100/100)

## Solution

Have an initializer session create a progress log, a feature checklist, and a pointer to the startup script before feature work; have each later session read them first, mark a feature complete only after end-to-end verification passes, and update the progress log with completed and remaining work before a session ends.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- end-to-end verification

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- memory tool
- multisession pattern
- initializer session
- progress log
- feature checklist

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Have an initializer session create a progress log, a feature checklist, and a pointer to the startup script before feature work, and have each later session read them first. | `ANTHROPIC_RECOMMENDATION` |
| Work on one feature at a time and mark it complete only after end-to-end verification confirms it works. | `ANTHROPIC_RECOMMENDATION` |
| Before a session ends, update the progress log with what was completed and what remains. | `ANTHROPIC_RECOMMENDATION` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Memory tool – Multisession software development pattern](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool#multisession-software-development-pattern) (source: references)
- [Claude Platform documentation: Memory tool – How it works](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool#how-it-works) (source: references)
- [Anthropic Engineering: Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (100/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

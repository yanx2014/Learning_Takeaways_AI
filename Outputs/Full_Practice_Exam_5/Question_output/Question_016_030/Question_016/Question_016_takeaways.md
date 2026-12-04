# Question 16

## Situation

A PostToolUse hook formats files only some of the time, and debug mode shows nothing extra in the terminal.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Before rewriting the hook, read the debug log under ~/.claude/debug and check its Hooks lines for each run's matched tool, status, and duration.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- matcher
- timed out

Verification: **UNSUPPORTED** (70/100)

## Agentic Engineering Concepts

- PostToolUse hook
- debug log

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Before rewriting the hook, read the debug log under ~/.claude/debug and check its Hooks lines for each run's matched tool, status, and duration. | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Hooks reference – Debug hooks](https://code.claude.com/docs/en/hooks#debug-hooks) (source: references)
- [Claude Code documentation: Hooks reference – Hook events](<https://code.claude.com/docs/en/hooks#hook-events>) (source: references)
- [Claude Code documentation: Hooks reference – Configuration](<https://code.claude.com/docs/en/hooks#configuration>) (source: references)

## Overall Verification

**FAIL** (70/100): Fields: 3 supported, 2 needing review, 1 unsupported/quotation-not-found; verification status: FAIL; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

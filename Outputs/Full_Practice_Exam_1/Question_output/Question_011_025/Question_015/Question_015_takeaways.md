# Question 15

## Situation

A test suite prints about 10,000 mostly passing lines per run, consuming much of the context window and causing frequent compaction in long Claude Code sessions.

Verification: **SUPPORTED** (95/100)

## Solution

Set up a PreToolUse hook on Bash that wraps test commands and filters their output to failures and errors before Claude sees it, without changing the test command and while keeping context small.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- test suite
- filters test output

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- PreToolUse hook on Bash
- custom hooks
- sessions compact
- context window

Historical verification of previous classification: Verification: **UNSUPPORTED** (70/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Offload processing to hooks so data is preprocessed before Claude sees it. | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Manage costs effectively – Offload processing to hooks and skills](https://code.claude.com/docs/en/costs#offload-processing-to-hooks-and-skills) (source: references)
- [Claude Code documentation: Manage costs effectively – Reduce token usage](https://code.claude.com/docs/en/costs#reduce-token-usage) (source: references)
- [Claude Code documentation: Hooks reference – Hook events](https://code.claude.com/docs/en/hooks#hook-events) (source: references)


## Overall Verification

**FAIL** (70/100): Fields: 5 supported, 0 needing review, 1 unsupported/quotation-not-found; verification status: FAIL; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

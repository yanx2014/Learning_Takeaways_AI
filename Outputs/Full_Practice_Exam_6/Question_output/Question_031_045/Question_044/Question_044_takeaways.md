# Question 44

## Situation

A CI pipeline stops an overrunning non-interactive Claude Code run with SIGTERM, leaving the last turn unfinished and without a recorded result.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Send SIGINT or call the Agent SDK's interrupt() before stopping the process so Claude Code ends the turn in progress instead of abandoning it.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- SIGTERM
- SIGINT
- code 143
- Bash process tree

Verification: **SUPPORTED** (90/100)

## Agentic Engineering Concepts

- non-interactive mode
- Agent SDK's interrupt()
- SessionEnd hooks

Verification: **SUPPORTED** (90/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Send SIGINT, or call the Agent SDK's interrupt(), before stopping the process, so Claude Code ends the turn in progress instead of abandoning it | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Run Claude Code programmatically – Stop a run with SIGTERM](https://code.claude.com/docs/en/headless#stop-a-run-with-sigterm) (source: references)
- [Claude Code documentation: Run Claude Code programmatically – Basic usage](https://code.claude.com/docs/en/headless#basic-usage) (source: references)
- [Claude Code documentation: Best practices for Claude Code – Run non-interactive mode](https://code.claude.com/docs/en/best-practices#run-non-interactive-mode) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

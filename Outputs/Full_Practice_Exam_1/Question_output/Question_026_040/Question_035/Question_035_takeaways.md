# Question 35

## Situation

An unattended Claude Code release pipeline must perform approved read and edit operations without confirmation prompts and emit output parseable by a later stage.

Verification: **SUPPORTED** (100/100)

## Solution

Run Claude Code with -p, pre-approve only the required tools with allowedTools or settings, and capture --output-format json results.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- --output-format json
- structured JSON
- fixed shape

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- non-interactively
- --allowedTools
- permission rules

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Run Claude Code with -p, pre-approve only the required tools with allowedTools or settings, and capture --output-format json results. | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Run Claude Code programmatically – Auto-approve tools](https://code.claude.com/docs/en/headless#auto-approve-tools) (source: references)
- [Claude Code documentation: Run Claude Code programmatically – Get structured output](https://code.claude.com/docs/en/headless#get-structured-output) (source: references)
- [Claude Code documentation: Configure permissions – Permission rule syntax](https://code.claude.com/docs/en/permissions#permission-rule-syntax) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (100/100): Fields: 6 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

# Question 28

## Situation

A CI job without an attached terminal needs a machine-readable repository summary for a later pipeline step and must exit without waiting for input.

Verification: **SUPPORTED** (100/100)

## Solution

Run `claude -p "Summarize the repository" --output-format json` non-interactively to print one JSON object containing the result and session metadata, then exit for parsing by a later pipeline step.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- structured JSON
- session metadata

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- non-interactively

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| If output must conform to a specific schema, add --json-schema to the same invocation. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Run Claude Code programmatically – Basic usage](https://code.claude.com/docs/en/headless#basic-usage) (source: references)
- [Claude Code documentation: Run Claude Code programmatically – Get structured output](https://code.claude.com/docs/en/headless#get-structured-output) (source: references)
- [Claude Code documentation: Run Claude Code programmatically – Continue conversations](<https://code.claude.com/docs/en/headless#continue-conversations>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

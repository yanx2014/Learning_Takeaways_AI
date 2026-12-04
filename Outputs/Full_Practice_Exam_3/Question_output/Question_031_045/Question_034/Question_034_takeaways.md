# Question 34

## Situation

A developer spends several minutes describing code locations and retyping excerpts from a 2,000-line error log, leaving Claude with incomplete details.

Verification: **SUPPORTED** (100/100)

## Solution

Reference the relevant files with @ and pipe the full error log into Claude Code instead of retyping excerpts.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- error log

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- claude -p
- @

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Provide rich content instead of describing it. | `DOCUMENTATION_GUIDANCE_AND_ANTHROPIC_RECOMMENDATION` |
| Reference relevant files with @. | `PRACTICAL_GUIDANCE` |
| Pipe the full error log into Claude Code. | `PRACTICAL_GUIDANCE` |
| Paste images, give documentation URLs, and let Claude fetch context itself with its tools. | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Best practices for Claude Code – Provide rich content](https://code.claude.com/docs/en/best-practices#provide-rich-content) (source: references)
- [Claude Code documentation: Run Claude Code programmatically – Pipe data through Claude](https://code.claude.com/docs/en/headless#pipe-data-through-claude) (source: references)
- [Claude Code documentation: Common workflows – Fix bugs efficiently](<https://code.claude.com/docs/en/common-workflows#fix-bugs-efficiently>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

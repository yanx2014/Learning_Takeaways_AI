# Question 24

## Situation

A developer needs a consolidated risk summary from three independent, file-heavy reviews without filling the main conversation with their file contents.

Verification: **SUPPORTED** (100/100)

## Solution

Ask Claude to research the three folders in parallel using separate subagents, each in its own context, then synthesize their condensed findings into one consolidated risk summary while only the results return to the main conversation.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- subagents
- own context
- synthesize the findings

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Ask Claude to research the three folders in parallel using separate subagents, then to synthesize their condensed findings into one consolidated risk summary | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Create custom subagents – Run parallel research](https://code.claude.com/docs/en/sub-agents#run-parallel-research) (source: references)
- [Claude Code documentation: Create custom subagents – Isolate high-volume operations](https://code.claude.com/docs/en/sub-agents#isolate-high-volume-operations) (source: references)
- [Claude Code documentation: Extend Claude Code – Compare similar features](https://code.claude.com/docs/en/features-overview#compare-similar-features) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

# Question 26

## Situation

An engineer suspects adaptive thinking is misconfigured because simple lookups return no thinking block while complex requests do.

Verification: **SUPPORTED** (100/100)

## Solution

Explain that adaptive thinking lets Claude decide when and how much to think, so simple requests may be answered directly, and that effort shifts how much Claude thinks.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Verification: **NEEDS_HUMAN_REVIEW** (0/100)

## Agentic Engineering Concepts

- adaptive thinking
- thinking blocks
- effort parameter

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| If the team wants more thinking on hard requests, raise effort rather than forcing a thinking block onto every simple lookup. | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Building with thinking – How thinking works](https://platform.claude.com/docs/en/build-with-claude/thinking#how-thinking-works) (source: references)
- [Claude Platform documentation: Effort – How effort works](https://platform.claude.com/docs/en/build-with-claude/effort#how-effort-works) (source: references)
- [Claude Platform documentation: Prompting best practices – Leverage thinking & interleaved thinking capabilities](<https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#leverage-thinking-and-interleaved-thinking-capabilities>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (0/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

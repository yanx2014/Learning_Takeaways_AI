# Question 25

## Situation

A procurement agent overlooks earlier requirements as raw search results accumulate, despite available context space.

Verification: **SUPPORTED** (100/100)

## Solution

Summarize or prune older tool results while retaining active requirements, established conclusions, and outstanding procurement decisions.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Verification: **NEEDS_HUMAN_REVIEW** (0/100)

## Agentic Engineering Concepts

- Context editing
- Compaction

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Summarize or prune older tool results while retaining active requirements, established conclusions, and outstanding procurement decisions. | `PRACTICAL_GUIDANCE` |
| Preserve conclusions and open decisions explicitly. | `PRACTICAL_GUIDANCE` |
| Test the policy on complete procurement traces. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Context editing – Tool result clearing](https://platform.claude.com/docs/en/build-with-claude/context-editing#tool-result-clearing) (source: references)
- [Anthropic Engineering: Effective context engineering for AI agents – Context engineering for long-horizon tasks](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents#context-engineering-for-long-horizon-tasks) (source: references)
- [Claude Platform documentation: Compaction – Choose how to compact](https://platform.claude.com/docs/en/build-with-claude/compaction#choose-how-to-compact) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (0/100): Fields: 3 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

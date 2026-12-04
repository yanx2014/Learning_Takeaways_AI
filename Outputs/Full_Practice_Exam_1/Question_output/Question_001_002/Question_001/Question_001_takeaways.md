# Question 1

## Situation

After roughly 28 calls, a Claude engineering agent’s responses lose focus and overlook repair constraints set early in the task as raw search and test output piles up.

Verification: **SUPPORTED** (100/100)

## Solution

Apply tool-output pruning or compaction that preserves the current objective, repair constraints, and unresolved findings, including their supporting evidence, while reducing older material that no longer supports the investigation.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- current objective
- repair constraints
- unresolved findings
- structured note-taking
- subagents
- tool-output pruning
- compaction
- context windows
- tool result clearing

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Apply tool-output pruning or compaction while preserving the current objective, repair constraints, unresolved findings, and their supporting evidence, and reduce older material that no longer supports the investigation. | `PRACTICAL_GUIDANCE` |
| Use compaction, structured note-taking, and subagents. | `ANTHROPIC_RECOMMENDATION` |
| Ensure the summary explicitly keeps the repair constraints. | `ANTHROPIC_RECOMMENDATION` |
| Test the policy on traces where an early constraint matters late. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Compaction – Choose how to compact](https://platform.claude.com/docs/en/build-with-claude/compaction#choose-how-to-compact) (source: references)
- [Anthropic Engineering: Effective context engineering for AI agents – Context engineering for long-horizon tasks](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents#context-engineering-for-long-horizon-tasks) (source: references)
- [Claude Platform documentation: Context editing – Combining strategies](https://platform.claude.com/docs/en/build-with-claude/context-editing#combining-strategies) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

# Question 53

## Situation

A financial assistant invents figures in filing summaries used for client recommendations, and advisors need to verify every figure against the source.

Verification: **NEEDS_HUMAN_REVIEW** (80/100)

## Solution

Have Claude extract direct quotes from the filing before summarizing, enable citations so each figure links to its passage, and let Claude say when data is missing.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- citations

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- hallucinations
- extract direct quotes

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Ask Claude to extract word-for-word quotes first for long documents. | `ANTHROPIC_RECOMMENDATION` |
| Explicitly permit Claude to admit when information is missing. | `PRACTICAL_GUIDANCE` |
| Enable citations so each figure links to its passage. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Reduce hallucinations – Basic hallucination minimization strategies](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations#basic-hallucination-minimization-strategies) (source: references)
- [Claude Platform documentation: Citations – How citations work](https://platform.claude.com/docs/en/build-with-claude/citations#how-citations-work) (source: references)
- [Claude Platform documentation: Prompting best practices – Long context prompting](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#long-context-prompting) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (80/100): Fields: 3 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

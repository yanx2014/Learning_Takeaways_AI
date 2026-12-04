# Question 17

## Situation

After a document-analysis agent moved from Claude Sonnet 5.5 to Claude Opus 5.5 without changing request parameters, evaluations showed shorter analyses and fewer tool calls than expected, with no effort value set in any request.

Verification: **SUPPORTED** (100/100)

## Solution

Set output_config effort to high explicitly and re-run the evaluations, as Claude Opus 5.5 defaults to medium effort while Claude Sonnet 5.5 defaults to high.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- effort
- tool calls

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Set output_config effort to high explicitly and re-run the evaluations. | `PRACTICAL_GUIDANCE` |
| Then decide whether high is enough or whether xhigh is worth the extra tokens for this workload. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Effort – How effort works](https://platform.claude.com/docs/en/build-with-claude/effort#how-effort-works) (source: references)
- [Claude Platform documentation: Effort – Effort with tool use](https://platform.claude.com/docs/en/build-with-claude/effort#effort-with-tool-use) (source: references)
- [Claude Platform documentation: Effort – Recommended effort levels for Claude Opus 5.5](https://platform.claude.com/docs/en/build-with-claude/effort#recommended-effort-levels-for-claude-opus-5-5) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (100/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

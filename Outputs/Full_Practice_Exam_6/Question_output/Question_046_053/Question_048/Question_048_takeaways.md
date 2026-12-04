# Question 48

## Situation

A service migrating from Claude Sonnet 4.5 to Claude Sonnet 5.5 receives a 400 error on every request while product owners expect identical reasoning behavior, including thinking on each request.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Send thinking with type adaptive, drop budget_tokens, and control reasoning depth through output_config effort instead of a token budget; behavior can differ after migration because adaptive thinking lets Claude decide whether and how much to think, and at lower effort it may not think on easy inputs.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## CS Concepts

- 400 error

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- adaptive thinking
- reasoning depth
- thinking block
- thinking tokens

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Drop budget_tokens, set thinking to type adaptive, and control depth with output_config effort. | `DOCUMENTATION_GUIDANCE` |
| Set effort explicitly if a different level is needed after testing the workload. | `PRACTICAL_GUIDANCE` |
| Remove the interleaved-thinking beta header as part of the migration cleanup. | `PRACTICAL_GUIDANCE` |
| Product owners should expect reasoning behavior to differ after migration. | `PRACTICAL_GUIDANCE` |
| Applications should not assume every assistant turn starts with a thinking block. | `PRACTICAL_GUIDANCE` |
| Evaluate real traffic to confirm whether quality holds. | `PRACTICAL_GUIDANCE` |
| Review the usage of thinking tokens after the switch to see how often Claude reasons on the traffic. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Building with extended thinking – Migrating to adaptive thinking](https://platform.claude.com/docs/en/build-with-claude/extended-thinking#migrating-to-adaptive-thinking) (source: references)
- [Claude Platform documentation: Adaptive thinking – How Claude determines when to think](https://platform.claude.com/docs/en/build-with-claude/adaptive-thinking#how-claude-decides-when-to-think) (source: references)
- [Claude Platform documentation: Effort – Effort with thinking](https://platform.claude.com/docs/en/build-with-claude/effort#effort-with-thinking) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 1 supported, 4 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

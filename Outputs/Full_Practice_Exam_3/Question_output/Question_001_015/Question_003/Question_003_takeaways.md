# Question 3

## Situation

A support agent on Claude Sonnet handles routine tickets but some escalations require multi-step reasoning about conflicting policies.

Verification: **SUPPORTED** (100/100)

## Solution

Add the advisor tool with a higher-tier model so the Sonnet executor can consult it during hard escalations, then compare cost and escalation quality on the team's own evaluation set.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- advisor tool
- executor model
- higher-tier advisor
- tool calls
- multi-step reasoning

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Add a higher-tier advisor for a team already using Sonnet on complex work. | `ANTHROPIC_RECOMMENDATION` |
| Measure cost and escalation quality on the team's own evaluation set before rollout. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Advisor tool – When to use it](https://platform.claude.com/docs/en/agents-and-tools/tool-use/advisor-tool#when-to-use-it) (source: references)
- [Claude Platform documentation: Advisor tool – How it works](https://platform.claude.com/docs/en/agents-and-tools/tool-use/advisor-tool#how-it-works) (source: references)
- [Claude Platform documentation: Choosing the right model – Combine models](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model#combine-models) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

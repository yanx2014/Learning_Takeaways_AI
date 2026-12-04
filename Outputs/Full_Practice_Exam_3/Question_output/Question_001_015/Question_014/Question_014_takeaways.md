# Question 14

## Situation

Overnight batch jobs with unconfirmed owners still depend on an older Claude gateway that is being retired.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Use the gateway logs to inventory the remaining callers and their owners, publish a deprecation date with a migration path, and monitor traffic to the old endpoint until it reaches zero.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- gateway logs
- dependencies
- deprecation date
- system life cycle

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- None

Verification: **NEEDS_HUMAN_REVIEW** (0/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use the gateway logs to inventory the remaining callers and their owners. | `PRACTICAL_GUIDANCE` |
| Publish a deprecation date with a clear migration path. | `PRACTICAL_GUIDANCE` |
| Monitor traffic to the old endpoint until it reaches zero. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Model deprecations – Best practices](https://platform.claude.com/docs/en/about-claude/model-deprecations#best-practices) (source: references)
- [Claude Platform documentation: Model deprecations – Auditing model usage](https://platform.claude.com/docs/en/about-claude/model-deprecations#auditing-model-usage) (source: references)
- [Anthropic Engineering: Demystifying evals for AI agents – Capability vs. regression evals](<https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#capability-vs-regression-evals>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (0/100): Fields: 2 supported, 4 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

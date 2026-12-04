# Question 34

## Situation

An API parameter used at 64 request-construction sites in a Claude claims-review service will be removed in four months, and its replacement behaves differently in some edge cases while approved claim outcomes must not change unexpectedly.

Verification: **SUPPORTED** (100/100)

## Solution

Add regression checks for the affected behavior, then migrate call sites in manageable groups and validate each group against those checks.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- API deprecation
- regression checks
- edge cases

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- None

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Add regression checks for the affected behavior, then migrate call sites in manageable groups and validate each group against those checks. | `PRACTICAL_GUIDANCE` |
| Test applications against the new behavior well before the removal date. | `ANTHROPIC_RECOMMENDATION` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Model deprecations – API parameter deprecations](https://platform.claude.com/docs/en/about-claude/model-deprecations#api-parameter-deprecations) (source: references)
- [Claude Platform documentation: Model deprecations – Best practices](https://platform.claude.com/docs/en/about-claude/model-deprecations#best-practices) (source: references)
- [Anthropic Engineering: Demystifying evals for AI agents – Capability vs. regression evals](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#capability-vs-regression-evals) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (100/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

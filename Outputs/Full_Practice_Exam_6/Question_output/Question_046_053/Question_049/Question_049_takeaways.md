# Question 49

## Situation

A new prompt version for a Claude metadata service must roll out across three downstream systems, but staging checked only the service's schema, leaving consumer assumptions about field meaning untested.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Assess each downstream contract for changes in output structure and meaning, then coordinate any necessary compatibility work with the system owners before scheduling the shared rollout.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- schema
- downstream contract
- output structure
- field meaning
- permitted values
- compatibility work

Verification: **SUPPORTED** (90/100)

## Agentic Engineering Concepts

- prompt change
- regression evals

Verification: **SUPPORTED** (95/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Identify each downstream contract and assess how the new prompt affects structure, field meaning, permitted values, and behavior each system relies on. | `PRACTICAL_GUIDANCE` |
| Use regression evals that should pass at nearly 100 percent before changes ship. | `ANTHROPIC_RECOMMENDATION` |
| Coordinate with system owners on compatibility work and the release sequence before the shared rollout. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Anthropic Engineering: Demystifying evals for AI agents – Capability vs. regression evals](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#capability-vs-regression-evals) (source: references)
- [Claude Platform documentation: Define success criteria and build evaluations – Build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#build-evaluations) (source: references)
- [Claude Platform documentation: Define success criteria and build evaluations – Eval design principles](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#eval-design-principles) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 3 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

# Question 27

## Situation

The contract-summary feature has vague requirements that engineering cannot test before a release review in three weeks.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

On the 400 held-out contracts, at least 95% of summaries list each obligation in the reference, stay under 250 words, and return within 8 seconds at the 95th percentile.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- held-out test set
- obligation coverage
- percentile latency target
- repeatable test

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- prompt change

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Define success criteria that are specific, measurable, achievable, and relevant. | `ANTHROPIC_RECOMMENDATION` |
| Set explicit thresholds for obligation coverage, summary length, and percentile latency. | `PRACTICAL_GUIDANCE` |
| Use the 400 reference summaries for a repeatable test before the release review and after every prompt change. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Define success criteria and build evaluations – Define your success criteria](https://platform.claude.com/docs/en/test-and-evaluate/define-success#define-your-success-criteria) (source: references)
- [Claude Platform documentation: Define success criteria and build evaluations – Common success criteria](https://platform.claude.com/docs/en/test-and-evaluate/define-success#common-success-criteria) (source: references)
- [Claude Platform documentation: Define success criteria and build evaluations – Build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/define-success#build-evaluations) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 2 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

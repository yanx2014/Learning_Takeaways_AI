# Question 37

## Situation

Two contract-summary prompt revisions fix different sample-case failures, and reviewers disagree which to ship.

Verification: **SUPPORTED** (100/100)

## Solution

Run both revisions and the current prompt on a representative held-out set, score them against the predefined accuracy, completeness, and latency criteria, and ship the best performer.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- accuracy, completeness, and latency criteria
- held-out set
- baseline
- edge cases

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- None

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Run both revisions and the current prompt on a representative held-out set, score them against the predefined accuracy, completeness, and latency criteria, and ship the best performer. | `PRACTICAL_GUIDANCE` |
| Define measurable success criteria and evaluate against a set that mirrors the real task distribution, including edge cases. | `DOCUMENTATION_GUIDANCE_AND_ANTHROPIC_RECOMMENDATION` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Define success criteria and build evaluations – Define your success criteria](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#define-your-success-criteria) (source: references)
- [Claude Platform documentation: Define success criteria and build evaluations – Eval design principles](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#eval-design-principles) (source: references)
- [Claude Platform documentation: Define success criteria and build evaluations – Grade your evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#grade-your-evaluations) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

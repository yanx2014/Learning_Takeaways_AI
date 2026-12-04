# Question 6

## Situation

Release reviewers rejected an invoice-extraction service requirement as untestable.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Use a labeled set covering all twelve supplier layouts and a minimum field-level accuracy release gate, and enforce a 95th-percentile end-to-end latency limit measured at 30 requests per minute over a defined test window.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## CS Concepts

- labeled set
- release gate
- regressions
- field-level accuracy
- 95th-percentile end-to-end latency

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- None

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Build a labeled set covering all twelve supplier layouts, score each required field against its label, and set a minimum field-level accuracy that the service must meet before release. | `DOCUMENTATION_BASED_PRACTICE` |
| State a 95th-percentile end-to-end latency limit measured at 30 requests per minute over a defined test window, and fail the release when that measured limit is exceeded. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Define success criteria and build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/eval-tool) (source: explanation)
- [Claude Platform documentation: Reducing latency](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-latency) (source: explanation)
- [Claude Platform documentation: Define success criteria and build evaluations – Define your success criteria](<https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#define-your-success-criteria>) (source: references)
- [Claude Platform documentation: Reducing latency – How to measure latency](<https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-latency#how-to-measure-latency>) (source: references)
- [Claude Platform documentation: Define success criteria and build evaluations – Eval design principles](<https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#eval-design-principles>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 2 supported, 4 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

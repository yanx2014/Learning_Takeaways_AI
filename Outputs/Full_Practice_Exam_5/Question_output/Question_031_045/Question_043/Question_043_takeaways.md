# Question 43

## Situation

A report-writing assistant has a vague speed requirement, while reports take about thirty seconds to generate and users abandon the page if nothing appears within two seconds.

Verification: **SUPPORTED** (100/100)

## Solution

Set a time-to-first-token target of under two seconds using streaming responses so that text appears while the rest of the report is still generating, and a separate target for total completion time at a stated percentile, measuring both in production.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- total completion time
- percentile

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- streaming responses

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Set a time-to-first-token target of under two seconds, met by streaming responses so that text appears while the rest of the report is still generating. | `PRACTICAL_GUIDANCE` |
| Set a separate target for total completion time at a stated percentile, measured in production alongside the time-to-first-token target. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Reduce latency – How to measure latency](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-latency#how-to-measure-latency) (source: references)
- [Claude Platform documentation: Reduce latency – Stream responses](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-latency#3-leverage-streaming) (source: references)
- [Claude Platform documentation: Define success criteria and build evaluations – Define your success criteria](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#define-your-success-criteria) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

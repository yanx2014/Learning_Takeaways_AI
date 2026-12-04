# Question 16

## Situation

A bank's phone-based voice assistant specification mixes functional and infrastructure requirements.

Verification: **SUPPORTED** (100/100)

## Solution

Classify answering balance questions and handing off on request as functional requirements, and handling 300 concurrent calls as an infrastructure requirement that drives the rate-limit tier, capacity planning, and load testing before launch.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- functional requirements
- infrastructure requirements
- Concurrency
- rate-limit tier
- capacity planning
- load testing
- request and token throughput
- latency
- test cases
- monitoring

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- hand off to an agent on request
- conversation tests

Verification: **SUPPORTED** (90/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Translate 300 concurrent calls into requests and tokens per minute before launch. | `PRACTICAL_GUIDANCE` |
| Plan and load test concurrency as an infrastructure requirement, and give the operations team clear monitoring targets. | `PRACTICAL_GUIDANCE` |
| Turn the functional requirements into test cases for the correct account balance and a transfer whenever a caller asks for a person. | `PRACTICAL_GUIDANCE` |
| Keep functional requirements separate from infrastructure items, evaluate behavior with conversation tests, and address capacity and latency in the platform design. | `PRACTICAL_GUIDANCE` |
| Give each requirement an owner and a way to verify it before launch. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Define success criteria and build evaluations – Common success criteria](https://platform.claude.com/docs/en/test-and-evaluate/define-success#common-success-criteria) (source: references)
- [Claude Platform documentation: Rate limits – About rate limits](https://platform.claude.com/docs/en/api/rate-limits#about-rate-limits) (source: references)
- [Claude Platform documentation: Reduce latency – How to measure latency](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-latency#how-to-measure-latency) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (90/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

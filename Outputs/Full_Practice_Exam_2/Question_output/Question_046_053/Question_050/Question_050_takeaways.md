# Question 50

## Situation

A booking assistant has a broad brief to reserve appointments correctly and work reliably, while the team is splitting requirements between a functional specification and a service-level objective.

Verification: **SUPPORTED** (100/100)

## Solution

The functional specification must require each successful booking to return the provider, time, and a confirmation ID matching the record created in the scheduling system, and require the assistant to offer up to three of the nearest free slots for the same provider when a requested slot is taken rather than booking a different provider.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- functional specification
- service-level objective
- scenario tests
- system of record

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- None

Verification: **NEEDS_HUMAN_REVIEW** (0/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Write booking scenario tests for the assistant’s behavior when a requested slot is taken. | `PRACTICAL_GUIDANCE` |
| Verify successful bookings by comparing the response with the created record. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Define success criteria and build evaluations – Define your success criteria](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#define-your-success-criteria) (source: references)
- [Claude Platform documentation: Define success criteria and build evaluations – Common success criteria](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#common-success-criteria) (source: references)
- [Claude Platform documentation: Reducing latency – How to measure latency](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-latency#how-to-measure-latency) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (0/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

# Question 52

## Situation

A retail product assistant's vague suitability and responsiveness requirements prevent infrastructure sizing and acceptance test design.

Verification: **SUPPORTED** (100/100)

## Solution

Define the available customer inputs and catalog data and the format and number of recommendations per response, and quantify responsiveness with a latency target at a stated percentile and expected peak request volume during the seasonal period.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- latency target
- percentile
- peak request volume
- output format
- labeled evaluation set
- load testing
- acceptance tests

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- retrieval

Verification: **UNSUPPORTED** (25/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Define the customer inputs available, the catalog data the assistant can use, and the format and number of recommendations expected in each response. | `PRACTICAL_GUIDANCE` |
| Quantify responsiveness with a latency target at a stated percentile and the expected peak request volume during the seasonal period. | `PRACTICAL_GUIDANCE` |
| Make operational and task success metrics specific and measurable. | `ANTHROPIC_RECOMMENDATION` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Define success criteria and build evaluations – Define your success criteria](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#define-your-success-criteria) (source: explanation, references)
- [Claude Platform documentation: Define success criteria and build evaluations – Common success criteria](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#common-success-criteria) (source: references)
- [Claude Platform documentation: Choosing the right model – Establish key criteria](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model#establish-key-criteria) (source: references)

## Overall Verification

**FAIL** (25/100): Fields: 3 supported, 1 needing review, 1 unsupported/quotation-not-found; verification status: FAIL; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

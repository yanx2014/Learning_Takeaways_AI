# Question 42

## Situation

A support assistant must assign each incoming ticket one of six routing labels, while the service must continue accepting tickets if a cloud region fails.

Verification: **SUPPORTED** (100/100)

## Solution

Treat ticket labeling as a functional requirement with label-accuracy acceptance tests, and regional failover as an infrastructure availability requirement verified with uptime and failover tests.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- functional requirement
- acceptance tests
- accuracy
- infrastructure availability requirement
- uptime
- failover tests

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- prompt evaluations

Verification: **UNSUPPORTED** (35/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Treat ticket labeling as a functional requirement with label-accuracy acceptance tests, and regional failover as an infrastructure availability requirement verified with uptime and failover tests. | `PRACTICAL_GUIDANCE` |
| Check whether representative tickets receive the expected labels against a measurable target, such as accuracy on a labeled ticket set. | `PRACTICAL_GUIDANCE` |
| Keep task-specific metrics such as accuracy separate from operational metrics such as uptime so each team has a requirement it can own and a test it can run. | `DOCUMENTATION_GUIDANCE_AND_ANTHROPIC_RECOMMENDATION` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Define success criteria and build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests) (source: explanation)
- [Claude Platform documentation: Define success criteria and build evaluations – Define your success criteria](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#define-your-success-criteria) (source: references)
- [Claude Platform documentation: Define success criteria and build evaluations – Common success criteria](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#common-success-criteria) (source: references)
- [Claude Platform documentation: Claude on Vertex AI – Global, multi-region, and regional endpoints](https://platform.claude.com/docs/en/build-with-claude/claude-on-vertex-ai#global-multi-region-and-regional-endpoints) (source: references)

## Overall Verification

**FAIL** (35/100): Fields: 3 supported, 1 needing review, 1 unsupported/quotation-not-found; verification status: FAIL; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

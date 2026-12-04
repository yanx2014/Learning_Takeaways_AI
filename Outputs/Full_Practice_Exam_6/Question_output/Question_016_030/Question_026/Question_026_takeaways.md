# Question 26

## Situation

A signed-in customer convinced Claude to request a refund for another customer's order despite strict tool use.

Verification: **SUPPORTED** (100/100)

## Solution

Check in application code that the signed-in customer owns the order and is eligible for a refund under business rules before executing the refund, perform an authorization check on every object access, and return a clear error result when the check fails so Claude can explain the refusal to the customer.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- schema conformance
- broken object-level authorization
- authorization check

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- strict tool use

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Check in application code that the signed-in customer owns the order and is eligible for a refund under business rules before executing the refund. | `PRACTICAL_GUIDANCE` |
| Perform an authorization check on every object access. | `PRACTICAL_GUIDANCE` |
| Return a clear error result when the check fails so Claude can explain the refusal to the customer. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Strict tool use – Why strict tool use matters for agents](https://platform.claude.com/docs/en/agents-and-tools/tool-use/strict-tool-use#why-strict-tool-use-matters-for-agents) (source: references)
- [OWASP API Security Top 10: API1:2023 Broken Object Level Authorization](https://owasp.org/API-Security/editions/2023/en/0xa1-broken-object-level-authorization/) (source: references)
- [Claude Platform documentation: Handle tool calls – Handling errors with is_error](https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls#handling-errors-with-is-error) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 3 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

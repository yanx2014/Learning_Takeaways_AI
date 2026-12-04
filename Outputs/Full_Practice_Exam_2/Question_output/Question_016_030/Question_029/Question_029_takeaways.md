# Question 29

## Situation

A refund agent can issue refunds through a payments tool, but a few large refunds have caused losses and the team wants routine refunds automated without giving the agent unlimited authority.

Verification: **SUPPORTED** (100/100)

## Solution

Enforce a maximum amount and allowed fields inside the payments tool's executor so refunds above the routine limit are rejected before money moves, and route refunds above the threshold to a person through the SDK's approval callback so they run only after explicit human approval.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## CS Concepts

- maximum amount
- allowed fields

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- least-privilege principle
- approval callback
- explicit human approval

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Enforce a maximum amount and the allowed fields inside the payments tool's executor, so that any refund above the routine limit is rejected before money moves. | `PRACTICAL_GUIDANCE` |
| Route refunds above the threshold to a person through the SDK's approval callback, so they run only after explicit human approval. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Code documentation: Handle approvals and user input – Handle tool approval requests](https://code.claude.com/docs/en/agent-sdk/user-input#handle-tool-approval-requests) (source: references)
- [Claude Code documentation: Securely deploying AI agents – Least privilege](https://code.claude.com/docs/en/agent-sdk/secure-deployment#least-privilege) (source: references)
- [Claude Code documentation: Configure permissions – How permissions are evaluated](https://code.claude.com/docs/en/agent-sdk/permissions#how-permissions-are-evaluated) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 3 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

# Question 13

## Situation

A TypeScript deployment agent needs uninterrupted read-only investigation while each production rollout requires external approval from the release manager.

Verification: **SUPPORTED** (100/100)

## Solution

Pre-approve the read-only tools with allowedTools, and handle the deploy tool in a canUseTool callback that asks the release manager and allows the call only after approval.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- tests

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Agentic Engineering Concepts

- allowedTools
- canUseTool callback
- external approval
- permission controls

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Pre-approve the read-only tools with allowedTools, and handle the deploy tool in a canUseTool callback that asks the release manager and allows the call only after approval | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Configure permissions – Allow and deny rules](https://code.claude.com/docs/en/agent-sdk/permissions#allow-and-deny-rules) (source: references)
- [Claude Code documentation: Handle approvals and user input – Handle tool approval requests](https://code.claude.com/docs/en/agent-sdk/user-input#handle-tool-approval-requests) (source: references)
- [Claude Code documentation: Configure permissions – How permissions are evaluated](https://code.claude.com/docs/en/agent-sdk/permissions#how-permissions-are-evaluated) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

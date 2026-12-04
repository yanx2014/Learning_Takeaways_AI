# Question 42

## Situation

A procurement agent can compare supplier proposals and draft recommendations, but purchase orders require manager sign-off that can take hours without keeping a process open.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Give the agent only the tools needed to read proposals, draft recommendations, and request a purchase order, leaving contract-signing tools out of its configuration, and have a PreToolUse hook return defer for the purchase-order tool, record the pending call, and resume the session after the manager approves in the portal.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- PreToolUse hook
- non-interactive runs
- stop_reason tool_deferred

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Give the agent only the tools needed to read proposals, draft recommendations, and request a purchase order, leaving contract-signing tools out of its configuration. | `PRACTICAL_GUIDANCE` |
| Have a PreToolUse hook return defer for the purchase-order tool, record the pending call, and resume the session after the manager approves in the portal. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Hooks reference – Defer a tool call for later](https://code.claude.com/docs/en/hooks#defer-a-tool-call-for-later) (source: references)
- [Claude Code documentation: Intercept and control agent behavior with hooks – Outputs](https://code.claude.com/docs/en/agent-sdk/hooks#outputs) (source: references)
- [Claude Code documentation: Securely deploying AI agents – Least privilege](https://code.claude.com/docs/en/agent-sdk/secure-deployment#least-privilege) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 3 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

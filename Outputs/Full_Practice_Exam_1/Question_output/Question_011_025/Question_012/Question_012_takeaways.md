# Question 12

## Situation

A maintenance agent proposes server actions, but every executed action must target an approved host, occur inside the scheduling system's change window, and comply without relying on Claude's judgment.

Verification: **SUPPORTED** (100/100)

## Solution

Register a PreToolUse hook on the execution tool to check every call's target against the approved host list and the scheduling system's current window, returning a deny decision with a reason on failure.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- approved host list

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- PreToolUse hook
- permissionDecisionReason
- SDK's permission order
- deterministic gate
- deny permission decision

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Read the change window from the scheduling system at call time to use the current schedule. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **NEEDS_HUMAN_REVIEW** (82/100)

## Links

- [Claude Code documentation: Intercept and control agent behavior with hooks – Add context and block a tool](https://code.claude.com/docs/en/agent-sdk/hooks#add-context-and-block-a-tool) (source: references)
- [Claude Code documentation: Configure permissions – How permissions are evaluated](https://code.claude.com/docs/en/agent-sdk/permissions#how-permissions-are-evaluated) (source: references)
- [Anthropic Engineering: Building Effective AI Agents – Agents](<https://www.anthropic.com/engineering/building-effective-agents#agents>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (82/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

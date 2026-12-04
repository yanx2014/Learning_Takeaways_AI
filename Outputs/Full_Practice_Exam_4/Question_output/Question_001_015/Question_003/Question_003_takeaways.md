# Question 3

## Situation

An infrastructure team needs engineers to review a proposed Terraform network change before edits while continuing implementation in the same session without per-file prompts.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Start the query in plan mode, then after engineers approve the plan call setPermissionMode with acceptEdits so later file edits in the same session are approved without prompting.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Historical verification of previous classification: Verification: **UNSUPPORTED** (40/100)

## Agentic Engineering Concepts

- Claude Agent SDK
- plan mode
- setPermissionMode
- acceptEdits
- canUseTool callback
- permission mode

Verification: **SUPPORTED** (95/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use plan mode to let people approve Claude's proposed approach before anything is modified. | `ANTHROPIC_RECOMMENDATION` |
| Start restrictive and loosen permissions as trust builds, such as switching to acceptEdits after reviewing Claude's initial approach. | `DOCUMENTATION_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Code documentation: Configure permissions – Plan mode (plan)](https://code.claude.com/docs/en/agent-sdk/permissions#plan-mode-plan) (source: references)
- [Claude Code documentation: Configure permissions – Set permission mode](https://code.claude.com/docs/en/agent-sdk/permissions#set-permission-mode) (source: references)
- [Claude Code documentation: Configure permissions – Available modes](https://code.claude.com/docs/en/agent-sdk/permissions#available-modes) (source: references)


## Overall Verification

**FAIL** (40/100): Fields: 3 supported, 2 needing review, 1 unsupported/quotation-not-found; verification status: FAIL; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

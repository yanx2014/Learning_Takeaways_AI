# Question 3

## Situation

An infrastructure team needs to review a proposed Terraform network change before any file is edited, then continue in the same session without per-file approval prompts.

Verification: **NEEDS_HUMAN_REVIEW** (0/100)

## Solution

Start the query in plan mode so Claude explores and proposes changes without editing source files; after approval, switch the active session to `acceptEdits` with `setPermissionMode` (TypeScript) or `set_permission_mode` (Python), so later edits proceed without individual prompts while retaining session context.

Verification: **NEEDS_HUMAN_REVIEW** (0/100)

## CS Concepts

- Terraform
- session

Verification: **NEEDS_HUMAN_REVIEW** (0/100)

## Agentic Engineering Concepts

- Claude Agent SDK
- plan mode
- read-only tools
- canUseTool callback
- permission mode
- setPermissionMode
- acceptEdits
- set_permission_mode

Verification: **NEEDS_HUMAN_REVIEW** (0/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Not assessed. | N/A |

Verification: **NEEDS_HUMAN_REVIEW** (0/100)

## Links

- [Claude Code documentation: Configure permissions – Plan mode (plan)](https://code.claude.com/docs/en/agent-sdk/permissions#plan-mode-plan) (source: references)
- [Claude Code documentation: Configure permissions – Set permission mode](https://code.claude.com/docs/en/agent-sdk/permissions#set-permission-mode) (source: references)
- [Claude Code documentation: Configure permissions – Available modes](https://code.claude.com/docs/en/agent-sdk/permissions#available-modes) (source: references)

Verification: **NEEDS_HUMAN_REVIEW** (0/100)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (0/100): Fields: 0 supported, 6 needing review, 0 unsupported/quotation-not-found; verification status: NOT_EXECUTED; execution mode: NOT_EXECUTED.
Execution mode: **NOT_EXECUTED**

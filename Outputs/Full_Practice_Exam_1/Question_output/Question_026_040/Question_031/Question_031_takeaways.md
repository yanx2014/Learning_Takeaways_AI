# Question 31

## Situation

A support-ticket classifier needs only issue text, but the application sends each customer's full account history and keeps raw prompts and responses indefinitely in a broadly readable analytics workspace.

Verification: **SUPPORTED** (100/100)

## Solution

Send only the ticket's issue text with identifiers redacted, and keep any stored prompts and responses in a restricted workspace under a defined retention period.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- classification quality

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- raw prompts and responses
- restricted workspace
- defined retention period

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Send only the ticket's issue text instead of account histories. | `PRACTICAL_GUIDANCE` |
| Redact identifiers appearing in the ticket text. | `PRACTICAL_GUIDANCE` |
| Keep only what is technically necessary. | `ANTHROPIC_RECOMMENDATION` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: API and data retention – How Anthropic approaches data retention](https://platform.claude.com/docs/en/manage-claude/api-and-data-retention#how-anthropic-approaches-data-retention) (source: references)
- [Claude Code documentation: Securely deploying AI agents – Least privilege](https://code.claude.com/docs/en/agent-sdk/secure-deployment#least-privilege) (source: references)
- [Claude Platform documentation: Workspaces – Workspace roles and permissions](https://platform.claude.com/docs/en/manage-claude/workspaces#workspace-roles-and-permissions) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

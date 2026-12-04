# Question 23

## Situation

Contractors need sandbox-only API key access without access to production keys, limits, or members, while an administrator proposes making them organization admins.

Verification: **SUPPORTED** (100/100)

## Solution

Add the contractors only to the sandbox workspace with a developer-level workspace role, allowing them to create and manage API keys and use the API there without changing workspace settings or members or accessing production.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- API keys
- least privilege

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- None

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Add the contractors only to the sandbox workspace with a developer-level workspace role. | `PRACTICAL_GUIDANCE` |
| Monitor usage of the contractors' keys and remove access when the engagement ends. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Workspaces – Workspace roles and permissions](https://platform.claude.com/docs/en/manage-claude/workspaces#workspace-roles-and-permissions) (source: references)
- [Claude Platform documentation: Workspaces – Role inheritance](https://platform.claude.com/docs/en/manage-claude/workspaces#role-inheritance) (source: references)
- [Claude Help Center: API Key Best Practices – Monitor Usage and Logs Closely](https://support.claude.com/en/articles/9767949-api-key-best-practices-keeping-your-keys-safe-and-secure#h_100b859f2a) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

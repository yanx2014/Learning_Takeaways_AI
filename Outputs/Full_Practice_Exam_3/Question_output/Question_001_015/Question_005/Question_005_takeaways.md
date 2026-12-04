# Question 5

## Situation

A shared Claude API key across development, test, and production would prevent separate access and revocation boundaries.

Verification: **SUPPORTED** (100/100)

## Solution

Issue separate environment credentials and restrict workspace and secret access per environment so a leaked test credential cannot access production and its revocation leaves production workloads unaffected.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- credentials
- API keys
- secrets manager
- access controls

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- Workspaces

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use separate API keys for different purposes and environments. | `ANTHROPIC_RECOMMENDATION` |
| Restrict workspace and secret access per environment. | `PRACTICAL_GUIDANCE` |
| Let each workload read only its own credential. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Help Center: API Key Best Practices – Use separate keys for different purposes](https://support.claude.com/en/articles/9767949-api-key-best-practices-keeping-your-keys-safe-and-secure#h_84bf246403) (source: references)
- [Claude Platform documentation: Workspaces – How workspaces work](https://platform.claude.com/docs/en/manage-claude/workspaces#how-workspaces-work) (source: references)
- [Claude Platform documentation: Workspaces – Workspace roles and permissions](https://platform.claude.com/docs/en/manage-claude/workspaces#workspace-roles-and-permissions) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

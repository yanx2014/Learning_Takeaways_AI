# Question 35

## Situation

A maintenance agent deleting obsolete files from a shared production storage bucket risks removing active customer assets through a wrong interpretation.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Give the agent read-only access to produce a deletion plan, then delete only approved files through a narrowly scoped deletion tool.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- audit record

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- read-only access
- deletion plan
- narrowly scoped deletion tool
- human decision
- least-privilege principle

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Give the agent read-only access to produce a deletion plan, then delete only approved files through a narrowly scoped deletion tool. | `PRACTICAL_GUIDANCE` |
| Keep routine analysis automated and use a lightweight approval step for low-risk plans. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Securely deploying AI agents – Least privilege](https://code.claude.com/docs/en/agent-sdk/secure-deployment#least-privilege) (source: references)
- [Claude Code documentation: Configure permissions – Allow and deny rules](https://code.claude.com/docs/en/agent-sdk/permissions#allow-and-deny-rules) (source: references)
- [Claude Code documentation: Handle approvals and user input – Handle tool approval requests](https://code.claude.com/docs/en/agent-sdk/user-input#handle-tool-approval-requests) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 2 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

# Question 14

## Situation

An agent must retain useful supplier-page summaries despite hidden instructions to ignore its system prompt and pay a new account, while page content alone must never trigger payment through its finance tool.

Verification: **SUPPORTED** (95/100)

## Solution

Return fetched page content to Claude inside tool_result blocks that state the source URL, and gate the payment tool behind application code that checks the payee against an approved list and requires human approval before any payment runs.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- application code
- approved list

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- indirect prompt injection
- tool_result blocks
- human approval
- payment tool

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Deliver third-party content only inside tool_result blocks, never in system prompts or plain user text, and make its source explicit. | `ANTHROPIC_RECOMMENDATION` |
| Give consequential actions a control that does not depend on the model's judgment. | `PRACTICAL_GUIDANCE` |
| Check the payee against an approved list in code and require human approval before execution. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Mitigate jailbreaks and prompt injections – Indirect prompt injection](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks#indirect-prompt-injection) (source: references)
- [Claude Code documentation: Securely deploying AI agents – Least privilege](https://code.claude.com/docs/en/agent-sdk/secure-deployment#least-privilege) (source: references)
- [Claude Code documentation: Handle approvals and user input – Handle tool approval requests](https://code.claude.com/docs/en/agent-sdk/user-input#handle-tool-approval-requests) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

# Question 36

## Situation

A benefits application sends user-entered case details to Claude for recommendations that can automatically trigger payments, exposing both the model input and the payment workflow to risk.

Verification: **SUPPORTED** (95/100)

## Solution

Validate and sanitize incoming form fields, keep user-submitted case text separate from trusted instructions using labeled tags, and validate the structured recommendation against its schema and applicable benefit rules before it triggers the payment workflow.

Verification: **SUPPORTED** (95/100)

## CS Concepts

- structured recommendation
- schema
- field validation
- sanitize incoming form fields
- labeled tags
- Schema validation
- benefit-rule checks

Verification: **UNSUPPORTED** (25/100)

## Agentic Engineering Concepts

- untrusted input
- trusted instructions
- instructions meant to steer the model
- Deterministic validation between Claude and the workflow

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Validate and sanitize incoming form fields, and keep user-submitted case text clearly separated from trusted instructions, for example inside labeled tags | `PRACTICAL_GUIDANCE` |
| Validate the structured recommendation against its schema and the applicable benefit rules before anything triggers the payment workflow | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Links

- [Claude Platform documentation: Mitigate jailbreaks and prompt injections – Jailbreaks and direct prompt injection](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks#jailbreaks-and-direct-prompt-injection) (source: references)
- [Claude Platform documentation: Structured outputs – Invalid outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#invalid-outputs) (source: references)
- [Claude Code documentation: Securely deploying AI agents – Least privilege](https://code.claude.com/docs/en/agent-sdk/secure-deployment#least-privilege) (source: references)

## Overall Verification

**FAIL** (25/100): Fields: 2 supported, 2 needing review, 1 unsupported/quotation-not-found; verification status: FAIL; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

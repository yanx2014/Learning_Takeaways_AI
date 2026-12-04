# Question 9

## Situation

A Claude research assistant handles reports that may contain injected instructions, while unsafe behavior must remain restricted if any single safeguard fails.

Verification: **SUPPORTED** (100/100)

## Solution

Layer complementary safeguards across inputs, tool permissions, execution boundaries, and outputs so independent controls can still contain a single safeguard's failure.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- tool authorization
- execution restrictions

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- indirect prompt injection
- tool boundary
- output review

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Treat retrieved content as untrusted. | `ANTHROPIC_RECOMMENDATION` |
| Enforce boundaries outside the model. | `DOCUMENTATION_GUIDANCE` |
| Test what happens when each control fails. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Mitigate jailbreaks and prompt injections – Indirect prompt injection](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks#indirect-prompt-injection) (source: references)
- [Claude Code documentation: Securely deploying AI agents – Security boundaries](https://code.claude.com/docs/en/agent-sdk/secure-deployment#security-boundaries) (source: references)
- [Claude Platform documentation: Mitigate jailbreaks and prompt injections – Advanced: Chain safeguards](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks#advanced-chain-safeguards) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 3 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

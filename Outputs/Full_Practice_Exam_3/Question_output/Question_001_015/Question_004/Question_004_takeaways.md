# Question 4

## Situation

A travel agent built on the Claude Agent SDK reads untrusted hotel web pages and can change bookings through an internal API that needs an API key, while a page could hide text telling the agent to send stored credentials or traveler details to an outside address.

Verification: **SUPPORTED** (100/100)

## Solution

Route the agent's outbound requests through a proxy outside its security boundary that injects the API key, so the credential stays out of the agent's context, and have the proxy enforce an allowlist of permitted endpoints and log each request, so that data cannot be sent to destinations outside the approved list for the agent.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- internal API
- API key
- proxy
- allowlist of permitted endpoints
- audit trail

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- Claude Agent SDK
- untrusted content
- security boundary
- agent's context
- prompt-level defenses

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Route the agent's outbound requests through a proxy outside its security boundary that injects the API key, so the credential stays out of the agent's context | `ANTHROPIC_RECOMMENDATION` |
| Have the proxy enforce an allowlist of permitted endpoints and log each request, so that data cannot be sent to destinations outside the approved list for the agent | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Securely deploying AI agents – The proxy pattern](https://code.claude.com/docs/en/agent-sdk/secure-deployment#the-proxy-pattern) (source: references)
- [Claude Code documentation: Securely deploying AI agents – Security boundaries](https://code.claude.com/docs/en/agent-sdk/secure-deployment#security-boundaries) (source: references)
- [Claude Platform documentation: Mitigate jailbreaks and prompt injections – Indirect prompt injection](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks#indirect-prompt-injection) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (100/100): Fields: 6 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

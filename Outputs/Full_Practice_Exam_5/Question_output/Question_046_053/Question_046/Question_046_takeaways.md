# Question 46

## Situation

A public writing assistant with forum posting tools faces users who deliberately craft messages to make it produce harmful posts.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Pre-screen each user message before it reaches the main conversation with a lightweight model such as Haiku, constrained by structured outputs to a simple verdict, and treat any refusal as harmful.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- structured outputs

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- jailbreak attempts
- harmlessness screen
- safety classifiers
- forum tools

Verification: **NEEDS_HUMAN_REVIEW** (80/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| For deliberate jailbreak attempts, use a harmlessness screen that pre-screens user input with a lightweight model such as Claude Haiku before it reaches the main conversation. | `ANTHROPIC_RECOMMENDATION` |
| Constrain the screen with structured outputs to a simple classification that code can act on. | `PRACTICAL_GUIDANCE` |
| Treat a screening refusal as a harmful verdict. | `DOCUMENTATION_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Mitigate jailbreaks and prompt injections – Jailbreaks and direct prompt injection](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks#jailbreaks-and-direct-prompt-injection) (source: references)
- [Claude Platform documentation: Mitigate jailbreaks and prompt injections – Continuous monitoring](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks#continuous-monitoring) (source: references)
- [Claude Platform documentation: Mitigate jailbreaks and prompt injections – Advanced: Chain safeguards](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks#advanced-chain-safeguards) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (80/100): Fields: 2 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

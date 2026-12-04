# Question 7

## Situation

A Claude engineering assistant that reads partner API documentation from the web and proposes repository code changes introduces threats beyond existing web attacks and infrastructure failures.

Verification: **SUPPORTED** (100/100)

## Solution

Cover prompt injection, context-data leakage, jailbreak attempts, and unsafe generated output that evades the application's intended safety controls.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- threat model
- web attacks
- infrastructure failures
- data and execution boundaries

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Agentic Engineering Concepts

- prompt injection
- context-data leakage
- jailbreak attempts
- unsafe generated output
- direct attacks
- indirect prompt injection

Verification: **SUPPORTED** (95/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Cover prompt injection, context-data leakage, jailbreak attempts, and unsafe generated output that evades the application's intended safety controls. | `PRACTICAL_GUIDANCE` |
| Add these categories to the existing web and infrastructure threats rather than replace them. | `PRACTICAL_GUIDANCE` |
| Map each threat category to real data and execution boundaries. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Mitigate jailbreaks and prompt injections – Indirect prompt injection](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks#indirect-prompt-injection) (source: references)
- [Claude Platform documentation: Mitigate jailbreaks and prompt injections – Jailbreaks and direct prompt injection](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks#jailbreaks-and-direct-prompt-injection) (source: references)
- [OWASP Gen AI Security Project: LLM01:2025 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

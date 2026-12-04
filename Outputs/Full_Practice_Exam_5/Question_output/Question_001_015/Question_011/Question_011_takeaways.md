# Question 11

## Situation

Technician notes may contain badge numbers and door access codes that company policy prohibits sending to external model services and reports never need.

Verification: **SUPPORTED** (100/100)

## Solution

Define the outbound trust boundary, identify permitted content, and filter or redact prohibited identifiers before any request leaves the application.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## CS Concepts

- filtering or redaction
- sanitization
- data-minimization principle
- sensitive information disclosure

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- outbound trust boundary

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Define the outbound trust boundary, identify permitted content, and filter or redact prohibited identifiers before any request leaves the application. | `PRACTICAL_GUIDANCE` |
| Stop the request when it cannot meet the condition that the model service receives only permitted content. | `PRACTICAL_GUIDANCE` |
| If Claude does not need information to do the task, do not include it. | `ANTHROPIC_RECOMMENDATION` |
| Validate the path with representative identifier formats. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Reduce prompt leak – Strategies to reduce prompt leak](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-prompt-leak#strategies-to-reduce-prompt-leak) (source: references)
- [OWASP Gen AI Security Project: LLM02:2025 Sensitive Information Disclosure](https://genai.owasp.org/llmrisk/llm022025-sensitive-information-disclosure/) (source: references)
- [Claude Platform documentation: API and data retention – How Anthropic approaches data retention](<https://platform.claude.com/docs/en/manage-claude/api-and-data-retention#how-anthropic-approaches-data-retention>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 3 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

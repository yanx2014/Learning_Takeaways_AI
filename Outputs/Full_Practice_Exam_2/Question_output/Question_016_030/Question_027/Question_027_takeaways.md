# Question 27

## Situation

A Claude assistant assigns inconsistent categories to similar supplier reports despite an unchanged prompt template and model selection, while preprocessing sometimes truncates attachments and complete requests have never been captured.

Verification: **SUPPORTED** (100/100)

## Solution

Record complete request and response traces, including instructions, messages, parameters, and outputs, then compare successful and inconsistent runs to locate meaningful differences before changing the integration.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- preprocessing
- truncates attachments
- Systematic debugging
- request ID
- controlled test

Verification: **SUPPORTED** (90/100)

## Agentic Engineering Concepts

- request and response traces
- context
- model behavior

Verification: **SUPPORTED** (95/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Record complete request and response traces, including instructions, messages, parameters, and outputs, then compare successful and inconsistent runs to locate meaningful differences. | `PRACTICAL_GUIDANCE` |
| Log each response's request ID so specific requests can be referenced if support is needed. | `PRACTICAL_GUIDANCE` |
| Use the evidence to form a specific hypothesis and conduct a controlled test of the remedy. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Errors – Request ID](https://platform.claude.com/docs/en/api/errors#request-id) (source: references)
- [Anthropic Engineering: Demystifying evals for AI agents – How to think about non-determinism in evaluations for agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#how-to-think-about-non-determinism-in-evaluations-for-agents) (source: references)
- [Claude Platform documentation: Model deprecations – API parameter deprecations](https://platform.claude.com/docs/en/about-claude/model-deprecations#api-parameter-deprecations) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (90/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

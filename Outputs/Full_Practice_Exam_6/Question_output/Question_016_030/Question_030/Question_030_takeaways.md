# Question 30

## Situation

A change to a shared response handler could silently drop text or tool_use blocks across services as new block types are added.

Verification: **SUPPORTED** (95/100)

## Solution

Require Unit tests for each block type, including text, tool_use, the new type, and an unknown type handled without dropping others, plus an integration test of the full response flow.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- Unit tests
- integration test
- unknown block type
- response handler

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- None

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Require unit tests covering text, tool_use, and the new block type. | `PRACTICAL_GUIDANCE` |
| Handle unknown event types gracefully as new ones may be added. | `DOCUMENTATION_GUIDANCE_AND_ANTHROPIC_RECOMMENDATION` |
| Test an unknown block type to check that future additions do not break existing handling. | `DOCUMENTATION_BASED_PRACTICE` |
| Require an integration test of the full response flow before approving the shared change. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Streaming messages – Event types](https://platform.claude.com/docs/en/build-with-claude/streaming#event-types) (source: references)
- [Claude Platform documentation: Stop reasons and fallback – Always check stop_reason](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons#always-check-stop-reason) (source: references)
- [Anthropic Engineering: Demystifying evals for AI agents – Capability vs. regression evals](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#capability-vs-regression-evals) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

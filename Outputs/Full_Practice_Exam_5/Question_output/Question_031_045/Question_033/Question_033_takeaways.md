# Question 33

## Situation

A small application needs a fixed two-step process to extract invoice fields and check them against fixed business rules, while its developer is considering a full agent framework.

Verification: **SUPPORTED** (100/100)

## Solution

Call the Messages API directly to extract invoice fields with a defined output schema, then check fixed business rules in code, keeping the two-step sequence explicit and easy to debug.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- output schema
- business rules
- deterministic validation

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- persistent memory
- dynamic routing

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Call the Messages API directly for extraction with a defined output schema, then run the business-rule checks in code, keeping the two-step sequence explicit and easy to debug. | `PRACTICAL_GUIDANCE` |
| Find the simplest solution that works and add complexity only when needed. | `ANTHROPIC_RECOMMENDATION` |
| If the process later grows open-ended, add agentic pieces where they are justified. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Anthropic Engineering: Building Effective AI Agents – When (and when not) to use agents](https://www.anthropic.com/engineering/building-effective-agents#when-and-when-not-to-use-agents) (source: references)
- [Anthropic Engineering: Building Effective AI Agents – When and how to use frameworks](https://www.anthropic.com/engineering/building-effective-agents#when-and-how-to-use-frameworks) (source: references)
- [Claude Platform documentation: Structured outputs – How it works](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#how-it-works) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

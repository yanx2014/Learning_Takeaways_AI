# Question 36

## Situation

A Claude equipment assistant's initially valid JSON responses add prose and omit required fields after several follow-up turns, despite an unchanged system prompt and an end_turn stop_reason.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Recognize the format-drift failure, compare the full requests behind valid and invalid answers to inspect how instructions and conversation context evolve across turns, and apply appropriate context management plus output-contract validation before downstream use.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## CS Concepts

- JSON
- output-contract validation
- structured outputs
- schema

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- format-drift failure
- context management
- finite attention budget
- format instructions
- conflicting guidance

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Recognize the format-drift failure and inspect how instructions and conversation context evolve across turns. | `PRACTICAL_GUIDANCE` |
| Compare the full requests behind valid and invalid answers. | `PRACTICAL_GUIDANCE` |
| Restate the format near the end of the context, trim history, or use structured outputs to enforce the schema. | `PRACTICAL_GUIDANCE` |
| Validate the output before downstream use in any case. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Anthropic Engineering: Effective context engineering for AI agents – The anatomy of effective context](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents#the-anatomy-of-effective-context) (source: references)
- [Claude Platform documentation: Structured outputs – Why use structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#why-use-structured-outputs) (source: references)
- [Claude Platform documentation: Prompting best practices – Control the format of responses](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#control-the-format-of-responses) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 1 supported, 4 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

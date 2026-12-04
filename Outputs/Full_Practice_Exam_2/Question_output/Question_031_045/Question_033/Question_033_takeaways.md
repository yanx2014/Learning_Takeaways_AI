# Question 33

## Situation

A Claude translation assistant has inconsistent output quality and a 420-line system prompt containing duplicate terminology rules, conflicting tone requirements, and instructions for retired workflows.

Verification: **SUPPORTED** (100/100)

## Solution

Audit duplicates, conflicts, and obsolete guidance, rewrite the prompt into clear, current instructions without unnecessary repetition and with one consistent set of terminology and tone rules, then evaluate the revised prompt on representative translations.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- system prompt
- context as a finite attention budget

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Audit duplicate, conflicting, and obsolete guidance before further tuning, then rewrite the prompt into clear, current instructions that avoid unnecessary repetition. | `PRACTICAL_GUIDANCE` |
| Use clear, direct instructions in simple language at the right altitude. | `ANTHROPIC_RECOMMENDATION` |
| Leave one consistent set of terminology and tone rules in the rewritten prompt. | `PRACTICAL_GUIDANCE` |
| Evaluate the revised prompt on representative translations. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Prompting best practices – Be clear and direct](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#be-clear-and-direct) (source: references)
- [Anthropic Engineering: Effective context engineering for AI agents – The anatomy of effective context](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents#the-anatomy-of-effective-context) (source: references)
- [Claude Platform documentation: Define success criteria and build evaluations – Build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#build-evaluations) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

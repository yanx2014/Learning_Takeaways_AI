# Question 39

## Situation

A Claude learning platform categorizes learner questions and drafts tailored explanations, but teachers need to inspect the classification before drafting.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Use separate Claude calls for categorization and explanation, giving each stage focused instructions, a defined output contract, and its own acceptance checks, with the classification inspected before drafting.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- input and output contracts
- acceptance checks
- latency

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- prompt chaining

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use separate Claude calls for categorization and explanation, giving each stage focused instructions, a defined output contract, and its own acceptance checks. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Anthropic Engineering: Building effective agents – Workflow: Prompt chaining](https://www.anthropic.com/engineering/building-effective-agents#workflow-prompt-chaining) (source: references)
- [Claude Platform documentation: Prompting best practices – Chain complex prompts](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#chain-complex-prompts) (source: references)
- [Claude Platform documentation: Define success criteria and build evaluations – Build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#build-evaluations) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 3 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

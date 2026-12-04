# Question 10

## Situation

An incident-summary prompt names six required fields, but severity and impact formatting vary between outputs.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Add three to five example incidents with expected summaries in example tags showing the exact severity scale and expected impact length, then pass the existing evaluation set before release.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- output format

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- examples
- evaluation set
- example tags

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Add three to five example incidents with their expected summaries, wrapped in example tags, that show the exact severity scale and the expected length of the impact field. | `PRACTICAL_GUIDANCE` |
| Use relevant, diverse examples to improve accuracy and consistency. | `ANTHROPIC_RECOMMENDATION` |
| Run the revised prompt through the existing evaluation set to confirm that variation has dropped. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Prompting best practices – Use examples effectively](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#use-examples-effectively) (source: references)
- [Claude Platform documentation: Increase output consistency – Constrain with examples](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/increase-consistency#constrain-with-examples) (source: references)
- [Claude Platform documentation: Glossary – Temperature](<https://platform.claude.com/docs/en/about-claude/glossary#temperature>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 3 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

# Question 26

## Situation

Early zero-shot drafts vary in section order despite four reviewed input-output examples that define the required structure.

Verification: **SUPPORTED** (100/100)

## Solution

Include the reviewed input-output pairs in the prompt as multishot examples so Claude can follow the required inspection-summary structure when processing new notes.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- fixed headings
- section order

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- zero-shot
- multishot prompting
- example tags
- evaluate summaries

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Include the reviewed input-output pairs in the prompt as multishot examples. | `DOCUMENTATION_BASED_PRACTICE` |
| Use three to five relevant, diverse examples wrapped in example tags. | `ANTHROPIC_RECOMMENDATION` |
| Evaluate summaries on additional notes. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Prompting best practices – Use examples effectively](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#use-examples-effectively) (source: references)
- [Claude Platform documentation: Prompting best practices – Structure prompts with XML tags](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#structure-prompts-with-xml-tags) (source: references)
- [Claude Platform documentation: Define success criteria and build evaluations – Build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#build-evaluations) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

# Question 14

## Situation

A product-guide assistant using a system prompt written as nested markdown bullet lists still produces asterisks and bullet symbols in plain-text help replies despite an instruction not to use markdown.

Verification: **SUPPORTED** (100/100)

## Solution

Rewrite the system prompt in plain prose paragraphs and replace the markdown prohibition with a positive instruction requesting smoothly flowing prose paragraphs, without changing models.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- markdown
- XML

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- system prompt
- positive instruction
- formatting style of a prompt

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Replace prohibitions with positive instructions that describe the desired output, such as a request for smoothly flowing prose paragraphs. | `ANTHROPIC_RECOMMENDATION` |
| Rewrite the system prompt in plain prose paragraphs to match the desired response style. | `DOCUMENTATION_GUIDANCE` |
| Use XML format indicators, such as named tags for prose, to reinforce the target format. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Prompting best practices – Control the format of responses](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#control-the-format-of-responses) (source: references)
- [Claude Platform documentation: Prompting best practices – Migrating away from prefilled responses](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#migrating-away-from-prefilled-responses) (source: references)
- [Claude Platform documentation: Prompting best practices – Communication style and verbosity](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#communication-style-and-verbosity) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

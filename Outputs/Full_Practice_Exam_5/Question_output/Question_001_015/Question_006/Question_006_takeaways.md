# Question 6

## Situation

A reply-drafting prompt mixes instructions, example tickets and the actual ticket in plain paragraphs, causing example details to leak into replies and making parsing difficult.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Wrap examples in example tags inside an examples tag, place the actual ticket in an input tag and instructions in an instructions tag, and ask Claude to put the reply in a named tag such as reply so the parser extracts only that tag's content.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- XML format indicators
- XML tags
- parser

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- instructions
- context
- examples
- variable inputs

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use XML tags to separate instructions, context, examples, and variable inputs. | `ANTHROPIC_RECOMMENDATION` |
| Wrap examples in example tags inside an examples tag. | `DOCUMENTATION_GUIDANCE` |
| Put the actual ticket in its own input tag. | `DOCUMENTATION_BASED_PRACTICE` |
| Keep instructions in a separate instructions tag. | `DOCUMENTATION_BASED_PRACTICE` |
| Ask Claude to write the reply inside a named tag such as reply. | `ANTHROPIC_RECOMMENDATION` |
| Have the parser extract only the content of the reply tag. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Prompting best practices – Structure prompts with XML tags](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#structure-prompts-with-xml-tags) (source: references)
- [Claude Platform documentation: Prompting best practices – Use examples effectively](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#use-examples-effectively) (source: references)
- [Claude Platform documentation: Prompting best practices – Control the format of responses](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#control-the-format-of-responses) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

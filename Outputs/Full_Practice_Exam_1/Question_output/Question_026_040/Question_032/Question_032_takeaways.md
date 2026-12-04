# Question 32

## Situation

A support classifier maps customer messages to eight opaque internal label codes; common requests classify well, but rare categories are often confused because the codes do not convey what each label means.

Verification: **SUPPORTED** (98/100)

## Solution

Define each label in the prompt with what it covers and how to tell it apart from similar labels, and explain how the labels are used downstream.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- support classifier

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- prompt
- context
- examples

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Explain the task as precisely as possible and provide context on the team's norms. | `ANTHROPIC_RECOMMENDATION` |
| Define each label, including how it differs from similar labels. | `PRACTICAL_GUIDANCE` |
| Explain why the labels matter downstream. | `PRACTICAL_GUIDANCE` |
| Add examples later if definitions alone do not resolve the confusion. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Prompting best practices – Be clear and direct](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#be-clear-and-direct) (source: references)
- [Claude Platform documentation: Prompting best practices – Add context to improve performance](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#add-context-to-improve-performance) (source: references)
- [Claude Platform documentation: Prompting best practices – Use examples effectively](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#use-examples-effectively) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

# Question 32

## Situation

Conflicting rules cause Claude to omit explanations for failed checks or write long all-pass reports.

Verification: **SUPPORTED** (100/100)

## Solution

Rewrite the rules as one conditional instruction: a single line for each passed check, and a detailed explanation only for checks that failed, explaining why.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- conditional instruction

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- output and its constraints

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Be clear and direct and specific about the desired output and its constraints. | `ANTHROPIC_RECOMMENDATION` |
| Explain why the format matters so Claude can apply it consistently. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Prompting best practices – Be clear and direct](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#be-clear-and-direct) (source: references)
- [Claude Platform documentation: Prompting best practices – Add context to improve performance](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#add-context-to-improve-performance) (source: references)
- [Claude Platform documentation: Prompting best practices – Communication style and verbosity](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#communication-style-and-verbosity) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 3 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

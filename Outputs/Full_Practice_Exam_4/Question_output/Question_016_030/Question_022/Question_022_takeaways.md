# Question 22

## Situation

A Claude assistant accurately extracts maintenance actions from routine equipment notes but mishandles abbreviations and interrupted sentences.

Verification: **SUPPORTED** (100/100)

## Solution

Add the six unusual notes and their reviewed extractions alongside the three routine examples inside example tags, then re-run evaluations on both routine and unusual notes.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- extraction
- evaluations
- regressions

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- Few-shot demonstrations
- example tags
- edge cases

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Include both sides of each reviewed example. | `DOCUMENTATION_BASED_PRACTICE` |
| Use relevant and diverse examples covering edge cases, wrapped in example tags. | `ANTHROPIC_RECOMMENDATION` |
| Keep the routine examples alongside the new ones. | `DOCUMENTATION_BASED_PRACTICE` |
| Re-run evaluations on both routine and unusual notes. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Prompting best practices – Use examples effectively](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#use-examples-effectively) (source: references)
- [Claude Platform documentation: Define success criteria and build evaluations – Eval design principles](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#eval-design-principles) (source: references)
- [Claude Platform documentation: Prompting best practices – Structure prompts with XML tags](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#structure-prompts-with-xml-tags) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

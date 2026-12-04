# Question 6

## Situation

Users wait too long for streamed code edits to finish, while the service relies on prompt caching and the product manager is concerned about answer quality.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Fast mode runs the same model with no change to intelligence or capabilities, delivers up to 2.5 times faster output mainly through output tokens per second rather than time to first token, costs a multiplier on standard rates, and invalidates the prompt cache when switching between fast and standard speed.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- output tokens per second
- time to first token

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- prompt caching

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use one speed consistently for requests that share the cached system prompt. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Fast mode – How fast mode works](https://platform.claude.com/docs/en/build-with-claude/fast-mode#how-fast-mode-works) (source: references)
- [Claude Platform documentation: Fast mode – Pricing](https://platform.claude.com/docs/en/build-with-claude/fast-mode#pricing) (source: references)
- [Claude Platform documentation: Fast mode – Considerations](https://platform.claude.com/docs/en/build-with-claude/fast-mode#considerations) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 3 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

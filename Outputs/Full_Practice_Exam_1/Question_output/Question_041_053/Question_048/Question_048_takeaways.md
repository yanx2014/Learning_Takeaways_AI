# Question 48

## Situation

A legal assistant caches a 60,000-token case file in each conversation, but most follow-ups after lawyers’ 10-to-30-minute review intervals show cache misses and slow first tokens, while a classifier reuses its short system prompt several times a minute.

Verification: **SUPPORTED** (100/100)

## Solution

Use a 1-hour TTL on the case-file cache_control for the conversations, and keep the 5-minute cache for the classifier, which refreshes at no extra cost.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- TTL
- cache misses
- cache hits
- time to first token

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- None

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use the 1-hour cache for prompts used less often than every five minutes but more often than every hour. | `ANTHROPIC_RECOMMENDATION` |
| Keep prompts reused more often than every five minutes on the 5-minute cache. | `PRACTICAL_GUIDANCE` |
| Confirm the change using the response's cache_creation details. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Prompt caching – When to use the 1-hour cache](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#when-to-use-the-1-hour-cache) (source: references)
- [Claude Platform documentation: Prompt caching – 1-hour cache duration](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#1-hour-cache-duration) (source: references)
- [Claude Platform documentation: Prompt caching – Mixing different TTLs](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#mixing-different-ttls) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (90/100): Fields: 6 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

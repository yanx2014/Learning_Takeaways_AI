# Question 43

## Situation

A fraud-review service experiences slow first-request response starts after deployments and quiet periods despite caching its 40,000-token system prompt and tool definitions.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

At startup and at intervals within the cache TTL, send a request with max_tokens set to 0 and an explicit cache breakpoint on the last block shared with later requests in the system prompt and tool definitions.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- Cache pre-warming
- cache TTL
- cache-miss penalty

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- None

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| At startup and at intervals within the cache TTL, send a request with max_tokens set to 0 and an explicit cache breakpoint on the shared system prompt and tool definitions. | `DOCUMENTATION_BASED_PRACTICE` |
| Place the breakpoint on the last block shared with later requests, rather than on the placeholder user message. | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Prompt caching – How it works](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#how-it-works) (source: references)
- [Claude Platform documentation: Prompt caching – Limitations](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#limitations) (source: references)
- [Claude Platform documentation: Prompt caching – Typical usage pattern](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#typical-usage-pattern) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (75/100): Fields: 3 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

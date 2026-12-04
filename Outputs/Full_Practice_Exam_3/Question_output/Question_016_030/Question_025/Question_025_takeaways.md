# Question 25

## Situation

A claims service sees near-zero cache reads because a timestamp near the start of its repeated prompt changes on every request.

Verification: **SUPPORTED** (100/100)

## Solution

Move the timestamp and customer facts after the stable policy, tools, and rules so the reusable prefix stays byte-for-byte identical, place a cache breakpoint after the stable content, and confirm cache_read_input_tokens rises on repeated requests.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- Caching

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- cache breakpoint
- cache_read_input_tokens
- prompt prefix

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Move the timestamp and customer facts after the stable policy, tools, and rules, so that the reusable prefix stays byte-for-byte identical across requests. | `DOCUMENTATION_BASED_PRACTICE` |
| Place a cache breakpoint after the stable content, then confirm cache_read_input_tokens rises on repeated requests in the usage data. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Prompt caching – What invalidates the cache](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#what-invalidates-the-cache) (source: references)
- [Claude Platform documentation: Prompt caching – Structuring your prompt](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#structuring-your-prompt) (source: references)
- [Claude Platform documentation: Prompt caching – Tracking cache performance](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#tracking-cache-performance) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (100/100): Fields: 6 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

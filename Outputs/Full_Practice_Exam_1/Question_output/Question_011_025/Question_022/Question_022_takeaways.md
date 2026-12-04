# Question 22

## Situation

A nightly job analyzes 8,000 supplier documents against the same 30,000-token compliance policy, while the current synchronous requests place the policy after each document, results are required by the next morning, and Finance seeks the largest cost reduction without lowering quality.

Verification: **SUPPORTED** (100/100)

## Solution

Move the identical 30,000-token policy to the start of each request and mark it with a cache breakpoint so later requests read it from the cache, and submit the nightly documents through the Message Batches API, which bills at half the standard price for work that can finish asynchronously within the batch window.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- large asynchronous workloads
- batch window
- Prompt caching
- prompt prefix
- cache breakpoint

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- None

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Move the policy to the start of each request, keep its text identical, and mark it with a cache breakpoint so later requests read it from the cache | `PRACTICAL_GUIDANCE` |
| Submit the nightly documents through the Message Batches API, which bills at half the standard price for work that can finish asynchronously within the batch window | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Prompt caching – How prompt caching works](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#how-prompt-caching-works) (source: references)
- [Claude Platform documentation: Batch processing – Pricing](https://platform.claude.com/docs/en/build-with-claude/batch-processing#pricing) (source: references)
- [Claude Platform documentation: Batch processing – Using prompt caching with Message Batches](https://platform.claude.com/docs/en/build-with-claude/batch-processing#using-prompt-caching-with-message-batches) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (100/100): Fields: 6 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

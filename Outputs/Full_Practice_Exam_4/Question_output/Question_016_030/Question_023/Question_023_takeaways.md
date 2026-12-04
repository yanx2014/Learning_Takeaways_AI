# Question 23

## Situation

A publisher must extract catalog fields from 18,000 archived book descriptions independently every Sunday, with cost as the main concern and results needed by Monday morning.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Submit the catalog requests through the Message Batches API for asynchronous processing at batch pricing, handle each request's result or expiration, match results by custom_id, and resubmit expired or retryable failures.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- asynchronous processing
- custom_id

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- bulk extraction

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Submit the catalog requests through the Message Batches API for asynchronous processing at batch pricing, and handle each request's result or expiration. | `DOCUMENTATION_BASED_PRACTICE` |
| Match results by custom_id and resubmit any expired or retryable failures. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Batch processing – How the Message Batches API works](https://platform.claude.com/docs/en/build-with-claude/batch-processing#how-the-message-batches-api-works) (source: references)
- [Claude Platform documentation: Batch processing – Pricing](https://platform.claude.com/docs/en/build-with-claude/batch-processing#pricing) (source: references)
- [Claude Platform documentation: Batch processing – Retrieving batch results](https://platform.claude.com/docs/en/build-with-claude/batch-processing#retrieving-batch-results) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

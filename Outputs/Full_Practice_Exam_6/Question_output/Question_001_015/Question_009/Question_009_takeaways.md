# Question 9

## Situation

A nightly Message Batches job has errored and expired document-analysis requests, creating a need to match results to source documents and avoid reprocessing successful work.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Give each request a unique custom_id, store its link to the source document before submitting, and join results on that ID; check each result's type, store succeeded outputs, and build a new batch only from expired requests and errored ones caused by server errors.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- Message Batches
- custom_id
- result types
- server errors
- join results
- retry

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- None

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Check each result's type, store succeeded outputs, and build a new batch only from expired requests and errored ones caused by server errors. | `PRACTICAL_GUIDANCE` |
| Correct invalid requests before resubmitting them. | `PRACTICAL_GUIDANCE` |
| Give each request a unique, meaningful custom_id, store its link to the source document before submission, and join results on that ID. | `ANTHROPIC_RECOMMENDATION` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Batch processing – Retrieving batch results](https://platform.claude.com/docs/en/build-with-claude/batch-processing#retrieving-batch-results) (source: references)
- [Claude Platform documentation: Batch processing – Best practices for effective batching](https://platform.claude.com/docs/en/build-with-claude/batch-processing#best-practices-for-effective-batching) (source: references)
- [Claude Platform documentation: Batch processing – Prepare and create your batch](https://platform.claude.com/docs/en/build-with-claude/batch-processing#prepare-and-create-your-batch) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

# Question 39

## Situation

A team marked all 10,000 document reviews as lost when a canceled Message Batch entered processing_status canceling.

Verification: **SUPPORTED** (100/100)

## Solution

Poll until processing_status is ended, then read the results, as canceled batches can include results for requests that finished before cancellation.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- polling
- partial results

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- Message Batch
- request_counts

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use the same polling technique as for a normal batch to wait until cancellation is finalized. | `DOCUMENTATION_GUIDANCE` |
| Keep the succeeded results and resubmit only the canceled ones once the budget freeze lifts. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Batch processing – Canceling a Message Batch](https://platform.claude.com/docs/en/build-with-claude/batch-processing#canceling-a-message-batch) (source: references)
- [Claude Platform documentation: Batch processing – Tracking your batch](https://platform.claude.com/docs/en/build-with-claude/batch-processing#tracking-your-batch) (source: references)
- [Claude Platform documentation: Batch processing – Retrieving batch results](https://platform.claude.com/docs/en/build-with-claude/batch-processing#retrieving-batch-results) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

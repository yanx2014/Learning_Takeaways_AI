# Question 50

## Situation

A compliance team's quarterly Message Batch results were no longer retrievable when auditors requested them six weeks later, although the batches remained listed.

Verification: **SUPPORTED** (100/100)

## Solution

Retrieve each batch's results once processing ends and store them in the team's own storage for as long as audits require, because results are downloadable for 29 days after batch creation.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- Message Batch
- storage
- scheduled job

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- None

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Retrieve each batch's results once processing ends and keep them in the team's own storage for as long as audits require. | `PRACTICAL_GUIDANCE` |
| Use a scheduled job to fetch results as soon as each batch ends. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Batch processing – Batch limitations](https://platform.claude.com/docs/en/build-with-claude/batch-processing#batch-limitations) (source: references)
- [Claude Platform documentation: Batch processing – How the Message Batches API works](https://platform.claude.com/docs/en/build-with-claude/batch-processing#how-the-message-batches-api-works) (source: references)
- [Claude Platform documentation: Python SDK – Message batches](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/python#message-batches) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (100/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

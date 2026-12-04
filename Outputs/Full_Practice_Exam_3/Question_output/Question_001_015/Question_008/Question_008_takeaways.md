# Question 8

## Situation

A compliance service cannot send an entire 850-page policy manual with each customer case, and the pages that get through incur high token costs.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Split the manual into chapters, upload each chapter once through the Files API, and send only the chapters relevant to each case, staying within the per-request page limit.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- request payloads

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- None

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Split the manual into chapters, upload each chapter once through the Files API, and send only the chapters relevant to each case, staying within the per-request page limit. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: PDF support – Check PDF requirements](https://platform.claude.com/docs/en/build-with-claude/pdf-support#check-pdf-requirements) (source: references)
- [Claude Platform documentation: PDF support – Estimate your costs](https://platform.claude.com/docs/en/build-with-claude/pdf-support#estimate-your-costs) (source: references)
- [Claude Platform documentation: Files API – How the Files API works](https://platform.claude.com/docs/en/build-with-claude/files#how-the-files-api-works) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

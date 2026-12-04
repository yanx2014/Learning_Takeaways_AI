# Question 22

## Situation

A compliance service analyzes the same 180-page policy PDF against different customer cases about 3,000 times a day, but base64-encoding the full PDF in every request makes requests slow and expensive; the policy changes once a quarter.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Upload the PDF once through the Files API, reference its file_id in a document block placed first in each request, mark the block for caching, place the customer case after the cached document, and upload the new policy version and update the file_id when the policy changes.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- base64
- file_id

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- caching

Verification: **SUPPORTED** (95/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Upload the PDF once through the Files API, reference its file_id in a document block placed first in each request, and mark the block for caching. | `PRACTICAL_GUIDANCE` |
| Place the customer case after the cached document. | `PRACTICAL_GUIDANCE` |
| When the policy changes, upload the new version and update the file_id. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Files API – How the Files API works](https://platform.claude.com/docs/en/build-with-claude/files#how-the-files-api-works) (source: references)
- [Claude Platform documentation: PDF support – Use prompt caching](https://platform.claude.com/docs/en/build-with-claude/pdf-support#use-prompt-caching) (source: references)
- [Claude Platform documentation: Prompt caching – How prompt caching works](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#how-prompt-caching-works) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 3 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

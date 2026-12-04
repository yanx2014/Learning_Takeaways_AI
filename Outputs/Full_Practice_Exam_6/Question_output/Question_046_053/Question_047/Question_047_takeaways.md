# Question 47

## Situation

An analytics app's generated chart downloads succeed, but its uploaded spreadsheet downloads return a 400 error.

Verification: **SUPPORTED** (100/100)

## Solution

The Files API permits downloads only for files created by skills or the code execution tool, so uploaded spreadsheets return a 400 error and the app should keep the originals in its own storage at upload time for an audit copy.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- Files API
- metadata
- file retention settings

Verification: **UNSUPPORTED** (70/100)

## Agentic Engineering Concepts

- code execution tool
- skills

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Keep the originals of uploaded spreadsheets in the app's own storage at upload time for an audit copy. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Files API – Downloading a file](https://platform.claude.com/docs/en/build-with-claude/files#downloading-a-file) (source: references)
- [Claude Platform documentation: Files API – How the Files API works](https://platform.claude.com/docs/en/build-with-claude/files#how-the-files-api-works) (source: references)
- [Claude Platform documentation: Files API – Get file metadata](https://platform.claude.com/docs/en/build-with-claude/files#get-file-metadata) (source: references)

## Overall Verification

**FAIL** (70/100): Fields: 3 supported, 1 needing review, 1 unsupported/quotation-not-found; verification status: FAIL; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

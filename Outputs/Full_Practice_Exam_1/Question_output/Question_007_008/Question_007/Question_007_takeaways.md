# Question 7

## Situation

A contract-analysis service produces weaker-than-expected answers, and page references are often off by several pages for documents with roman-numeral front matter.

Verification: **SUPPORTED** (100/100)

## Solution

Place each PDF before the instructions and questions in the request content, and refer to pages by their logical page numbers as a PDF viewer shows them, rather than by the numbers printed in each document's footer.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Agentic Engineering Concepts

- long-context advice
- documents first, then the request
- prompt caching

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (78/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Place PDFs before text in your requests. | `ANTHROPIC_RECOMMENDATION` |
| Use logical page numbers, as a PDF viewer shows them, in prompts. | `ANTHROPIC_RECOMMENDATION` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: PDF support – Improve performance](https://platform.claude.com/docs/en/build-with-claude/pdf-support#improve-performance) (source: references)
- [Claude Platform documentation: PDF support – Optimize PDF processing](<https://platform.claude.com/docs/en/build-with-claude/pdf-support#optimize-pdf-processing>) (source: references)
- [Claude Platform documentation: PDF support – Process PDFs with Claude](<https://platform.claude.com/docs/en/build-with-claude/pdf-support#process-pdfs-with-claude>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (78/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

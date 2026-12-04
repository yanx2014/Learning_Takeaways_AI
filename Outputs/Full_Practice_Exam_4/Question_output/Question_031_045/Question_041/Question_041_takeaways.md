# Question 41

## Situation

A support assistant returns accurate answers from plain-text knowledge-base articles, but reviewers cannot trace each claim to its source URL.

Verification: **SUPPORTED** (98/100)

## Solution

Return each article from search_kb as a search_result block with its URL as source, a title, and text content, with citations enabled for each result.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- plain text
- URL
- array of text content

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Agentic Engineering Concepts

- search_kb
- tool results
- search_result
- retrieval-augmented applications
- citations
- search_result_location

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Return each article from search_kb as a search_result block with its URL as source, a title, and text content, with citations enabled for those results. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Search results – Method 1: Search results from tool calls](https://platform.claude.com/docs/en/build-with-claude/search-results#method-1-search-results-from-tool-calls) (source: references)
- [Claude Platform documentation: Search results – Citation control](https://platform.claude.com/docs/en/build-with-claude/search-results#citation-control) (source: references)
- [Claude Platform documentation: Search results – Claude's response with citations](https://platform.claude.com/docs/en/build-with-claude/search-results#claudes-response-with-citations) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

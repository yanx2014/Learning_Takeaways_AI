# Question 43

## Situation

A sales assistant needs cited current public competitor research and a discount-eligibility check against rules in a private database reachable only from the company's backend.

Verification: **SUPPORTED** (100/100)

## Solution

Enable the server-side web search tool for public research, which runs searches on Anthropic's side and returns results with citations to the source pages, and define a custom client tool that the backend runs against the private database for the eligibility check, returning the result as a tool_result.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- private database
- access checks

Verification: **SUPPORTED** (98/100)

## Agentic Engineering Concepts

- server-side web search tool
- custom client tool
- tool_result
- citations

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Enable the server-side web search tool for the public research. | `DOCUMENTATION_GUIDANCE` |
| Define a custom client tool for the eligibility check that the backend runs against the private database, returning the result as a tool_result. | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Web search tool – How web search works](https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool#how-web-search-works) (source: references)
- [Claude Platform documentation: Web search tool – Citations](https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool#citations) (source: references)
- [Claude Platform documentation: How tool use works – Where tools run](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works#where-tools-run) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (98/100): Fields: 6 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

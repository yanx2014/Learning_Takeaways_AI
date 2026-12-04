# Question 35

## Situation

A compliance research assistant must cite each claim about current regulations using only official regulator websites, but testing found citations to unacceptable blogs and news sites.

Verification: **SUPPORTED** (100/100)

## Solution

Use the server-side web search tool with allowed_domains set to the regulator sites so search results and citations in each answer come only from those official sources.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- domain filtering

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- server-side web search tool
- Citations

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use the server-side web search tool with allowed_domains set to the regulator sites so search results and citations come only from official sources. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Web search tool – Domain filtering](https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool#domain-filtering) (source: references)
- [Claude Platform documentation: Web search tool – Citations](https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool#citations) (source: references)
- [Claude Platform documentation: Web search tool – How web search works](<https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool#how-web-search-works>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

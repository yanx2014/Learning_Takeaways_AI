# Question 39

## Situation

A research agent’s frequent search and file-reading calls bring conversations close to the context limit, although Claude rarely needs processed tool results again and the team uses prompt caching.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Enable the clear_tool_uses_20250919 context-editing strategy with a trigger threshold and a clear_at_least value so each clearing frees enough tokens to justify the cache rewrite, using a small request change rather than custom trimming code.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- cached prefix
- cache rewrite
- server-side

Verification: **UNSUPPORTED** (35/100)

## Agentic Engineering Concepts

- context-editing
- clear_tool_uses_20250919
- tool results
- prompt caching

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Enable the clear_tool_uses_20250919 context-editing strategy with a trigger threshold and a clear_at_least value, so each clearing frees enough tokens to justify the cache rewrite. | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Context editing – Tool result clearing](https://platform.claude.com/docs/en/build-with-claude/context-editing#tool-result-clearing) (source: references)
- [Claude Platform documentation: Context editing – Context editing and prompt caching](https://platform.claude.com/docs/en/build-with-claude/context-editing#context-editing-and-prompt-caching) (source: references)
- [Claude Platform documentation: Context editing – Configuration options for tool result clearing](https://platform.claude.com/docs/en/build-with-claude/context-editing#configuration-options-for-tool-result-clearing) (source: references)

## Overall Verification

**FAIL** (35/100): Fields: 2 supported, 2 needing review, 1 unsupported/quotation-not-found; verification status: FAIL; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

# Question 12

## Situation

Long pages are saved truncated when the application executes a cut-off tool_use input from a max_tokens response.

Verification: **SUPPORTED** (100/100)

## Solution

Check stop_reason before running tools, treat a final tool_use block in a max_tokens response as incomplete, and retry the request with a higher max_tokens value before running the finished call.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- max_tokens
- stop_reason

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- tool_use
- save_page

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Check stop_reason on every response before running tools, and treat a final tool_use block in a max_tokens response as incomplete rather than executing it. | `ANTHROPIC_RECOMMENDATION` |
| Retry the request with a higher max_tokens value to get the full tool use, then run the complete call. | `DOCUMENTATION_GUIDANCE` |
| For tools with large inputs such as full pages, set max_tokens with enough headroom from the start to make truncation rare. | `PRACTICAL_GUIDANCE` |
| Stream the response when using large max_tokens values on long outputs. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Handling stop reasons – max_tokens](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons#max-tokens) (source: references)
- [Claude Platform documentation: Handling stop reasons – Always check stop_reason](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons#always-check-stop-reason) (source: references)
- [Claude Platform documentation: Handling stop reasons – Handling tool use workflows](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons#handling-tool-use-workflows) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

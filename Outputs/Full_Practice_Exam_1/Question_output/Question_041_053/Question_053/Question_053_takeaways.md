# Question 53

## Situation

Requests containing six strict tools and a JSON output schema fail with a complexity error after adding a new tool with eight optional parameters.

Verification: **SUPPORTED** (100/100)

## Solution

Optional parameters across all strict schemas share a limit of 24, so make defaultable parameters required and keep strict only on critical tools.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- JSON output schemas
- optional parameters
- Union types
- grammar's state space

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- strict tools
- strict tool counts

Verification: **SUPPORTED** (96/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Mark only critical tools as strict. | `DOCUMENTATION_GUIDANCE` |
| Make parameters required where a sensible default exists. | `DOCUMENTATION_GUIDANCE` |
| Flatten nested structures. | `DOCUMENTATION_GUIDANCE` |
| Split tools across requests. | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Structured outputs – Explicit limits](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#explicit-limits) (source: references)
- [Claude Platform documentation: Structured outputs – Tips for reducing schema complexity](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#tips-for-reducing-schema-complexity) (source: references)
- [Claude Platform documentation: Structured outputs – Strict tool use](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#strict-tool-use) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (96/100): Fields: 6 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

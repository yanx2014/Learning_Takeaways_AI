# Question 8

## Situation

Checking stock across 200 warehouses fills Claude's context with unneeded data and incurs a model round trip per call.

Verification: **SUPPORTED** (100/100)

## Solution

Enable programmatic tool calling by setting get_stock's allowed_callers to code execution, so Claude's code loops over warehouses and returns only those below the reorder threshold.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- filter
- aggregate

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Agentic Engineering Concepts

- programmatic tool calling
- allowed_callers
- model round trip
- fan-out

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use programmatic tool calling for fan-out across many items and large results that can be filtered. | `ANTHROPIC_RECOMMENDATION` |
| Set get_stock's allowed_callers to the code execution tool so Claude calls it from code. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Programmatic tool calling – How programmatic tool calling works](https://platform.claude.com/docs/en/agents-and-tools/tool-use/programmatic-tool-calling#how-programmatic-tool-calling-works) (source: references)
- [Claude Platform documentation: Programmatic tool calling – When to use programmatic calling](https://platform.claude.com/docs/en/agents-and-tools/tool-use/programmatic-tool-calling#when-to-use-programmatic-calling) (source: references)
- [Claude Platform documentation: Programmatic tool calling – The allowed_callers field](https://platform.claude.com/docs/en/agents-and-tools/tool-use/programmatic-tool-calling#the-allowed-callers-field) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 3 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

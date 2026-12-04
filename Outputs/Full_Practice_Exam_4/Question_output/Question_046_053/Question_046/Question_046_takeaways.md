# Question 46

## Situation

Pricing an order requires the customer's account tier from lookup_customer, so requesting both tools at once produces wrong order results.

Verification: **SUPPORTED** (100/100)

## Solution

Set disable_parallel_tool_use to true inside the tool_choice object so Claude calls at most one tool per response and sees each result first.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- tool_choice
- disable_parallel_tool_use
- Parallel tool use
- Sequencing dependent calls

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Set disable_parallel_tool_use to true inside the tool_choice object. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Parallel tool use – Disable parallel tool use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/parallel-tool-use#disable-parallel-tool-use) (source: references)
- [Claude Platform documentation: Parallel tool use – At most one tool call](https://platform.claude.com/docs/en/agents-and-tools/tool-use/parallel-tool-use#at-most-one-tool-call) (source: references)
- [Claude Platform documentation: Parallel tool use – Execution semantics](<https://platform.claude.com/docs/en/agents-and-tools/tool-use/parallel-tool-use#execution-semantics>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

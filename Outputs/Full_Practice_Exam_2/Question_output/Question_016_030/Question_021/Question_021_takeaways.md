# Question 21

## Situation

A compliance system must run three mandatory checks in a fixed order for each case, investigate case-specific evidence, secure human approval for the final decision, and show auditors that no case skipped the checks.

Verification: **SUPPORTED** (100/100)

## Solution

Implement the three mandatory checks and human approval step as deterministic workflow stages in code, ensuring each case passes through them in the same order and leaves an audit record, and let a bounded agent within the investigation stage choose evidence tools for each case from approved read-only tools within a turn budget.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- audit record

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- deterministic workflow stages
- bounded agent
- evidence tools
- approved read-only tools
- turn budget
- human approval step

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Implement the mandatory checks and the approval step as deterministic workflow stages in code, so that each case passes through them in the same order and leaves an audit record. | `PRACTICAL_GUIDANCE` |
| Use workflows for well-defined steps that need predictability. | `ANTHROPIC_RECOMMENDATION` |
| Inside the investigation stage, let a bounded agent choose which evidence tools to call for each case, limited to approved read-only tools and a turn budget. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Anthropic Engineering: Building Effective AI Agents – When (and when not) to use agents](https://www.anthropic.com/engineering/building-effective-agents#when-and-when-not-to-use-agents) (source: references)
- [Anthropic Engineering: Building Effective AI Agents – Combining and customizing these patterns](https://www.anthropic.com/engineering/building-effective-agents#combining-and-customizing-these-patterns) (source: references)
- [Claude Code documentation: How the agent loop works – Turns and budget](https://code.claude.com/docs/en/agent-sdk/agent-loop#turns-and-budget) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

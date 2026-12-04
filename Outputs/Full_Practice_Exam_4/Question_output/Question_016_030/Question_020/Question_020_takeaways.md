# Question 20

## Situation

Four specialist agents repeat tool calls, exhaust token budgets, and return conflicting figures that the coordinator publishes unchecked.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Strengthen the coordinator to enforce tool and token limits, validate handoff schemas and conflicting claims, and define explicit responsibilities and acceptance rules between specialists before releasing their combined brief.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- delegation
- tool and token limits
- task boundaries
- acceptance rules
- subagent depth
- token budgets
- handoff schemas
- concurrency
- spend

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Give each subagent an objective, an output format, guidance on tools and sources, and clear task boundaries. | `ANTHROPIC_RECOMMENDATION` |
| Enforce tool and token limits, validate each handoff's structure, and compare figures for the same period before anything is published. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Anthropic Engineering: How we built our multi-agent research system – Prompt engineering and evaluations for research agents](https://www.anthropic.com/engineering/multi-agent-research-system#prompt-engineering-and-evaluations-for-research-agents) (source: references)
- [Claude Code documentation: Subagents in the SDK – Cap subagent depth, concurrency, and spend](https://code.claude.com/docs/en/agent-sdk/subagents#cap-subagent-depth-concurrency-and-spend) (source: references)
- [Anthropic Engineering: How we built our multi-agent research system – Production reliability and engineering challenges](<https://www.anthropic.com/engineering/multi-agent-research-system#production-reliability-and-engineering-challenges>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 2 supported, 4 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

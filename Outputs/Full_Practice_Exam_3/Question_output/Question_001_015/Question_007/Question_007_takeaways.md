# Question 7

## Situation

A Claude Agent SDK release-coordination run scanning 60 microservices for dependency risks spawned dozens of subagents, including nested subagents, and cost several times the expected amount.

Verification: **SUPPORTED** (100/100)

## Solution

Set the subagent concurrency and depth limits through the env option, and set a spend cap for the whole query that also counts the subagents' costs, preserving parallel scans up to the concurrency limit.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- dependency risks
- environment variables

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- Claude Agent SDK
- subagents
- spend limit
- nesting depth
- concurrent subagents
- total spend
- concurrency limit
- query option
- API requests
- env option

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Set the subagent concurrency and depth limits through the env option. | `PRACTICAL_GUIDANCE` |
| Set a spend cap for the whole query that also counts the subagents' costs. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Subagents in the SDK – Cap subagent depth, concurrency, and spend](https://code.claude.com/docs/en/agent-sdk/subagents#cap-subagent-depth-concurrency-and-spend) (source: references)
- [Claude Code documentation: How the agent loop works – Turns and budget](https://code.claude.com/docs/en/agent-sdk/agent-loop#turns-and-budget) (source: references)
- [Claude Code documentation: Subagents in the SDK – Benefits of using subagents](https://code.claude.com/docs/en/agent-sdk/subagents#benefits-of-using-subagents) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (90/100): Fields: 6 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

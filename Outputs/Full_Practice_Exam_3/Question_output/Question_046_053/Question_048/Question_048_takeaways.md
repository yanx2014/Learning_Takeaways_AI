# Question 48

## Situation

Worker subagents produce contradictory sections and missing citations because each decides independently when its work is done.

Verification: **SUPPORTED** (100/100)

## Solution

The manager agent should define each subtask's explicit scope, expected output format, and completion criteria in its prompt, then check returned sections against each other and the citation rules before synthesis and send failing sections back with specific feedback.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- manager agent
- worker subagents
- subtasks
- evaluator-optimizer pattern

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Include scope, output format, and completion criteria in each delegation. | `DOCUMENTATION_BASED_PRACTICE` |
| Check returned sections for consistency and compliance with citation rules before synthesis. | `PRACTICAL_GUIDANCE` |
| Send a failing section back with specific feedback. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Subagents in the SDK – What subagents inherit](https://code.claude.com/docs/en/agent-sdk/subagents#what-subagents-inherit) (source: references)
- [Anthropic Engineering: Building Effective AI Agents – Workflow: Evaluator-optimizer](https://www.anthropic.com/engineering/building-effective-agents#workflow-evaluator-optimizer) (source: references)
- [Claude Code documentation: Subagents in the SDK – Cap subagent depth, concurrency, and spend](<https://code.claude.com/docs/en/agent-sdk/subagents#cap-subagent-depth-concurrency-and-spend>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

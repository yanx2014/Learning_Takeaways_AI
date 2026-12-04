# Question 8

## Situation

Independent vendor reviews mixed evidence and exhausted the context window before scoring finished.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Have a coordinator delegate each vendor to its own subagent with an isolated context, require each subagent to return rubric scores with cited evidence, and compare those scores against the 12-point security rubric to recommend one vendor.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- parallelization

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- coordinator
- subagent
- isolated context
- synthesis
- context window

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Delegate independent, well-scoped vendor reviews to separate subagents with isolated contexts. | `ANTHROPIC_RECOMMENDATION` |
| Require each subagent to return rubric scores with cited evidence. | `PRACTICAL_GUIDANCE` |
| Apply the same rubric to all four result sets and produce one recommendation. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (95/100)

## Links

- [Claude Platform documentation: Multiagent orchestration – What to delegate](https://platform.claude.com/docs/en/managed-agents/multiagent-orchestration#what-to-delegate) (source: explanation, references)
- [Anthropic Engineering: Building Effective AI Agents – Workflow: Parallelization](https://www.anthropic.com/engineering/building-effective-agents#workflow-parallelization) (source: explanation, references)
- [Anthropic Engineering: Building Effective AI Agents – Workflow: Orchestrator-workers](<https://www.anthropic.com/engineering/building-effective-agents#workflow-orchestrator-workers>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 3 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

# Question 46

## Situation

An eleven-stage loan-processing workflow has explicit transition rules, two mandatory underwriter approval points, and runs that can pause for days, while operators need to inspect each case's branches and resume interrupted runs from the last completed step.

Verification: **SUPPORTED** (100/100)

## Solution

Model the workflow as a state graph in a framework such as LangGraph, with explicit transitions, durable checkpoints, interrupts for underwriter approval, and Claude called only within the stages that need it.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## CS Concepts

- None

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- workflows
- autonomous agents
- interrupts for underwriter approval
- Claude called only within the stages that need it
- prompts and responses

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use workflows over autonomous agents when the process has fixed transitions and approval points. | `ANTHROPIC_RECOMMENDATION` |
| Keep Claude's calls inside a few well-defined nodes to keep the model's role visible and limited. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Anthropic Engineering: Building Effective AI Agents – When and how to use frameworks](https://www.anthropic.com/engineering/building-effective-agents#when-and-how-to-use-frameworks) (source: references)
- [Anthropic Engineering: Building Effective AI Agents – When (and when not) to use agents](https://www.anthropic.com/engineering/building-effective-agents#when-and-when-not-to-use-agents) (source: references)
- [Anthropic Engineering: Building Effective AI Agents – Combining and customizing these patterns](https://www.anthropic.com/engineering/building-effective-agents#combining-and-customizing-these-patterns) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 3 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

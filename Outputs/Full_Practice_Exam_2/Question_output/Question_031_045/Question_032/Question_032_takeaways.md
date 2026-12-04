# Question 32

## Situation

A bank must prove that its four account closure steps are never skipped or reordered, regardless of Claude's output.

Verification: **SUPPORTED** (100/100)

## Solution

Code the four steps as a fixed sequence with a programmatic gate between each one, call Claude only to draft the evidence summaries, and write each step's completion to the audit log as it happens.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- fixed sequence
- programmatic checks
- audit log

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- prompt chaining

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Code the four steps as a fixed sequence with a programmatic gate between each one, call Claude only to draft the evidence summaries, and write each step's completion to the audit log as it happens. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Anthropic Engineering: Building Effective AI Agents – Workflow: Prompt chaining](https://www.anthropic.com/engineering/building-effective-agents#workflow-prompt-chaining) (source: references)
- [Anthropic Engineering: Building Effective AI Agents – When (and when not) to use agents](https://www.anthropic.com/engineering/building-effective-agents#when-and-when-not-to-use-agents) (source: references)
- [Anthropic Engineering: Building Effective AI Agents – Workflow: Parallelization](https://www.anthropic.com/engineering/building-effective-agents#workflow-parallelization) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (100/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

# Question 38

## Situation

A claims service uses the same four-step process for every claim, only policy interpretation needs language understanding, and auditors require a predictable execution path with a recorded result for each step.

Verification: **SUPPORTED** (100/100)

## Solution

Code the four steps as a fixed workflow, validate the JSON schema in code, call Claude only for policy interpretation, route exceptions to a human adjuster, and log each step's output to build the required audit trail.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- JSON schema
- deterministic check
- logging

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- fixed workflow
- workflows over agents
- human routing step

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use workflows over agents for fixed, well-defined tasks requiring predictability and consistency. | `ANTHROPIC_RECOMMENDATION` |
| Implement schema validation in code. | `DOCUMENTATION_BASED_PRACTICE` |
| Use Claude only for the step requiring language understanding. | `DOCUMENTATION_BASED_PRACTICE` |
| Log each workflow step's output independently of the model. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (99/100)

## Links

- [Anthropic Engineering: Building Effective AI Agents – When (and when not) to use agents](https://www.anthropic.com/engineering/building-effective-agents#when-and-when-not-to-use-agents) (source: explanation, references)
- [Anthropic Engineering: Building Effective AI Agents – Workflow: Prompt chaining](<https://www.anthropic.com/engineering/building-effective-agents#workflow-prompt-chaining>) (source: references)
- [Anthropic Engineering: Building Effective AI Agents – Workflow: Orchestrator-workers](<https://www.anthropic.com/engineering/building-effective-agents#workflow-orchestrator-workers>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (99/100): Fields: 6 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

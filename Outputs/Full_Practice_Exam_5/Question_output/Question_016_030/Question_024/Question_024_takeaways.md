# Question 24

## Situation

A single Claude call with retrieved policy passages and three worked examples already meets the HR policy prototype's accuracy, latency, and cost targets.

Verification: **SUPPORTED** (100/100)

## Solution

Ship the single-call design with retrieval and examples, keep evaluating against the prototype's evaluation set, and add agentic components only if later evaluations show a need that the simple design cannot meet.

Verification: **SUPPORTED** (95/100)

## CS Concepts

- latency
- accuracy
- retrieval

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- multi-agent system
- agentic components
- in-context examples

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Find the simplest solution possible and increase complexity only when needed. | `ANTHROPIC_RECOMMENDATION` |
| Ship the prototype, keep evaluating, and add agents only if a measured need appears. | `PRACTICAL_GUIDANCE` |
| Use the prototype's evaluation set as the baseline for judging future added complexity. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Anthropic Engineering: Building effective agents – When (and when not) to use agents](https://www.anthropic.com/engineering/building-effective-agents#when-and-when-not-to-use-agents) (source: references)
- [Anthropic Engineering: Building effective agents – Building block: The augmented LLM](https://www.anthropic.com/engineering/building-effective-agents#building-block-the-augmented-llm) (source: references)
- [Anthropic Engineering: Building effective agents – Summary](https://www.anthropic.com/engineering/building-effective-agents#summary) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

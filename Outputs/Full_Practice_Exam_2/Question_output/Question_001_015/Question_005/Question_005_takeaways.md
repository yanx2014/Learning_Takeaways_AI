# Question 5

## Situation

A revised system prompt passed offline evaluation, but production traffic includes lightly covered question types, creating a risk of undetected quality regressions.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Grade a daily sample of production conversations with the offline rubric, compare scores with the previous version's baseline, and roll back through the prompt version if quality drops.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Verification: **NEEDS_HUMAN_REVIEW** (0/100)

## Agentic Engineering Concepts

- system prompt
- offline evaluation set
- production monitoring

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Grade a daily sample of production conversations with the offline rubric, compare scores with the previous version's baseline, and roll back through the prompt version if quality drops. | `PRACTICAL_GUIDANCE` |
| Monitor real production traffic alongside offline evaluations. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Anthropic Engineering: Demystifying evals for AI agents – How evals fit with other methods for a holistic understanding of agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#how-evals-fit-with-other-methods-for-a-holistic-understanding-of-agents) (source: references)
- [Anthropic Engineering: Demystifying evals for AI agents – Maintain and use the eval long-term](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#maintain-and-use-the-eval-long-term) (source: references)
- [Claude Platform documentation: Define success criteria and build evaluations – Grade your evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#grade-your-evaluations) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (0/100): Fields: 2 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

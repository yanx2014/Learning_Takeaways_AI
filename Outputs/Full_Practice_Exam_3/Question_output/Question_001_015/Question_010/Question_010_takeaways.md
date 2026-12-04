# Question 10

## Situation

Repeated Claude calls with identical request content, generation parameters, and a pinned model ID can quote or paraphrase the same maintenance-handbook paragraph.

Verification: **SUPPORTED** (100/100)

## Solution

Explain that Claude generates output tokens probabilistically, so wording variation alone does not establish a request-construction defect, and if exact quotations are required, specify that requirement in the prompt and evaluate it explicitly.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- output tokens
- probability distribution

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- request construction
- variation between runs
- trials
- prompt

Verification: **NEEDS_HUMAN_REVIEW** (82/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Specify an exact-quotation requirement in the prompt when exact quotations are needed. | `PRACTICAL_GUIDANCE` |
| Evaluate the exact-quotation requirement explicitly. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Anthropic Engineering: Demystifying evals for AI agents – How to think about non-determinism in evaluations for agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#how-to-think-about-non-determinism-in-evaluations-for-agents) (source: references)
- [Claude Platform documentation: Prompting best practices – Be clear and direct](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#be-clear-and-direct) (source: references)
- [Claude Platform documentation: Model deprecations – API parameter deprecations](<https://platform.claude.com/docs/en/about-claude/model-deprecations#api-parameter-deprecations>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (82/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

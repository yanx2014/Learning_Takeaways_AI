# Question 19

## Situation

A logistics firm's Claude scheduling service has run in production for eighteen months, while engineers add isolated tests for feature releases without a consistent strategy for individual components, the Claude integration and its failure paths, and complete booking journeys.

Verification: **SUPPORTED** (100/100)

## Solution

Establish unit tests for individual functions, integration tests for Claude interactions and failure paths, and end-to-end tests for essential booking journeys across the scheduling service.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- unit tests
- integration tests
- end-to-end tests
- deterministic components
- API failure paths
- surrounding contracts

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- Claude interactions
- model evaluations
- response evals

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Establish unit tests for individual functions, integration tests for Claude interactions and failure paths, and end-to-end tests for essential booking journeys across the scheduling service. | `PRACTICAL_GUIDANCE` |
| Keep response evals inside the broader testing strategy rather than using them to replace other methods. | `ANTHROPIC_RECOMMENDATION` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Define success criteria and build evaluations – Build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#build-evaluations) (source: references)
- [Anthropic Engineering: Demystifying evals for AI agents – How evals fit with other methods for a holistic understanding of agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#how-evals-fit-with-other-methods-for-a-holistic-understanding-of-agents) (source: references)
- [Martin Fowler: The Practical Test Pyramid](https://martinfowler.com/articles/practical-test-pyramid.html) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

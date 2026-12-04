# Question 4

## Situation

An untracked edit to a production prompt shared by five services caused a regression that took two days to identify because the prompt text producing each result was unknown.

Verification: **SUPPORTED** (98/100)

## Solution

Publish immutable, versioned prompts with their evaluation results, have services read the version named by a release pointer, and log the version used for each request, so rollback means moving the pointer.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- immutable versions
- version label
- release pointer
- logging
- pointer change
- code deployment

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- versioned prompts
- evaluation results
- exact prompt
- reproducible behavior

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Publish immutable, versioned prompts with their evaluation results. | `PRACTICAL_GUIDANCE` |
| Have services read the version named by a release pointer. | `PRACTICAL_GUIDANCE` |
| Log the version used for each request. | `PRACTICAL_GUIDANCE` |
| Make rollback a matter of moving the pointer. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Define success criteria and build evaluations – Build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#build-evaluations) (source: references)
- [Anthropic Engineering: Demystifying evals for AI agents – Maintain and use the eval long-term](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#maintain-and-use-the-eval-long-term) (source: references)
- [Claude Platform documentation: Model IDs and versioning – Dateless IDs are pinned snapshots](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions#dateless-ids-are-pinned-snapshots) (source: references)


## Overall Verification

**FAIL** (71/100): Fields: 5 supported, 0 needing review, 1 unsupported/quotation-not-found; verification status: FAIL; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

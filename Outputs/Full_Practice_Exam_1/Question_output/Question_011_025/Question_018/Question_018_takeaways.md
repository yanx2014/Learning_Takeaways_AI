# Question 18

## Situation

A regulated extraction service must show auditors which model produced each result, may change models only after validation, currently uses an alias resolving to the latest snapshot of an older model family, and plans an upgrade to a 4.6-generation model ID.

Verification: **SUPPORTED** (100/100)

## Solution

Pin the production configuration to a specific model ID, switch to a new ID only after it passes the team's evaluation set and a release approval, and record the exact model ID returned in each response alongside every evaluation result or production record it produced so auditors can trace each output to its model.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- alias
- model ID
- fixed snapshot

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- evaluation set
- release approval
- validated model

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Record the exact model ID returned in each response alongside the evaluation result or production record it produced, so that auditors can trace each output to its model. | `PRACTICAL_GUIDANCE` |
| Pin the production configuration to a specific model ID, and switch to a new ID only after it passes the team's evaluation set and a release approval. | `PRACTICAL_GUIDANCE` |
| Test replacements well before a model retires. | `ANTHROPIC_RECOMMENDATION` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Model IDs and versioning – Dateless IDs are pinned snapshots](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions#dateless-ids-are-pinned-snapshots) (source: references)
- [Claude Platform documentation: Model IDs and versioning – Model ID format](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions#model-id-format) (source: references)
- [Claude Platform documentation: Model deprecations – Best practices](https://platform.claude.com/docs/en/about-claude/model-deprecations#best-practices) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

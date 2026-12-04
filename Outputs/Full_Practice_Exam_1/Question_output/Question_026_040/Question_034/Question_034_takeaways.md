# Question 34

## Situation

The new ticket classifier exceeds the offline release threshold, but live traffic includes under-represented languages and attachment types, and the business accepts a regression only if few customers see it.

Verification: **SUPPORTED** (100/100)

## Solution

Route 2% of live tickets to the new classifier, check label accuracy on a reviewed sample against predefined rollback thresholds, and widen the share in stages only while the thresholds hold.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- label accuracy
- A/B-style testing

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- None

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Route 2% of live tickets to the new classifier. | `PRACTICAL_GUIDANCE` |
| Check label accuracy on a reviewed sample against predefined rollback thresholds. | `PRACTICAL_GUIDANCE` |
| Widen the share in stages only while the thresholds hold. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Define success criteria and build evaluations – Define your success criteria](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#define-your-success-criteria) (source: explanation, references)
- [Claude Platform documentation: Choosing the right model – Decide whether to upgrade or change models](<https://platform.claude.com/docs/en/about-claude/models/choosing-a-model#decide-whether-to-upgrade-or-change-models>) (source: references)
- [Anthropic Engineering: Demystifying evals for AI agents – How evals fit with other methods for a holistic understanding of agents](<https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#how-evals-fit-with-other-methods-for-a-holistic-understanding-of-agents>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (95/100): Fields: 6 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

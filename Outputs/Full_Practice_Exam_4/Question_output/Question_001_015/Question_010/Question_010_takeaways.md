# Question 10

## Situation

About 2% of repeated byte-identical ticket-classification requests to one pinned Claude model snapshot return different labels.

Verification: **SUPPORTED** (100/100)

## Solution

Each token is sampled from a probability distribution, so identical requests can still diverge; measure label consistency on an evaluation set, then add labeled examples of borderline tickets to the prompt.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- probability distribution
- sampling
- deterministic

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- constrained output format
- evaluation set
- label consistency
- labeled examples

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Measure how often labels disagree across a representative evaluation set and which ticket types cause it. | `PRACTICAL_GUIDANCE` |
| Use clear label definitions, labeled examples of borderline tickets, and a constrained output format in the prompt. | `DOCUMENTATION_BASED_PRACTICE` |
| Re-measure on the same set to determine whether the change worked. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Increase output consistency](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/increase-consistency) (source: explanation)
- [Claude Platform documentation: Glossary – Temperature](<https://platform.claude.com/docs/en/about-claude/glossary#temperature>) (source: references)
- [Claude Platform documentation: Increase output consistency – Constrain with examples](<https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/increase-consistency#constrain-with-examples>) (source: references)
- [Claude Platform documentation: Using the Messages API – Multiple conversational turns](<https://platform.claude.com/docs/en/build-with-claude/working-with-messages#multiple-conversational-turns>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

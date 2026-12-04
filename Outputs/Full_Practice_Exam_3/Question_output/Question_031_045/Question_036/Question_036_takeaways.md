# Question 36

## Situation

A municipal permit assistant must process applicant data on US-based infrastructure with auditable evidence for each request.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Set inference_geo to us on each Messages request and record the inference_geo value reported in each response's usage object as per-request audit evidence.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- usage object
- code review

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- None

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Require inference_geo set to us on each Messages request. | `DOCUMENTATION_BASED_PRACTICE` |
| Record the inference_geo value reported in each response's usage object as audit evidence for that request. | `DOCUMENTATION_BASED_PRACTICE` |
| Check the parameter in code review so a missing setting is caught before deployment. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Data residency – Inference geo](https://platform.claude.com/docs/en/build-with-claude/data-residency#inference-geo) (source: references)
- [Claude Platform documentation: Data residency – Response](https://platform.claude.com/docs/en/build-with-claude/data-residency#response) (source: references)
- [Claude Platform documentation: Data residency – Workspace geo](<https://platform.claude.com/docs/en/build-with-claude/data-residency#workspace-geo>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 3 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

# Question 37

## Situation

A medical application under Zero Data Retention repeatedly analyzes the same small PDF during short clinician sessions.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Send the PDF inline as a base64 document block in each Messages request, which is ZDR-eligible, and keep the Files API out of this workflow.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- base64

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- Prompt caching

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Send the PDF inline as a base64 document block in each Messages request and keep the Files API out of this workflow. | `DOCUMENTATION_BASED_PRACTICE` |
| Use prompt caching to reduce repeated processing cost if it becomes significant. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: API and data retention – Feature eligibility](https://platform.claude.com/docs/en/manage-claude/api-and-data-retention#feature-eligibility) (source: references)
- [Claude Platform documentation: Files API – File lifecycle](https://platform.claude.com/docs/en/build-with-claude/files#data-retention) (source: references)
- [Claude Platform documentation: PDF support – Option 2: Base64-encoded PDF document](https://platform.claude.com/docs/en/build-with-claude/pdf-support#option-2-base64-encoded-pdf-document) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

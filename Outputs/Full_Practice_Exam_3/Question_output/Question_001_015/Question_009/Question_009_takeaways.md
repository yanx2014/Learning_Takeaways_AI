# Question 9

## Situation

A Python analytics job treats null and absent response fields alike because it only checks whether their values are None.

Verification: **SUPPORTED** (100/100)

## Solution

When a value is None, check whether its field name is in the response model's model_fields_set: present means the field was null, and absent means it was missing.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- Python
- Pydantic models
- optional field

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- response models

Verification: **NEEDS_HUMAN_REVIEW** (75/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| When a value is None, check whether the field name is in the response's model_fields_set to distinguish null from missing. | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Python SDK – Handling null vs missing fields](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/python#handling-null-vs-missing-fields) (source: references)
- [Claude Platform documentation: Python SDK – Response models](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/python#response-models) (source: references)
- [Claude Platform documentation: Python SDK – Type system](<https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/python#type-system>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (75/100): Fields: 3 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

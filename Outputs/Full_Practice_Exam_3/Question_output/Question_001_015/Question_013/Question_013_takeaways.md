# Question 13

## Situation

A healthcare summarization service puts patient diagnoses and medication names in per-request structured-output schema enum values and names uploaded files after each patient.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Use one generic schema with no patient-specific values, send patient details only in message content where PHI protections apply, and give uploaded files non-identifying names.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- JSON schemas
- enum
- const
- pattern
- grammars

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- structured outputs

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use one generic schema with no patient-specific values. | `DOCUMENTATION_GUIDANCE` |
| Send patient details only in message content where PHI protections apply. | `DOCUMENTATION_GUIDANCE` |
| Give uploaded files non-identifying names. | `PRACTICAL_GUIDANCE` |
| Do not include PHI in schema definitions, including enum, const, and pattern values. | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: API and data retention – PHI handling guidelines](https://platform.claude.com/docs/en/manage-claude/api-and-data-retention#phi-handling-guidelines) (source: references)
- [Claude Platform documentation: API and data retention – What HIPAA readiness covers](https://platform.claude.com/docs/en/manage-claude/api-and-data-retention#what-hipaa-readiness-covers) (source: references)
- [Claude Platform documentation: Structured outputs – Grammar compilation and caching](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#grammar-compilation-and-caching) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

# Question 31

## Situation

A healthcare assistant summarizing patient records for authorized clinicians across three clinics faces privacy exposure because source files contain unnecessary identifiers and the retrieval layer returns records from any clinic.

Verification: **SUPPORTED** (95/100)

## Solution

Strip fields the summaries do not need, such as insurance numbers and home addresses, before adding any record to the request sent to Claude for summarization, and check the clinician's clinic and authorization before retrieval so that only records the clinician may see are fetched for the request.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- Data minimization
- Authorization

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- relying on the model to discard data it should never have received

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Strip fields the summaries do not need before adding records to the request sent to Claude. | `PRACTICAL_GUIDANCE` |
| Check the clinician's clinic and authorization before retrieval so that only records the clinician may see are fetched. | `PRACTICAL_GUIDANCE` |
| Enforce and audit the authorization boundary in application code. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (95/100)

## Links

- [Claude Platform documentation: API and data retention – PHI handling guidelines](https://platform.claude.com/docs/en/manage-claude/api-and-data-retention#phi-handling-guidelines) (source: references)
- [Claude Code documentation: Securely deploying AI agents – Least privilege](https://code.claude.com/docs/en/agent-sdk/secure-deployment#least-privilege) (source: references)
- [Claude Platform documentation: Files API – How the Files API works](https://platform.claude.com/docs/en/build-with-claude/files#how-the-files-api-works) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

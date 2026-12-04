# Question 5

## Situation

A contract-review SaaS accepts client-supplied file_id values while all customers share one workspace and API key, potentially exposing another customer's files.

Verification: **SUPPORTED** (100/100)

## Solution

Create a separate workspace for each customer and access its files only with an API key scoped to that workspace, the isolation boundary for files; keep file IDs on the server, map each customer's documents in the application database, and resolve a document choice to a file_id only after an ownership check.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- Files API
- file_id
- workspace
- API key
- isolation boundary
- application database
- ownership check
- untrusted sources
- multi-tenant application
- hard isolation
- server-side references

Verification: **NEEDS_HUMAN_REVIEW** (80/100)

## Agentic Engineering Concepts

- None

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Never accept file_id values from end users or other untrusted sources. | `DOCUMENTATION_GUIDANCE` |
| Keep file IDs on the server, map each customer's documents in the application database, and resolve a document choice to a file_id only after an ownership check. | `PRACTICAL_GUIDANCE` |
| For a multi-tenant application, use a separate workspace for each tenant. | `DOCUMENTATION_GUIDANCE` |
| Access files that must stay separate only with keys scoped to their workspace. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Files API – How the Files API works](https://platform.claude.com/docs/en/build-with-claude/files#how-the-files-api-works) (source: references)
- [Claude Platform documentation: Files API – File lifecycle](https://platform.claude.com/docs/en/build-with-claude/files#data-retention) (source: references)
- [Claude Platform documentation: Files API – File expiration](https://platform.claude.com/docs/en/build-with-claude/files#file-expiration) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (80/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

# Question 53

## Situation

A legal comparison service repeatedly sends twelve base64-encoded master contracts in large, slow requests and sometimes attributes findings to the wrong contract, although each finding must name its source contract.

Verification: **SUPPORTED** (100/100)

## Solution

Upload each contract once to the Files API, then reference each file_id in its own document block, with a title that names the contract it holds.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- base64
- file_id

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- document blocks
- citations

Verification: **SUPPORTED** (90/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Upload each contract once to the Files API, then reference each file_id in its own document block, with a title that names the contract it holds. | `PRACTICAL_GUIDANCE` |
| Enable citations on the document blocks if the team needs passage-level evidence. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Files API – How the Files API works](https://platform.claude.com/docs/en/build-with-claude/files#how-the-files-api-works) (source: references)
- [Claude Platform documentation: Files API – Document blocks](https://platform.claude.com/docs/en/build-with-claude/files#document-blocks) (source: references)
- [Claude Platform documentation: Citations – How citations work](https://platform.claude.com/docs/en/build-with-claude/citations#how-citations-work) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (90/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

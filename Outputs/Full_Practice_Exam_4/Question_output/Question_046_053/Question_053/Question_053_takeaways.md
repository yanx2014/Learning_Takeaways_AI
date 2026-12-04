# Question 53

## Situation

An analytics assistant's server-side code execution attempts to install packages or download public data fail, while customer data must remain within the execution environment.

Verification: **SUPPORTED** (100/100)

## Solution

Upload customer CSV files through the Files API with container_upload blocks and use pre-installed libraries in the container, which has no internet access.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- internet access
- outbound network requests
- libraries

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- server-side code execution tool
- Files API
- container_upload blocks

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Upload the CSVs through the Files API with container_upload blocks. | `DOCUMENTATION_BASED_PRACTICE` |
| Have Claude use the pre-installed libraries. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Code execution tool – Networking and security](https://platform.claude.com/docs/en/agents-and-tools/tool-use/code-execution-tool#networking-and-security) (source: references)
- [Claude Platform documentation: Code execution tool – Upload and analyze your own files](https://platform.claude.com/docs/en/agents-and-tools/tool-use/code-execution-tool#upload-and-analyze-your-own-files) (source: references)
- [Claude Platform documentation: Code execution tool – Pre-installed libraries](https://platform.claude.com/docs/en/agents-and-tools/tool-use/code-execution-tool#pre-installed-libraries) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

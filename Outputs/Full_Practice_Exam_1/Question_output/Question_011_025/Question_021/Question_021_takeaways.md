# Question 21

## Situation

An unattended backend order service needs to call Claude from its own code, use Python, pass structured tool definitions, execute requested tools, and store their results in a database.

Verification: **SUPPORTED** (100/100)

## Solution

Call the Messages API through the official Python SDK, pass the tool definitions in each request, handle tool_use responses inside the order service by running the tools and returning tool_result blocks, store results in a database, use typed request and response models, and rely on automatic retries with backoff for connection errors, rate limits, and server errors, all with no user interface.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- database
- typed request and response models
- built-in retries
- backoff
- connection errors
- rate limits
- server errors

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- Messages API
- tool definitions
- tool_use blocks
- tool_result blocks

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| No verified recommendations. | N/A |

Verification: **NEEDS_HUMAN_REVIEW** (0/100)

## Links

- [Claude Platform documentation: SDKs, CLI, and libraries – Client SDKs](https://platform.claude.com/docs/en/cli-sdks-libraries/overview#client-sdks) (source: references)
- [Claude Platform documentation: Python SDK – Tool use](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/python#tool-use) (source: references)
- [Claude Platform documentation: Python SDK – Retries](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/python#retries) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (0/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

# Question 52

## Situation

A streaming report service receives HTTP 200 and partial text before an error event, leaving support needing to identify the affected requests.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Capture the request-id response header from the response, which the SDKs expose as _request_id, record it with the error event's type, and include the IDs in the support case.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- HTTP 200
- streaming request
- error event
- request-id response header
- _request_id
- error event's type
- logs

Verification: **NEEDS_HUMAN_REVIEW** (80/100)

## Agentic Engineering Concepts

- None

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Capture the request ID from the response itself and record it with the error event's type. | `DOCUMENTATION_BASED_PRACTICE` |
| Include the request IDs in the support case. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Errors – Request ID](https://platform.claude.com/docs/en/api/errors#request-id) (source: references)
- [Claude Platform documentation: Streaming messages – Error events](https://platform.claude.com/docs/en/build-with-claude/streaming#error-events) (source: references)
- [Claude Platform documentation: Python SDK – Request IDs](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/python#request-ids) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (80/100): Fields: 3 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

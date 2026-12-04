# Question 13

## Situation

Compliance report generation takes five to twelve minutes, causing HTTP client timeouts while the proxy drops idle connections after five minutes.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Return 202 Accepted with a job ID, generate the report in a background worker using streaming, and let clients poll a status endpoint for the result.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- HTTP request
- 202 Accepted
- job ID
- background worker
- status endpoint
- streaming
- timeout

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- streaming Messages API
- Message Batches API

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Work that runs for minutes should not hold an HTTP request open. | `PRACTICAL_GUIDANCE` |
| Return 202 Accepted with a job ID, run generation in a background worker, and expose a status endpoint so clients can disconnect and retrieve the result. | `PRACTICAL_GUIDANCE` |
| Use the streaming Messages API or the Message Batches API for long requests, especially those over ten minutes. | `ANTHROPIC_RECOMMENDATION` |
| The worker should stream even though no user sees the stream. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Errors – Long requests](https://platform.claude.com/docs/en/api/errors#long-requests) (source: references)
- [Claude Platform documentation: Python SDK – Long requests](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/python#long-requests) (source: references)
- [MDN Web Docs: 202 Accepted](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/202) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 2 supported, 4 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

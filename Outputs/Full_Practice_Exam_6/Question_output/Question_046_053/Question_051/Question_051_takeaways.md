# Question 51

## Situation

A claims service cannot quickly trace misbehaving requests or identify their configurations because its logs contain only timestamps and customer IDs while two prompt versions are live.

Verification: **SUPPORTED** (95/100)

## Solution

Include the model ID, prompt template version, and request ID from the response's _request_id property in each log entry, so responses can be grouped by configuration and Anthropic support can find the exact call.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- request ID
- request-id header
- logging

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- model ID
- prompt template version

Verification: **SUPPORTED** (95/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Log the request ID with each entry to connect the team's records to Anthropic's and correlate SDK errors with exact calls. | `PRACTICAL_GUIDANCE` |
| Log the model ID and prompt template version to group responses by configuration and help separate prompt effects from other causes. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Errors – Request ID](https://platform.claude.com/docs/en/api/errors#request-id) (source: references)
- [Claude Platform documentation: Python SDK – Request IDs](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/python#request-ids) (source: references)
- [Claude Platform documentation: Model IDs and versions – Model weights versus serving infrastructure](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions#model-weights-versus-serving-infrastructure) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (95/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

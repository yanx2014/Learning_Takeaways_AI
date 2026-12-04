# Question 24

## Situation

A Claude inventory assistant validates each JSON record but ends the whole request on any invalid record, including failures that stopped at max_tokens.

Verification: **SUPPORTED** (95/100)

## Solution

Handle validation failures through bounded retry, repair, or fallback logic, then forward only the records that pass validation, or else return a controlled failure.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- JSON record
- validation
- schema

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- bounded retry
- repair
- fallback logic
- controlled failure

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Treat validation failure as an explicit, recoverable path. | `PRACTICAL_GUIDANCE` |
| Use bounded retries, repair steps, or fallbacks without weakening the dashboard's contract. | `PRACTICAL_GUIDANCE` |
| Require every repaired record to pass validation before forwarding it. | `PRACTICAL_GUIDANCE` |
| Match recovery to the cause: retry a truncated response with a higher limit and handle a refusal differently. | `DOCUMENTATION_BASED_PRACTICE` |
| Return a controlled failure when recovery attempts run out. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Structured outputs – Invalid outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#invalid-outputs) (source: references)
- [Claude Platform documentation: Handling stop reasons – max_tokens](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons#max-tokens) (source: references)
- [Claude Platform documentation: Handling stop reasons – Handle truncated responses gracefully](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons#handle-truncated-responses-gracefully) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (95/100): Fields: 6 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

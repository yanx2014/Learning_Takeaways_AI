# Question 18

## Situation

A lead-capture service has a valid schema, but its position-based CSV writer puts email addresses in the notes column.

Verification: **SUPPORTED** (100/100)

## Solution

Map fields by name instead of position, or mark all properties as required so they appear in schema order.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- structured outputs
- schema
- required properties
- optional properties
- output order
- Mapping fields by name
- position-based writer
- CSV

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- None

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Map fields by name instead of position. | `PRACTICAL_GUIDANCE` |
| If order matters, mark all properties as required. | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Structured outputs – Property ordering](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#property-ordering) (source: references)
- [Claude Platform documentation: Structured outputs – How it works](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#how-it-works) (source: references)
- [Claude Platform documentation: Structured outputs – Common use cases](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#common-use-cases) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (100/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

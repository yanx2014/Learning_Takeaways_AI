# Question 15

## Situation

The invoice extractor invents plausible po_number strings when purchase orders are absent, leaving downstream code unable to identify genuinely missing values.

Verification: **SUPPORTED** (95/100)

## Solution

Allow null for po_number using anyOf of string and null, keep it required, instruct Claude to return null when no purchase order appears, and check each returned po_number against the purchasing system before use, routing mismatches to a reviewer.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- structured outputs
- schema
- null
- anyOf
- string
- validation
- source of truth

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- reviewer

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Allow null for po_number with anyOf of string and null, keep it required, and instruct Claude to return null when no purchase order appears. | `DOCUMENTATION_BASED_PRACTICE` |
| Check each returned po_number against the purchasing system before using it, and route any mismatches to a reviewer. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Structured outputs – JSON Schema limitations](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#json-schema-limitations) (source: references)
- [Claude Platform documentation: Structured outputs – Invalid outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#invalid-outputs) (source: references)
- [Claude Platform documentation: Structured outputs – Schema complexity limits](<https://platform.claude.com/docs/en/build-with-claude/structured-outputs#schema-complexity-limits>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

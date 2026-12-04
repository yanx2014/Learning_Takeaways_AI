# Question 38

## Situation

A form-extraction service using a new JSON schema for each request experiences extra latency before generation, unlike a sister service that reuses a fixed schema.

Verification: **SUPPORTED** (100/100)

## Solution

Each new JSON schema structure requires grammar compilation on first use; reusing a small set of fixed schemas keeps compiled grammars cached for later requests, avoiding per-request compilation delays.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- JSON schema
- grammar
- compiled grammars
- cache

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- structured outputs
- constrained sampling

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Reuse a small set of fixed schemas to keep compiled grammars cached and avoid per-request compilation delays. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Structured outputs – Grammar compilation and caching](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#grammar-compilation-and-caching) (source: references)
- [Claude Platform documentation: Structured outputs – Important considerations](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#important-considerations) (source: references)
- [Claude Platform documentation: Reduce latency – How to measure latency](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-latency#how-to-measure-latency) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (100/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

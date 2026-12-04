# Question 51

## Situation

A developer attributes differing Claude answers to the official TypeScript SDK while the team debugs serialization and retries.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Enable the SDK's debug logging to capture its exact request, compare it field by field with the REST request, and test truly identical requests over several runs.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- system field
- TypeScript SDK
- REST request
- API
- serialization
- retries
- parameters

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- debug logging

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Enable the SDK's debug logging to capture the exact request it sends, compare it field by field with the REST request, and test with requests that are truly identical. | `PRACTICAL_GUIDANCE` |
| Test truly identical requests over several runs since outputs vary. | `PRACTICAL_GUIDANCE` |
| If identical requests behave the same, keep the SDK and focus on serialization logic. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: TypeScript SDK – Logging](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/typescript#logging) (source: references)
- [Claude Platform documentation: API overview – Authentication](<https://platform.claude.com/docs/en/api/overview#authentication>) (source: references)
- [Claude Platform documentation: Glossary – Temperature](<https://platform.claude.com/docs/en/about-claude/glossary#temperature>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 2 supported, 4 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

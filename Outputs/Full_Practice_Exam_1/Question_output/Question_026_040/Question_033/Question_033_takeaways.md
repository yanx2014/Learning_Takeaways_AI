# Question 33

## Situation

A support agent must remember each customer's preferred contact channel and tone across separate sessions without retaining raw transcripts, while providing auditable storage history and preventing cross-customer access.

Verification: **SUPPORTED** (96/100)

## Solution

Attach a per-customer memory store to each session, save only the validated preference there, start each session with a fresh conversation, and audit through the store's versions.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- immutable version
- isolation structurally

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- per-customer memory store
- validated preference
- fresh conversation

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use focused stores, such as one per user. | `ANTHROPIC_RECOMMENDATION` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Using agent memory – Best practices for memory management](https://platform.claude.com/docs/en/managed-agents/memory#best-practices-for-memory-management) (source: references)
- [Claude Platform documentation: Using agent memory – Audit memory changes](https://platform.claude.com/docs/en/managed-agents/memory#audit-memory-changes) (source: references)
- [Claude Platform documentation: Using agent memory – Attach a memory store to a session](https://platform.claude.com/docs/en/managed-agents/memory#attach-a-memory-store-to-a-session) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

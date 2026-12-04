# Question 52

## Situation

A case-management service sends only the latest user message and loses earlier case facts after server restarts, although cases can run for weeks.

Verification: **NEEDS_HUMAN_REVIEW** (75/100)

## Solution

Persist each case's turns in durable storage, rebuild the ordered user and assistant messages for each request, and keep separate cases in separate histories.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- durable storage
- server restart

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- Messages API
- stateless
- conversation
- context window
- compaction

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Persist each case's turns in durable storage, rebuild the ordered user and assistant messages for each request, and keep separate cases in separate histories. | `DOCUMENTATION_BASED_PRACTICE` |
| For cases that run for weeks, the application can later add compaction to keep long histories within the context window. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Using the Messages API – Basic request and response](https://platform.claude.com/docs/en/build-with-claude/working-with-messages#basic-request-and-response) (source: explanation)
- [Claude Platform documentation: Using the Messages API – Multiple conversational turns](https://platform.claude.com/docs/en/build-with-claude/working-with-messages#multiple-conversational-turns) (source: references)
- [Claude Platform documentation: Context windows – How the context window works](https://platform.claude.com/docs/en/build-with-claude/context-windows#how-the-context-window-works) (source: references)
- [Claude Platform documentation: Compaction – Choose how to compact](https://platform.claude.com/docs/en/build-with-claude/compaction#choose-how-to-compact) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (75/100): Fields: 2 supported, 4 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

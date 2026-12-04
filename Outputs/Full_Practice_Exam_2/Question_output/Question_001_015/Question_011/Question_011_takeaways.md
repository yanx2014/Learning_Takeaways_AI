# Question 11

## Situation

A customer-service application must retain each user's approved preferences across conversations without reloading full past conversations or exposing one user's data to another user's session.

Verification: **SUPPORTED** (100/100)

## Solution

Enable the memory tool and map its memory directory to per-user storage in the handler, so Claude saves and reads only that user's concise approved preferences across conversations without reloading full past conversations or exposing them to other users' sessions.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- per-user storage
- prefix
- validate
- strip sensitive data

Verification: **SUPPORTED** (90/100)

## Agentic Engineering Concepts

- memory tool
- client-side tool

Verification: **SUPPORTED** (95/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Enable the memory tool and map its memory directory to per-user storage in the handler, so Claude saves and reads only that user's preferences. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Memory tool – How it works](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool#how-it-works) (source: references)
- [Claude Platform documentation: Memory tool – Security considerations](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool#security-considerations) (source: references)
- [Claude Platform documentation: Using the Messages API – Multiple conversational turns](https://platform.claude.com/docs/en/build-with-claude/working-with-messages#multiple-conversational-turns) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (90/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

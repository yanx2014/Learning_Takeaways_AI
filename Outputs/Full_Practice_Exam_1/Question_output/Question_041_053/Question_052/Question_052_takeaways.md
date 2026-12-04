# Question 52

## Situation

A web application appends every signed-in user's turns to one server-side conversation history, causing users to see details from other people's conversations.

Verification: **SUPPORTED** (100/100)

## Solution

Store a separate history for each user and conversation, load it only after checking that the authenticated user owns it, and send just that history with each request to the API.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- Access checks

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- Messages API
- full conversation
- server-side conversation history

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Keep access checks next to the data so the boundary remains enforceable and auditable. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Using the Messages API – Multiple conversational turns](https://platform.claude.com/docs/en/build-with-claude/working-with-messages#multiple-conversational-turns) (source: references)
- [Claude Code documentation: Securely deploying AI agents – Security boundaries](https://code.claude.com/docs/en/agent-sdk/secure-deployment#security-boundaries) (source: references)
- [Claude Platform documentation: API and data retention – How Anthropic approaches data retention](<https://platform.claude.com/docs/en/manage-claude/api-and-data-retention#how-anthropic-approaches-data-retention>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

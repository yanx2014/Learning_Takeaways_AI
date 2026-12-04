# Question 23

## Situation

A SaaS company's Claude assistant has high input costs and must prevent one client's documents from appearing in another client's answers.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Place shared instructions and tool definitions first with a cache breakpoint, add each client's retrieved documents after it, and retrieve documents using the client ID from the authenticated session on the server rather than text in the user's message.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- authentication
- client ID

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- Prompt caching
- cache breakpoint
- tool definitions
- retrieval

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Scope retrieval by the client identity established by authentication on the server, not by anything a user types. | `PRACTICAL_GUIDANCE` |
| Log which client's documents were retrieved for each request. | `PRACTICAL_GUIDANCE` |
| Place shared instructions and tools first, with a breakpoint after them, and client documents afterward. | `PRACTICAL_GUIDANCE` |
| Use cache_read_input_tokens to confirm cache savings. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Prompt caching – Cache storage and sharing](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#cache-storage-and-sharing) (source: references)
- [Claude Platform documentation: Prompt caching – Structuring your prompt](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#structuring-your-prompt) (source: references)
- [Claude Platform documentation: Mitigate jailbreaks and prompt injections – Indirect prompt injection](<https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks#indirect-prompt-injection>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 2 supported, 4 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

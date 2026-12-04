# Question 50

## Situation

A research agent ignores a key instruction in about one run in five, and the team cannot tell exactly what text Claude receives on each request.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Inspect the exact prompts, tool definitions, and history the framework sends to Claude through tracing or debug logs, and simplify any abstraction layer that hides them.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- debug logs
- abstraction layer
- API

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- prompting
- tool parsing
- memory
- prompts
- tool definitions
- history
- tool results

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Inspect the exact prompts, tool definitions, and history the framework sends to Claude through tracing or debug logs, and simplify any abstraction layer that hides them. | `PRACTICAL_GUIDANCE` |
| Understand the underlying code and start with the API directly where possible. | `ANTHROPIC_RECOMMENDATION` |
| Once the real requests are visible, test a fix and confirm the instruction arrives intact. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Anthropic Engineering: Building effective agents – When and how to use frameworks](https://www.anthropic.com/engineering/building-effective-agents#when-and-how-to-use-frameworks) (source: references)
- [Anthropic Engineering: Building effective agents – Summary](https://www.anthropic.com/engineering/building-effective-agents#summary) (source: references)
- [Claude Platform documentation: Errors – Request ID](https://platform.claude.com/docs/en/api/errors#request-id) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 2 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

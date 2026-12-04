# Question 17

## Situation

After a contract-review workflow moved from a claude.ai project to a backend Messages API call, the API output no longer followed the project's tone, required sections, and refusal rules.

Verification: **SUPPORTED** (100/100)

## Solution

Send the project's instructions in the request's system field, then test the API output against the same set of contract review cases used before.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- test the API output against the same set of contract review cases used before
- Versioning the system prompt with the code

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- project instructions
- system prompt
- persistent, operator-level instructions

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Send the project's instructions in the request's system field, then test the API output against the same set of contract review cases used before | `PRACTICAL_GUIDANCE` |
| Version the system prompt with the code to keep the two environments from drifting apart. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Using the Messages API – Basic request and response](https://platform.claude.com/docs/en/build-with-claude/working-with-messages#basic-request-and-response) (source: references)
- [Claude Platform documentation: Prompting best practices – Give Claude a role](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#give-claude-a-role) (source: references)
- [Claude Platform documentation: Prompting best practices – Be clear and direct](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#be-clear-and-direct) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

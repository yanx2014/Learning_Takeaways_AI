# Question 20

## Situation

A Messages API pull-request review bot ignores repository CLAUDE.md conventions that Claude Code follows.

Verification: **SUPPORTED** (100/100)

## Solution

Load the conventions from CLAUDE.md in the bot's code, send them in the request's system field, and test the bot's reviews against sample diffs.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- Messages API
- system field

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- CLAUDE.md
- mid-conversation system message

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Load the conventions from CLAUDE.md in the bot's code and send them in the request's system field, then test the bot's reviews against sample diffs. | `PRACTICAL_GUIDANCE` |
| If an instruction applies only partway through a review, use a mid-conversation system message after a user turn. | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Mid-conversation system messages – When to use a mid-conversation system message](https://platform.claude.com/docs/en/build-with-claude/mid-conversation-system-messages#when-to-use-a-mid-conversation-system-message) (source: explanation)
- [Claude Code documentation: How Claude remembers your project – CLAUDE.md files](https://code.claude.com/docs/en/memory#claude-md-files) (source: references)
- [Claude Platform documentation: Using the Messages API – System role in messages](https://platform.claude.com/docs/en/build-with-claude/working-with-messages#system-role-in-messages) (source: references)
- [Claude Platform documentation: Prompting best practices – Give Claude a role](<https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#give-claude-a-role>) (source: references)

## Overall Verification

**FAIL** (65/100): Fields: 3 supported, 2 needing review, 1 unsupported/quotation-not-found; verification status: FAIL; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

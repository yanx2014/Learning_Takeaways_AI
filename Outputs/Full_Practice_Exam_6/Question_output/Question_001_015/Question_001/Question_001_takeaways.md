# Question 1

## Situation

A long-running support-operations agent starts ignoring its initial rule against restarting production services without a ticket number, with compact_boundary messages appearing shortly before each lapse.

Verification: **SUPPORTED** (100/100)

## Solution

Move the rule against restarting production services without a ticket number into the project's CLAUDE.md, loaded through settingSources, and add summary instructions there telling the compactor what it must preserve.

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## CS Concepts

- None

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- context window
- Compaction
- compact_boundary
- CLAUDE.md
- settingSources
- summary instructions

Verification: **SUPPORTED** (95/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Move the rule into the project's CLAUDE.md, loaded through settingSources, and add summary instructions there that tell the compactor what it must preserve. | `PRACTICAL_GUIDANCE` |
| Place persistent rules in CLAUDE.md, loaded through settingSources, rather than in the initial prompt. | `DOCUMENTATION_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Code documentation: How the agent loop works – Automatic compaction](https://code.claude.com/docs/en/agent-sdk/agent-loop#automatic-compaction) (source: references)
- [Claude Code documentation: How the agent loop works – What consumes context](https://code.claude.com/docs/en/agent-sdk/agent-loop#what-consumes-context) (source: references)
- [Claude Code documentation: How Claude remembers your project – When to add to CLAUDE.md](https://code.claude.com/docs/en/memory#when-to-add-to-claude-md) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 3 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

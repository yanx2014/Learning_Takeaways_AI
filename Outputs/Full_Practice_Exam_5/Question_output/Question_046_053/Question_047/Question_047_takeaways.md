# Question 47

## Situation

A development organization needs consistent code-review guidance across Claude Code and an API-based review bot, plus live issue-tracker access for multiple Claude applications.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Package the review procedure as a Skill and install it on each surface because custom Skills do not sync between Claude Code and the API on their own, and expose the issue tracker's read and update operations through one MCP server that each Claude application connects to for live data.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- read and update operations
- defined inputs
- contract

Verification: **SUPPORTED** (90/100)

## Agentic Engineering Concepts

- Skills
- custom Skills
- MCP server
- tools
- Access control

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Package the review procedure as a Skill and install it on each surface that needs it, as custom Skills do not sync between Claude Code and the API on their own | `PRACTICAL_GUIDANCE` |
| Expose the issue tracker's read and update operations through one MCP server that each Claude application connects to for live data | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Agent Skills – Cross-surface availability](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview#cross-surface-availability) (source: references)
- [Claude Platform documentation: Agent Skills – How Skills work](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview#how-skills-work) (source: references)
- [Model Context Protocol: Understanding MCP servers – Core server features](https://modelcontextprotocol.io/docs/learn/server-concepts#core-server-features) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 3 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

# Question 48

## Situation

Archive teams using Claude in different applications need reusable cataloging procedures and live collection lookups without copying application code between teams.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Package independently installable cataloging procedures as a Skill and expose live collection service operations through one shared MCP server interface for compatible applications, without copying application code between teams.

Verification: **SUPPORTED** (95/100)

## CS Concepts

- standard protocol

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- Skill
- MCP server
- Skills load progressively
- tools, resources, and prompts

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Package procedures as a Skill and expose shared service operations through an MCP server for independent teams. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Agent Skills overview – How Skills work](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview#how-skills-work) (source: references)
- [Model Context Protocol: Architecture overview – Primitives](https://modelcontextprotocol.io/docs/learn/architecture#primitives) (source: references)
- [Claude Code documentation: Extend Claude Code – Compare similar features](https://code.claude.com/docs/en/features-overview#compare-similar-features) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 3 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

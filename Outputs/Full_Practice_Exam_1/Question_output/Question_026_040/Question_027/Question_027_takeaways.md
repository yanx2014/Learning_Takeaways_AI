# Question 27

## Situation

A hospitality team needs a consistent basis for choosing among built-in tools, custom tools, Skills, and MCP servers for a booking playbook, a shared live reservation lookup, and a one-off price formatter.

Verification: **SUPPORTED** (100/100)

## Solution

Match the capability's functional scope, reuse requirements, integration context, and maintenance responsibilities to the mechanism's documented capabilities.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- functional scope
- reuse requirements
- integration context
- maintenance responsibilities

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- built-in tools
- custom tools
- Skills
- MCP servers

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Choose the mechanism according to what each capability must do and how it will be reused. | `PRACTICAL_GUIDANCE` |
| Use a Skill for the playbook. | `DOCUMENTATION_BASED_PRACTICE` |
| Use an MCP server for the shared live lookup. | `DOCUMENTATION_BASED_PRACTICE` |
| Use a simple custom tool for the one-off formatter. | `DOCUMENTATION_BASED_PRACTICE` |
| Use effort and familiarity to inform tradeoffs only after establishing fit. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Code documentation: Extend Claude Code – Compare similar features](https://code.claude.com/docs/en/features-overview#compare-similar-features) (source: references)
- [Claude Code documentation: Extend Claude Code – Match features to your goal](https://code.claude.com/docs/en/features-overview#match-features-to-your-goal) (source: references)
- [Claude Platform documentation: Agent Skills overview – Why use Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview#why-use-skills) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (88/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

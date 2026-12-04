# Question 40

## Situation

Claude Code sessions in a repository have become slower to start and use more context after several plugins were installed, and the team does not know which plugins are still used.

Verification: **SUPPORTED** (100/100)

## Solution

Run claude plugin details for each plugin to measure its per-session token cost, and use the Not used recently list in /plugin to turn off unused plugins.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- tokens
- context

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- plugins
- skills
- agents
- MCP servers

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Run claude plugin details for each plugin to see the tokens it adds to each session. | `DOCUMENTATION_BASED_PRACTICE` |
| Use the Not used recently list in /plugin to turn off unused plugins. | `DOCUMENTATION_BASED_PRACTICE` |
| Repeat the checks periodically to keep plugin cost under control as new plugins are added. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Install and manage plugins – See what an installed plugin adds to your sessions](https://code.claude.com/docs/en/discover-plugins#see-what-an-installed-plugin-adds-to-your-sessions) (source: references)
- [Claude Code documentation: Install and manage plugins – Find plugins you no longer use](https://code.claude.com/docs/en/discover-plugins#find-plugins-you-no-longer-use) (source: references)
- [Claude Code documentation: Extend Claude Code – Understand how features load](<https://code.claude.com/docs/en/features-overview#understand-how-features-load>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

# Question 10

## Situation

A team’s large TypeScript monorepo sessions spend many tokens on grep searches and reading several candidate files, while its 600-line CLAUDE.md includes detailed monthly database-migration and release procedures.

Verification: **SUPPORTED** (100/100)

## Solution

Install a code intelligence plugin for TypeScript to navigate symbols with go-to-definition instead of grepping and reading candidate files, and move the migration and release procedures from CLAUDE.md into skills that load only when invoked while keeping CLAUDE.md to the essentials.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- TypeScript monorepo
- grep searches
- go-to-definition
- language servers
- type errors

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- code intelligence plugin
- CLAUDE.md
- skills
- context

Verification: **SUPPORTED** (95/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Install a code intelligence plugin for typed languages. | `DOCUMENTATION_GUIDANCE` |
| Move specialized instructions such as database migrations into skills, which load on demand only when invoked. | `DOCUMENTATION_GUIDANCE` |
| Keep CLAUDE.md under 200 lines with only essentials. | `DOCUMENTATION_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Code documentation: Manage costs effectively – Install code intelligence plugins for typed languages](https://code.claude.com/docs/en/costs#install-code-intelligence-plugins-for-typed-languages) (source: references)
- [Claude Code documentation: Manage costs effectively – Move instructions from CLAUDE.md to skills](https://code.claude.com/docs/en/costs#move-instructions-from-claude-md-to-skills) (source: references)
- [Claude Code documentation: Manage costs effectively – Reduce token usage](https://code.claude.com/docs/en/costs#reduce-token-usage) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

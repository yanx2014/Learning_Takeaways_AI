# Question 21

## Situation

A 650-line root CLAUDE.md loads all conventions into every session despite SQL migrations, Python data jobs, and YAML deployment files being interleaved across six service directories.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Keep universal project guidance in the root CLAUDE.md and create centrally maintained .claude/rules/ files with YAML paths frontmatter and extension-based patterns so each convention loads only when Claude reads, writes, or edits a matching file.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- SQL
- Python
- YAML
- file types
- extension-based patterns

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- CLAUDE.md
- .claude/rules/
- YAML paths frontmatter
- path-scoped rule
- context

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Create .claude/rules/ files with YAML paths frontmatter so Claude loads each convention only for matching file types. | `DOCUMENTATION_GUIDANCE` |
| Use extension-based patterns so one centrally maintained rule applies wherever a matching file appears. | `DOCUMENTATION_BASED_PRACTICE` |
| Keep universal project guidance in the root CLAUDE.md. | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: How Claude remembers your project – Path-specific rules](https://code.claude.com/docs/en/memory#path-specific-rules) (source: references)
- [Claude Code documentation: How Claude remembers your project – Choose where to put CLAUDE.md files](https://code.claude.com/docs/en/memory#choose-where-to-put-claude-md-files) (source: references)
- [Claude Code documentation: How Claude remembers your project – Import additional files](<https://code.claude.com/docs/en/memory#import-additional-files>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 2 supported, 4 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

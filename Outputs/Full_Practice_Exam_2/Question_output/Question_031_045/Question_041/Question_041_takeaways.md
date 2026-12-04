# Question 41

## Situation

A major dependency update renamed an MCP tool and broke a shared Claude Code plugin across every repository, exposing a need for reproducible installs and deliberate upgrades.

Verification: **SUPPORTED** (100/100)

## Solution

Declare each dependency in plugin.json with a semver range such as ~2.1.0, tag releases so the range resolves to tested versions, and widen the range only after testing the new major version.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## CS Concepts

- plugin dependencies
- semver range
- version constraint
- tagged release
- reproducible installs

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- None

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Declare each dependency in plugin.json with a semver range such as ~2.1.0. | `DOCUMENTATION_BASED_PRACTICE` |
| Tag releases so the range resolves to tested versions. | `PRACTICAL_GUIDANCE` |
| Widen the range only after testing the new major version. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Code documentation: Plugin dependencies – Declare a dependency with a version constraint](https://code.claude.com/docs/en/plugin-dependencies#declare-a-dependency-with-a-version-constraint) (source: explanation, references)
- [Claude Code documentation: Plugin dependencies – How a constraint resolves against tags](https://code.claude.com/docs/en/plugin-dependencies#how-a-constraint-resolves-against-tags) (source: references)
- [Claude Code documentation: Plugin dependencies – Confirm the resolved version](https://code.claude.com/docs/en/plugin-dependencies#confirm-the-resolved-version) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 2 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

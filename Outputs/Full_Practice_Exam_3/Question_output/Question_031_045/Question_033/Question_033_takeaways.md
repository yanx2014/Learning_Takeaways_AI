# Question 33

## Situation

A single commit changes authentication, logging, and database access together, making an integration test failure hard to isolate and preventing a revert that preserves the desired logging improvements.

Verification: **SUPPORTED** (100/100)

## Solution

Ask Claude Code to redo the work as separate commits, with one behavior-preserving change per concern and focused tests, so failures can be isolated and each change reverted on its own.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- authentication
- logging
- database access
- integration test
- bisecting
- behavior-preserving change
- focused tests

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- success criteria

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Redo the work as separate commits, with one behavior-preserving change per concern and focused tests. | `PRACTICAL_GUIDANCE` |
| Use focused tests as concrete success criteria for each step. | `ANTHROPIC_RECOMMENDATION` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Define success criteria and build evaluations – Define your success criteria](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#define-your-success-criteria) (source: explanation)
- [Claude Code documentation: Best practices – Give Claude a way to verify its work](<https://code.claude.com/docs/en/best-practices#give-claude-a-way-to-verify-its-work>) (source: references)
- [Claude Code documentation: Common workflows – Refactor code](<https://code.claude.com/docs/en/common-workflows#refactor-code>) (source: references)
- [Claude Code documentation: Best practices – Rewind with checkpoints](<https://code.claude.com/docs/en/best-practices#rewind-with-checkpoints>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

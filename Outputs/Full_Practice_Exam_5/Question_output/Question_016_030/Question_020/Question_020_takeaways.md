# Question 20

## Situation

An unattended Claude Code session opened a pull request for a rate-limiter feature, but its own tests alone do not provide a dependable review.

Verification: **SUPPORTED** (98/100)

## Solution

Have Claude iterate against independent checks such as the existing test suite and build before opening the pull request, then have a subagent review the diff in a fresh context against the plan and requirements, followed by human review of its findings and the diff.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## CS Concepts

- rate-limiter
- test suite
- build
- diff

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- independent checks
- fresh context
- adversarial review

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Give Claude a way to verify its work with a test suite, build, or another pass-or-fail check, and have it iterate until the check passes. | `ANTHROPIC_RECOMMENDATION` |
| Use the existing test suite and build, not only tests written in the same session, to provide an independent signal. | `DOCUMENTATION_BASED_PRACTICE` |
| Before treating a task as done, have a subagent review the diff in a fresh context against the plan and criteria. | `DOCUMENTATION_GUIDANCE` |
| Complete a human review of the subagent's findings and the diff. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Code documentation: Best practices for Claude Code – Give Claude a way to verify its work](https://code.claude.com/docs/en/best-practices#give-claude-a-way-to-verify-its-work) (source: references)
- [Claude Code documentation: Best practices for Claude Code – Add an adversarial review step](https://code.claude.com/docs/en/best-practices#add-an-adversarial-review-step) (source: references)
- [Claude Code documentation: Best practices for Claude Code – Avoid common failure patterns](<https://code.claude.com/docs/en/best-practices#avoid-common-failure-patterns>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 2 supported, 4 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

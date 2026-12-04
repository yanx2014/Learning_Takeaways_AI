# Question 7

## Situation

Modernizing a widely used authentication module spanning about forty files risks silently changing security behavior in a large patch that reviewers cannot approve unless they can review it in pieces.

Verification: **SUPPORTED** (98/100)

## Solution

Explore and plan in plan mode first, then implement in bounded steps, each with its own commit and with tests that Claude runs after each step to verify security behavior.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- authentication module
- security behavior
- commit

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- plan mode
- tests that Claude runs after each step

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Explore and plan before coding, using plan mode to separate research from implementation. | `ANTHROPIC_RECOMMENDATION` |
| Implement in bounded steps, each with its own commit. | `PRACTICAL_GUIDANCE` |
| Give Claude tests it can run after each step to verify that security behavior is unchanged. | `PRACTICAL_GUIDANCE` |
| Provide reviewers with small, tested changes they can approve one at a time. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Best practices – Explore first, then plan, then code](https://code.claude.com/docs/en/best-practices#explore-first-then-plan-then-code) (source: references)
- [Claude Code documentation: Best practices – Give Claude a way to verify its work](https://code.claude.com/docs/en/best-practices#give-claude-a-way-to-verify-its-work) (source: references)
- [Claude Code documentation: Common workflows – Refactor code](https://code.claude.com/docs/en/common-workflows#refactor-code) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

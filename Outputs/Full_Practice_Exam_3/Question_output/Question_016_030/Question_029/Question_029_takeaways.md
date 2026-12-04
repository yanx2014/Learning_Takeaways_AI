# Question 29

## Situation

A developer needs to fix an urgent production bug in parallel with a Claude Code refactor without colliding file edits and return to the refactor by name.

Verification: **SUPPORTED** (100/100)

## Solution

Name the refactor session, then start a second, isolated session with claude --worktree for the bug fix on its own separate branch.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- Git worktrees
- branch
- checkout

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- isolated parallel session
- context
- Naming the refactor session

Verification: **SUPPORTED** (90/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Name the refactor session, then start a second, isolated session with claude --worktree for the bug fix, working on its own separate branch | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Common workflows – Run parallel sessions with worktrees](https://code.claude.com/docs/en/common-workflows#run-parallel-sessions-with-worktrees) (source: references)
- [Claude Code documentation: Manage sessions – Name your sessions](https://code.claude.com/docs/en/sessions#name-your-sessions) (source: references)
- [Claude Code documentation: Manage sessions – Resume by session ID or name](https://code.claude.com/docs/en/sessions#resume-by-session-id-or-name) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (90/100): Fields: 6 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

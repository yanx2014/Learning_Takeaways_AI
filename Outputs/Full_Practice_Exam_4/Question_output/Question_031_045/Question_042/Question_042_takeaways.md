# Question 42

## Situation

An analyst wants Claude to explore an alternative root-cause hypothesis from the current point while keeping the original line of investigation available to resume later.

Verification: **SUPPORTED** (100/100)

## Solution

Resume the saved session with fork_session enabled, capture the fork's new session ID from the result message, store it alongside the original, and resume either ID later as needed.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- session ID
- file checkpointing

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Agentic Engineering Concepts

- Claude Agent SDK
- fork_session
- Forking

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use file checkpointing if file edits also need to be reverted. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Work with sessions – Fork to explore alternatives](https://code.claude.com/docs/en/agent-sdk/sessions#fork-to-explore-alternatives) (source: references)
- [Claude Code documentation: Work with sessions – Resume by ID](https://code.claude.com/docs/en/agent-sdk/sessions#resume-by-id) (source: references)
- [Claude Code documentation: Work with sessions – Continue, resume, and fork](https://code.claude.com/docs/en/agent-sdk/sessions#continue-resume-and-fork) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

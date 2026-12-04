# Question 33

## Situation

Claude Code can write secrets copied from logs to configuration files before a PostToolUse secret scanner runs.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Use a PreToolUse hook on Write and Edit to scan proposed content and block matches with exit code 2 and a reason on stderr, or a deny decision.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- exit code 2
- stderr
- JSON

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- PostToolUse
- PreToolUse
- Write
- Edit
- permissionDecision
- permissionDecisionReason

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Move the scanner to a PreToolUse hook on Write and Edit that checks the proposed content and blocks matches by exiting with code 2 and a reason on stderr, or with a deny decision. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Hooks reference – Exit code 2 behavior per event](https://code.claude.com/docs/en/hooks#exit-code-2-behavior-per-event) (source: references)
- [Claude Code documentation: Hooks reference – PreToolUse decision control](https://code.claude.com/docs/en/hooks#pretooluse-decision-control) (source: references)
- [Claude Code documentation: Hooks reference – PostToolUse decision control](https://code.claude.com/docs/en/hooks#posttooluse-decision-control) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 2 supported, 4 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

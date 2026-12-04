# Question 53

## Situation

A Claude Code workflow can run destructive production commands despite broad permission modes or mistaken user approval, and Claude needs to know why a command was stopped.

Verification: **SUPPORTED** (100/100)

## Solution

Add a PreToolUse hook on the Bash tool to inspect each command and its target environment before execution, match destructive patterns against production, and return a deny decision with a reason naming the blocked pattern so Claude can choose a safer action.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- shell commands
- matching destructive patterns

Verification: **SUPPORTED** (90/100)

## Agentic Engineering Concepts

- PreToolUse hook
- permission-mode checks
- bypassPermissions mode
- deny decision with a reason

Verification: **SUPPORTED** (95/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Add a PreToolUse hook on the Bash tool that inspects each command and its target environment before it runs, matching destructive patterns against production | `PRACTICAL_GUIDANCE` |
| Have the hook return a deny decision with a reason that names the blocked pattern, so Claude can choose a safer action instead | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Automate actions with hooks – Hooks and permission modes](https://code.claude.com/docs/en/hooks-guide#hooks-and-permission-modes) (source: references)
- [Claude Code documentation: Automate actions with hooks – Block edits to protected files](https://code.claude.com/docs/en/hooks-guide#block-edits-to-protected-files) (source: references)
- [Claude Code documentation: Automate actions with hooks – Structured JSON output](https://code.claude.com/docs/en/hooks-guide#structured-json-output) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (90/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

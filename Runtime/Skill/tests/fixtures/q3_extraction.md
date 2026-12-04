# Question 3

An infrastructure team uses the Claude Agent SDK to update Terraform files for a network change. Engineers must review Claude's proposed approach before any file is edited, and once they approve it, the same session should continue and apply the edits without prompting for each file.
Which two configuration choices fit? (Select two)

## Correct answer(s)

- After the engineers approve the plan, call setPermissionMode with acceptEdits so that later file edits in the same session are approved without prompting
- Start the query in plan mode, so that Claude explores the repository and proposes its approach without editing any source files while the engineers review the proposal first

## Explanation

Start the query in plan mode, so that Claude explores the repository and proposes its approach without editing any source files while the engineers review the proposal first

In plan mode, Claude explores the codebase and produces a plan without editing source files. Read-only tools run as they would in default mode, and file edits are never auto-approved; they go through the canUseTool callback instead.

Anthropic recommends plan mode for exactly this case: Claude proposes changes without executing them, so people can approve the approach before anything is modified. Claude can also ask clarifying questions before it finalizes the plan.

That review step is where engineers confirm the network change is safe.

After the engineers approve the plan, call setPermissionMode with acceptEdits so that later file edits in the same session are approved without prompting

The permission mode can be changed while a session is active by calling setPermissionMode in TypeScript or set_permission_mode in Python.

The new mode applies immediately to all later tool requests.

The documentation describes starting restrictive and loosening permissions as trust builds, such as switching to acceptEdits after reviewing Claude's initial approach. The session keeps its full context, so the approved plan carries straight into implementation.

## Links

- [Claude Code documentation: Configure permissions – Plan mode (plan)](https://code.claude.com/docs/en/agent-sdk/permissions#plan-mode-plan) (references)
- [Claude Code documentation: Configure permissions – Set permission mode](https://code.claude.com/docs/en/agent-sdk/permissions#set-permission-mode) (references)
- [Claude Code documentation: Configure permissions – Available modes](https://code.claude.com/docs/en/agent-sdk/permissions#available-modes) (references)
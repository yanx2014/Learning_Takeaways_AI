# Question 5

## Situation

A platform team is evaluating for all 300 developers a third-party Claude Code plugin from a community marketplace that bundles hooks and an MCP server, asks for broad filesystem access, and requires evidence of what it will run before reaching any developer's machine.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

The team should check the marketplace source, review the components the plugin installs and its source code, approve a pinned version, and enforce the allowed marketplace sources through managed settings for all developers.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- filesystem access
- source code
- pinned version
- artifact

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- Claude Code plugin
- hooks
- MCP server
- Claude's context
- managed settings
- marketplace sources

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Review a plugin before installing it. | `ANTHROPIC_RECOMMENDATION` |
| Review where the marketplace comes from, which components the plugin installs, and the plugin's source code. | `DOCUMENTATION_GUIDANCE_AND_ANTHROPIC_RECOMMENDATION` |
| Approve a specific version for security sign-off. | `PRACTICAL_GUIDANCE` |
| Enforce the allowed marketplace sources through managed settings for all developers. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Plugin security and trust – Understand what a plugin can do](https://code.claude.com/docs/en/plugins/security#understand-what-a-plugin-can-do) (source: references)
- [Claude Code documentation: Plugin security and trust – Review a plugin before you install](https://code.claude.com/docs/en/plugins/security#review-a-plugin-before-you-install) (source: references)
- [Claude Code documentation: Plugin security and trust – Enforce plugin controls for your organization](https://code.claude.com/docs/en/plugins/security#enforce-plugin-controls-for-your-organization) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 3 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

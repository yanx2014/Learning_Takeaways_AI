# Question 42

## Situation

Most developers still run an old security-review plugin with a false-negative bug despite a published fix, while official marketplace plugins update automatically on the same machines.

Verification: **SUPPORTED** (100/100)

## Solution

Auto-update is off by default for third-party marketplaces, so enable it for this marketplace in the /plugin Marketplaces tab to receive future fixes, or update the plugin immediately with claude plugin update <plugin>@<marketplace> or Update now in /plugin.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- Auto-update
- false-negative bug

Verification: **NEEDS_HUMAN_REVIEW** (75/100)

## Agentic Engineering Concepts

- None

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Enable auto-update for the marketplace from the Marketplaces tab in /plugin to receive future fixes without manual steps. | `DOCUMENTATION_BASED_PRACTICE` |
| To get the fix immediately, run claude plugin update <plugin>@<marketplace> or select Update now in /plugin. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Install and manage plugins – Keep plugins updated](https://code.claude.com/docs/en/discover-plugins#keep-plugins-updated) (source: references)
- [Claude Code documentation: Install and manage plugins – Turn auto-update on or off for a marketplace](https://code.claude.com/docs/en/discover-plugins#turn-auto-update-on-or-off-for-a-marketplace) (source: references)
- [Claude Code documentation: Install and manage plugins – Update plugins now](https://code.claude.com/docs/en/discover-plugins#update-plugins-now) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (75/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

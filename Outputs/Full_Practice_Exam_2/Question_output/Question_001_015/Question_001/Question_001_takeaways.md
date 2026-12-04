# Question 1

## Situation

A developer's Claude Code sessions use a different model from the team's committed choice for unknown reasons, and the team needs a choice individuals cannot override.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Run /status to see which settings files loaded, look for an override in the developer's local or command-line settings, and set the model in managed settings if it must be enforced.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- Claude Code settings
- model
- settings merge across scopes
- /status
- managed settings

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Run /status to see which settings files loaded. | `PRACTICAL_GUIDANCE` |
| Look for an override in the developer's local or command-line settings. | `PRACTICAL_GUIDANCE` |
| Set the model in managed settings if it must be enforced. | `PRACTICAL_GUIDANCE` |
| Keep the team's committed settings as defaults for everything that does not need enforcement. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Settings files and precedence – Settings precedence](https://code.claude.com/docs/en/settings#settings-precedence) (source: references)
- [Claude Code documentation: Settings files and precedence – Confirm what loaded](https://code.claude.com/docs/en/settings#confirm-what-loaded) (source: references)
- [Claude Code documentation: Debug your configuration – Check resolved settings](https://code.claude.com/docs/en/debug-your-config#check-resolved-settings) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 3 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

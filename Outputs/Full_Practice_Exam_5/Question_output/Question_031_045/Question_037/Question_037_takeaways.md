# Question 37

## Situation

A team-wide documentation-linting plugin slows one developer's sessions on an unrelated prototype, while teammates and the shared configuration must remain unaffected.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Choose Uninstall for the plugin and pick Disable for me to write false for that plugin in the local .claude/settings.local.json, leaving the shared file and teammates unaffected.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- .claude/settings.json
- .claude/settings.local.json

Verification: **UNSUPPORTED** (35/100)

## Agentic Engineering Concepts

- documentation-linting plugin
- Disable for me

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Choose Uninstall for the plugin and pick Disable for me. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Install and manage plugins – Uninstall a plugin the project enables](https://code.claude.com/docs/en/discover-plugins#uninstall-a-plugin-the-project-enables) (source: references)
- [Claude Code documentation: Settings files and precedence – Keep personal settings out of a repository](https://code.claude.com/docs/en/settings#keep-personal-settings-out-of-a-repository) (source: references)
- [Claude Code documentation: Install and manage plugins – See what an installed plugin adds to your sessions](https://code.claude.com/docs/en/discover-plugins#see-what-an-installed-plugin-adds-to-your-sessions) (source: references)

## Overall Verification

**FAIL** (35/100): Fields: 2 supported, 2 needing review, 1 unsupported/quotation-not-found; verification status: FAIL; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

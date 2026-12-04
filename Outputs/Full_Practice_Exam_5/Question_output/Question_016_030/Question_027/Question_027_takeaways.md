# Question 27

## Situation

After a new Opus release, 300 developers using Claude Code through Amazon Bedrock received inconsistent model versions.

Verification: **SUPPORTED** (100/100)

## Solution

Pin the approved Bedrock model IDs with the ANTHROPIC_DEFAULT model environment variables in managed settings, and update the pins deliberately.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- environment variables
- model IDs

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- pin model versions
- aliases
- fallback
- managed settings

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Pin model versions before rolling out to users. | `ANTHROPIC_RECOMMENDATION` |
| Update the pins deliberately after evaluation. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Code documentation: Model configuration – Pin models for third-party deployments](https://code.claude.com/docs/en/model-config#pin-models-for-third-party-deployments) (source: references)
- [Claude Code documentation: Model configuration – Environment variables](https://code.claude.com/docs/en/model-config#environment-variables) (source: references)
- [Claude Code documentation: Settings files and precedence – Organization settings override everything](https://code.claude.com/docs/en/settings#organization-settings-override-everything) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

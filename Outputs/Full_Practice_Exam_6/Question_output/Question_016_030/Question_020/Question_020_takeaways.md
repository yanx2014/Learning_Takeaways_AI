# Question 20

## Situation

Claude Code permission rules deployed through MDM on developer laptops do not apply to Claude Code cloud sessions in Anthropic-hosted environments, although the policy must cover both kinds of session.

Verification: **SUPPORTED** (100/100)

## Solution

Configure the same rules as server-managed settings in the claude.ai admin console, which cloud sessions receive, and keep the MDM file for its stronger protection on laptops.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- MDM

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- Claude Code permission rules
- server-managed settings
- Endpoint-managed settings

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Configure the same rules as server-managed settings in the claude.ai admin console and keep the MDM file on laptops. | `DOCUMENTATION_GUIDANCE` |
| Run /status in each kind of session to confirm which managed source applies and that the rules are in force. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Configure server-managed settings – Choose between server-managed and endpoint-managed settings](https://code.claude.com/docs/en/server-managed-settings#choose-between-server-managed-and-endpoint-managed-settings) (source: references)
- [Claude Code documentation: Settings files and precedence – Settings in cloud sessions](https://code.claude.com/docs/en/settings#settings-in-cloud-sessions) (source: references)
- [Claude Code documentation: Settings files and precedence – Check what your organization enforces](https://code.claude.com/docs/en/settings#check-what-your-organization-enforces) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (95/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

# Question 17

## Situation

Claude Code relies on unauthenticated GitHub API calls that often hit rate limits and pull large JSON responses into the session because the gh CLI is not installed.

Verification: **SUPPORTED** (100/100)

## Solution

Install and authenticate the gh CLI and tell Claude to use it, as CLI tools are the most context-efficient way to work with external services.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- GitHub API
- rate limits
- JSON responses
- --help output

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- Claude Code

Historical verification of previous classification: Verification: **SUPPORTED** (95/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Install and authenticate the gh CLI. | `PRACTICAL_GUIDANCE` |
| Tell Claude to use CLI tools such as gh when working with external services. | `DOCUMENTATION_GUIDANCE_AND_ANTHROPIC_RECOMMENDATION` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Best practices for Claude Code – Use CLI tools](https://code.claude.com/docs/en/best-practices#use-cli-tools) (source: references)
- [Claude Code documentation: Best practices for Claude Code – Configure your environment](https://code.claude.com/docs/en/best-practices#configure-your-environment) (source: references)
- [Claude Code documentation: Common workflows – Create pull requests](https://code.claude.com/docs/en/common-workflows#create-pull-requests) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (88/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

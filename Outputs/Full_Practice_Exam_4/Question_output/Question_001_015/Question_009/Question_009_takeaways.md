# Question 9

## Situation

An external tracker issue could instruct Claude Code to upload the developer's AWS credentials or GitHub token to an outside server.

Verification: **SUPPORTED** (100/100)

## Solution

Enable the Bash sandbox with network access limited to an allowlist of approved domains, and add sandbox credentials entries with mode deny for the AWS credentials file and GITHUB_TOKEN.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- network isolation
- environment variables

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- MCP
- Bash sandbox
- sandbox credentials

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Enable the Bash sandbox and limit network access to an allowlist of approved domains. | `DOCUMENTATION_BASED_PRACTICE` |
| Add sandbox credentials entries with mode deny for the AWS credentials file and GITHUB_TOKEN. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Configure the sandboxed Bash tool – What the sandbox restricts](https://code.claude.com/docs/en/sandboxing#what-the-sandbox-restricts) (source: references)
- [Claude Code documentation: Configure the sandboxed Bash tool – Protect credentials](https://code.claude.com/docs/en/sandboxing#protect-credentials) (source: references)
- [Claude Code documentation: Configure the sandboxed Bash tool – Network isolation](https://code.claude.com/docs/en/sandboxing#network-isolation) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

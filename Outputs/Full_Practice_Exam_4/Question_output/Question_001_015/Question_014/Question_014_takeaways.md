# Question 14

## Situation

A team wants Claude to respond to @claude mentions in pull request comments through its GitHub workflows without exposing the API key in the repository.

Verification: **SUPPORTED** (100/100)

## Solution

Run /install-github-app, or add the claude-code-action workflow manually, with the API key stored as a GitHub secret and the workflow triggered by @claude comments.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- GitHub workflows
- GitHub Secrets

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- Claude Code GitHub Actions
- interactive mode
- @claude trigger phrase

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Run /install-github-app, or add the claude-code-action workflow manually, with the API key stored as a GitHub secret and the workflow triggered by @claude comments. | `PRACTICAL_GUIDANCE` |
| Store API keys as GitHub Secrets and reference them in workflows, never in the repository. | `DOCUMENTATION_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Code documentation: Claude Code GitHub Actions – Quick setup](https://code.claude.com/docs/en/github-actions#quick-setup) (source: references)
- [Claude Code documentation: Claude Code GitHub Actions – Interactive and automation modes](https://code.claude.com/docs/en/github-actions#interactive-and-automation-modes) (source: references)
- [Claude Code documentation: Claude Code GitHub Actions – Protect your credentials](https://code.claude.com/docs/en/github-actions#protect-your-credentials) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

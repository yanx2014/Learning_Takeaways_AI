# Question 45

## Situation

Company policy requires the agent runtime, its shell, and its working files to stay inside the company's Azure subscription, while engineers prefer an Anthropic-hosted runtime.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Self-host the agent runtime and working files in the company's Azure subscription, automate provisioning and routine maintenance to reduce overhead, and use the approved Claude endpoint for inference.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- subprocess
- shell
- working directory
- local disk
- container
- inference

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- agent runtime
- Agent SDK
- session transcripts
- agent harness

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Self-host the agent runtime and working files in the company's Azure subscription, automate provisioning and routine maintenance to reduce overhead, and use the approved Claude endpoint for inference | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Hosting the Agent SDK – The subprocess model](https://code.claude.com/docs/en/agent-sdk/hosting#the-subprocess-model) (source: references)
- [Claude Code documentation: Hosting the Agent SDK – Provision the container](https://code.claude.com/docs/en/agent-sdk/hosting#provision-the-container) (source: references)
- [Claude Code documentation: Hosting the Agent SDK – Auth and secrets](<https://code.claude.com/docs/en/agent-sdk/hosting#auth-and-secrets>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

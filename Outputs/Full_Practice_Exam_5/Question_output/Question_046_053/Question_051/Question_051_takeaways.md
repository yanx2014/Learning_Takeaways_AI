# Question 51

## Situation

An engineering company must run its code-migration agent in its existing Kubernetes cluster with operations owning the runtime, while users need to resume interrupted migrations the next day.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Host the Claude Agent SDK in the company's Kubernetes cluster, with operations owning the runtime and one subprocess per session in its own container, and mirror transcripts to durable storage with a SessionStore adapter so migrations can be resumed by session ID the next day, even on a different pod.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- Kubernetes cluster
- private package mirrors
- custom observability sidecars
- internal identity controls
- subprocess
- container
- local disk
- durable storage
- restart or rescheduling

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- Claude Agent SDK
- transcripts
- SessionStore adapter
- resumed by session ID

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Host the Claude Agent SDK in the company's cluster, one subprocess per session in its own container. | `PRACTICAL_GUIDANCE` |
| Mirror transcripts to durable storage with a SessionStore adapter for resume. | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Hosting the Agent SDK – The subprocess model](https://code.claude.com/docs/en/agent-sdk/hosting#the-subprocess-model) (source: references)
- [Claude Code documentation: Hosting the Agent SDK – Session and state persistence](https://code.claude.com/docs/en/agent-sdk/hosting#session-and-state-persistence) (source: references)
- [Claude Code documentation: Persist sessions to external storage – Resume from the store](https://code.claude.com/docs/en/agent-sdk/session-storage#resume-from-the-store) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 3 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

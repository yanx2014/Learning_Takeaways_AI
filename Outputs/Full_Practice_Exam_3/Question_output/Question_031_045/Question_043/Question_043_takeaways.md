# Question 43

## Situation

A market-research agent runs across container replacements, while analysts need to continue investigations and base recommendations only on verified findings with sources.

Verification: **SUPPORTED** (100/100)

## Solution

Configure a SessionStore adapter to mirror transcripts to durable storage and resume each investigation by its session ID after a deploy, while storing verified findings and their source metadata in an external database and loading only the records needed for a recommendation.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- durable storage
- external database
- session ID

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- SessionStore adapter
- session transcripts
- verified findings
- source metadata

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Configure a SessionStore adapter that mirrors transcripts to durable storage, and resume each investigation by its session ID after a deploy has replaced the container. | `PRACTICAL_GUIDANCE` |
| Store verified findings and their source metadata in an external database, and load only the records needed when a recommendation is produced. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Persist sessions to external storage – The SessionStore interface](https://code.claude.com/docs/en/agent-sdk/session-storage#the-sessionstore-interface) (source: references)
- [Claude Code documentation: Persist sessions to external storage – Resume from the store](https://code.claude.com/docs/en/agent-sdk/session-storage#resume-from-the-store) (source: references)
- [Claude Code documentation: Hosting the Agent SDK – Session and state persistence](https://code.claude.com/docs/en/agent-sdk/hosting#session-and-state-persistence) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

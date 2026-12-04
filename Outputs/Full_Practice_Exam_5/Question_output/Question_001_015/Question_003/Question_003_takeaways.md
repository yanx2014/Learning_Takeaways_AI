# Question 3

## Situation

A research assistant using the Claude API must keep working during an outage by failing over to Claude in Amazon Bedrock.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Inventory each feature, check Bedrock support, design fallbacks using inline documents, its own search, and real-time requests, then test failover before relying on it.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- real-time requests

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- server-side web search
- failover

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Inventory each feature and check it against Bedrock's support. | `DOCUMENTATION_BASED_PRACTICE` |
| Design fallback paths using inline documents, its own search, and real-time requests. | `DOCUMENTATION_BASED_PRACTICE` |
| Test failover before relying on it. | `PRACTICAL_GUIDANCE` |
| Document which capabilities degrade during failover to set expectations for users and support teams. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Claude on Amazon Bedrock – Features not supported](https://platform.claude.com/docs/en/build-with-claude/claude-on-amazon-bedrock#features-not-supported) (source: references)
- [Claude Platform documentation: Claude on Amazon Bedrock – API model IDs](<https://platform.claude.com/docs/en/build-with-claude/claude-on-amazon-bedrock#api-model-ids>) (source: references)
- [Claude Platform documentation: Claude on Amazon Bedrock – Supported feature highlights](<https://platform.claude.com/docs/en/build-with-claude/claude-on-amazon-bedrock#supported-feature-highlights>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 3 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

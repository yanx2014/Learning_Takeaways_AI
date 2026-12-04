# Question 45

## Situation

A Claude Haiku 5.5 support summarizer sends 80,000- to 140,000-token prompts, mostly cache reads, but many requests incur higher per-token prices despite finance expecting base pricing.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Claude Haiku 5.5 charges higher rates when a prompt exceeds 100,000 tokens, counting cache reads and cache writes, while Claude Sonnet 5.5 uses standard pricing across its context window.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- context window
- prompt length
- cache reads
- cache writes

Verification: **SUPPORTED** (90/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Include both per-token prices when comparing Claude Haiku 5.5 and Claude Sonnet 5.5. | `PRACTICAL_GUIDANCE` |
| Compare the two options on real traffic. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Pricing – Long context pricing](https://platform.claude.com/docs/en/about-claude/pricing#long-context-pricing) (source: references)
- [Claude Platform documentation: Pricing – Model pricing](https://platform.claude.com/docs/en/about-claude/pricing#model-pricing) (source: references)
- [Claude Platform documentation: Pricing – Prompt caching](https://platform.claude.com/docs/en/about-claude/pricing#prompt-caching) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

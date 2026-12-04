# Question 28

## Situation

Finance sees Opus spending spike on some days despite similar request counts and token totals.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Group usage by speed and model in the Usage and Cost API and check usage.speed in responses to determine whether premium-priced fast mode explains the spikes.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- API
- usage.speed

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- fast mode

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Group usage by speed and model and check usage.speed in responses to determine whether fast-mode traffic explains the spikes. | `DOCUMENTATION_BASED_PRACTICE` |
| If fast mode explains the spikes, limit it to demos that genuinely need it. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Fast mode – Checking which speed was used](https://platform.claude.com/docs/en/build-with-claude/fast-mode#checking-which-speed-was-used) (source: references)
- [Claude Platform documentation: Usage and Cost API – Fast mode](https://platform.claude.com/docs/en/manage-claude/usage-cost-api#fast-mode) (source: references)
- [Claude Platform documentation: Pricing – Fast mode pricing](https://platform.claude.com/docs/en/about-claude/pricing#fast-mode-pricing) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

# Question 28

## Situation

A claims service on Claude Opus 5.5 receives 400 errors before generation and needs reasoning followed by a schema-conformant approve_claim call.

Verification: **SUPPORTED** (100/100)

## Solution

Remove temperature, set tool_choice to auto, enable strict tool use on approve_claim, and prompt Claude when to call the tool after reasoning.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- schema-conformant

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- tool_choice
- strict tool use
- Forced tool use

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Remove the temperature setting. | `DOCUMENTATION_BASED_PRACTICE` |
| Steer behavior that depended on low temperature through the prompt and validate it in code. | `PRACTICAL_GUIDANCE` |
| Use tool_choice auto with strict tool use or structured outputs. | `DOCUMENTATION_GUIDANCE` |
| State in the prompt when Claude should call approve_claim after reasoning. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Building with thinking – Sampling parameters](https://platform.claude.com/docs/en/build-with-claude/thinking#sampling-parameters) (source: references)
- [Claude Platform documentation: Building with thinking – Response prefill and forced tool use](https://platform.claude.com/docs/en/build-with-claude/thinking#response-prefill-and-forced-tool-use) (source: references)
- [Claude Platform documentation: Errors – Forced tool use not supported](https://platform.claude.com/docs/en/api/errors#forced-tool-use-not-supported) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

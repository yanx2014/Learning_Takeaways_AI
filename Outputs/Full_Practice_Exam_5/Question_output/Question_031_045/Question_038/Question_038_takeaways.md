# Question 38

## Situation

A publishing team needs Claude to check image metadata before articles go live, but an available built-in tool lacks a required licensing-field check, and the team must maintain its chosen approach.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Compare supported extension options with a custom implementation, including the missing licensing check and ongoing maintenance costs, then choose the approach that satisfies the complete functional requirement.

Verification: **UNSUPPORTED** (60/100)

## CS Concepts

- image metadata
- testing

Verification: **SUPPORTED** (90/100)

## Agentic Engineering Concepts

- supported extension points
- clear, well-scoped tools

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Compare supported extension options with a custom implementation, including the missing licensing check and ongoing maintenance costs, and choose an approach that satisfies the complete functional requirement. | `PRACTICAL_GUIDANCE` |
| Verify the built-in tool's actual capabilities and supported extension points rather than assuming a near match is sufficient. | `PRACTICAL_GUIDANCE` |
| If an extension cannot implement the check reliably, consider a custom tool and include its definition, testing, and ongoing maintenance in the comparison. | `PRACTICAL_GUIDANCE` |
| Whichever option wins, present one clearly described capability to Claude. | `ANTHROPIC_RECOMMENDATION` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Extend Claude Code – Compare similar features](https://code.claude.com/docs/en/features-overview#compare-similar-features) (source: references)
- [Claude Platform documentation: Define tools – Best practices for tool definitions](https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools#best-practices-for-tool-definitions) (source: references)
- [Anthropic Engineering: Writing effective tools for AI agents—using AI agents](https://www.anthropic.com/engineering/writing-tools-for-agents) (source: references)

## Overall Verification

**FAIL** (60/100): Fields: 2 supported, 2 needing review, 1 unsupported/quotation-not-found; verification status: FAIL; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

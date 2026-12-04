# Question 25

## Situation

A hardcoded table of model token limits and supported server tools becomes outdated when new models are released, causing rejected requests.

Verification: **SUPPORTED** (100/100)

## Solution

Query the Models API at run time and read each model's max_input_tokens, max_tokens, and capabilities object, including server_tools support, to determine which features to enable.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- token limits
- model IDs

Verification: **NEEDS_HUMAN_REVIEW** (75/100)

## Agentic Engineering Concepts

- Models API
- capabilities object
- server_tools
- web search
- code execution

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Query the Models API and read each model's max_input_tokens, max_tokens, and capabilities object to decide which features to enable. | `DOCUMENTATION_GUIDANCE` |
| Read fields like line from the API rather than inferring them from model IDs. | `ANTHROPIC_RECOMMENDATION` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Models overview – Using the Models API](https://platform.claude.com/docs/en/about-claude/models/overview#using-the-models-api) (source: references)
- [Claude Platform documentation: Models overview – Compare models](<https://platform.claude.com/docs/en/about-claude/models/overview#latest-models-comparison>) (source: references)
- [Claude Platform documentation: Choosing the right model – Establish key criteria](<https://platform.claude.com/docs/en/about-claude/models/choosing-a-model#establish-key-criteria>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (75/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

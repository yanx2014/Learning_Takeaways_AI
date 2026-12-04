# Question 49

## Situation

A benefits agency must migrate a stable Claude extraction service to Claude in Amazon Bedrock without risking regressions that could affect thousands of applications.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Before cutover, check each feature against Bedrock's supported-feature list and redesign around gaps in structured outputs, the Files API, and the Message Batches API; run the existing evaluation set against the Bedrock deployment using the platform's model ID and compare quality before moving traffic.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- structured outputs

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- evaluation set

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Check each feature the service uses against Bedrock's supported-feature list and redesign around gaps. | `DOCUMENTATION_BASED_PRACTICE` |
| Validate JSON in code and send documents inline as examples of redesigning around gaps. | `PRACTICAL_GUIDANCE` |
| Run the existing evaluation set against the Bedrock deployment with the platform's model ID and compare quality before moving traffic. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Claude in Amazon Bedrock – Features not supported](https://platform.claude.com/docs/en/build-with-claude/claude-in-amazon-bedrock#features-not-supported) (source: references)
- [Claude Platform documentation: Claude in Amazon Bedrock – Supported models](https://platform.claude.com/docs/en/build-with-claude/claude-in-amazon-bedrock#supported-models) (source: references)
- [Claude Platform documentation: Define success criteria and build evaluations – Build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#build-evaluations) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

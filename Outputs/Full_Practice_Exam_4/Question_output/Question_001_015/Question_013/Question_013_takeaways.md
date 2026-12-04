# Question 13

## Situation

Prohibited identifiers and phrases have reached visitors through automatically published exhibition notes.

Verification: **SUPPORTED** (100/100)

## Solution

Apply deterministic policy checks to generated notes and block prohibited text before visitors receive any response.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- keyword filters
- regular expressions
- text processing

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- None

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Apply deterministic policy checks to generated notes and block prohibited text before visitors receive any response. | `PRACTICAL_GUIDANCE` |
| Maintain and test the checks as the restricted list changes. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Reduce prompt leak – Strategies to reduce prompt leak](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-prompt-leak#strategies-to-reduce-prompt-leak) (source: references)
- [Claude Platform documentation: Mitigate jailbreaks and prompt injections – Continuous monitoring](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks#continuous-monitoring) (source: references)
- [Claude Platform documentation: Mitigate jailbreaks and prompt injections – Advanced: Chain safeguards](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks#advanced-chain-safeguards) (source: references)


## Overall Verification

**FAIL** (55/100): Fields: 5 supported, 0 needing review, 1 unsupported/quotation-not-found; verification status: FAIL; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

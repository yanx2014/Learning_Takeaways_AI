# Question 13

## Situation

A museum's Claude heritage assistant produces catalog descriptions with incorrect dates that downstream tools publish as facts, creating an accuracy problem across thousands of descriptions.

Verification: **UNSUPPORTED** (60/100)

## Solution

Verify important claims against trusted sources and validate outputs before downstream systems treat generated statements as reliable factual records.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- validate outputs
- automated checks

Verification: **SUPPORTED** (90/100)

## Agentic Engineering Concepts

- hallucinations
- restricting Claude to provided documents
- asking it to quote sources directly
- citations
- Human review

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Verify important claims against trusted sources and validate outputs before downstream systems treat generated statements as reliable factual records. | `PRACTICAL_GUIDANCE` |
| Restrict Claude to provided documents, ask it to quote sources directly, and use citations to link each claim to its source passage for code to check. | `ANTHROPIC_RECOMMENDATION` |
| Flag unsupported dates instead of publishing them. | `PRACTICAL_GUIDANCE` |
| Use human review as an escalation path for claims that automated checks cannot settle. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Reduce hallucinations – Basic hallucination minimization strategies](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations#basic-hallucination-minimization-strategies) (source: references)
- [Claude Platform documentation: Reduce hallucinations – Advanced techniques](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations#advanced-techniques) (source: references)
- [Claude Platform documentation: Citations – How citations work](https://platform.claude.com/docs/en/build-with-claude/citations#how-citations-work) (source: references)

## Overall Verification

**FAIL** (60/100): Fields: 3 supported, 1 needing review, 1 unsupported/quotation-not-found; verification status: FAIL; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

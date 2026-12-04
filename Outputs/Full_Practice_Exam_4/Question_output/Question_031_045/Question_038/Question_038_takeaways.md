# Question 38

## Situation

A claims workflow's same-conversation confirmation repeatedly agrees with a draft coverage decision despite missed policy exceptions.

Verification: **SUPPORTED** (100/100)

## Solution

Run a separate review call with the policy, the draft, and a checklist of exceptions, asking for any unsupported conclusions.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Verification: **NEEDS_HUMAN_REVIEW** (0/100)

## Agentic Engineering Concepts

- evaluator-optimizer pattern
- iterative refinement

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Run a separate review call with the policy, the draft, and a checklist of exceptions, asking for any unsupported conclusions. | `PRACTICAL_GUIDANCE` |
| Use a checklist of known exceptions to make the review concrete and testable against cases already found. | `PRACTICAL_GUIDANCE` |
| Separate drafting from review so each prompt can be tuned on its own. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Anthropic Engineering: Building effective agents – Workflow: Evaluator-optimizer](https://www.anthropic.com/engineering/building-effective-agents#workflow-evaluator-optimizer) (source: references)
- [Claude Platform documentation: Reduce hallucinations – Advanced techniques](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations#advanced-techniques) (source: references)
- [Claude Platform documentation: Prompting best practices – Chain complex prompts](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#chain-complex-prompts) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (0/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

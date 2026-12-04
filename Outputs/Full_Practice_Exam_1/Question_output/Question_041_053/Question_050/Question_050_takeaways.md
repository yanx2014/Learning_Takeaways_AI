# Question 50

## Situation

A content-moderation assistant passes its overall offline evaluation, but false negatives on harmful content are concentrated in a small adversarial slice of the test set.

Verification: **SUPPORTED** (100/100)

## Solution

Launch to a small cohort with a separate pass threshold on the adversarial slice, screen inputs with a lightweight model first, monitor flagged outputs, and keep a tested rollback ready.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- false negatives
- test set
- pass threshold
- lightweight model
- rollback

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- harmlessness-screen pattern
- guardrails
- offline evaluation
- adversarial slice
- real traffic

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Give the adversarial slice its own threshold. | `PRACTICAL_GUIDANCE` |
| Launch to a small cohort while testing the threshold on real traffic. | `PRACTICAL_GUIDANCE` |
| Place a lightweight screening model in front of the main model as a second, independent control. | `ANTHROPIC_RECOMMENDATION` |
| Monitor flagged outputs to improve the guardrails. | `PRACTICAL_GUIDANCE` |
| Keep a tested rollback ready so regressions can be undone quickly. | `PRACTICAL_GUIDANCE` |
| Expand only after obtaining evidence from the slice that matters most. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Mitigate jailbreaks and prompt injections – Jailbreaks and direct prompt injection](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks#jailbreaks-and-direct-prompt-injection) (source: references)
- [Claude Platform documentation: Mitigate jailbreaks and prompt injections – Continuous monitoring](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks#continuous-monitoring) (source: references)
- [Anthropic Engineering: Demystifying evals for AI agents – How evals fit with other methods for a holistic understanding of agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#how-evals-fit-with-other-methods-for-a-holistic-understanding-of-agents) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (88/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

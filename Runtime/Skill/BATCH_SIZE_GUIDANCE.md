# Batch-size guidance for ChatGPT Free

The recommendation below is deliberately conservative. It uses source and artifact character counts recorded in the earlier MCQ4 build plus estimates from the previous 19-claim Q3 workload. These measurements predate the six-field workflow introduced in skill package v1.4.0. Package v1.5.0 versions that output contract as data contract 2.0.0; it does not add another takeaway field. They are not a tokenizer measurement and are not an official product context-window specification.

## Observed extraction sizes (MCQ4)

- Source HTML: 1,003,465 bytes / 1,003,124 decoded characters.
- Udemy question-result containers: 53.
- Extracted question + correct answer + explanation + links: mean 2,024 characters; median 1,920; 90th percentile 2,368; range 1,633–3,233.
- Extracted JSON record: mean 2,126 characters; median 2,018; 90th percentile 2,477; range 1,731–3,351.
- Full 53-question JSON extraction: 124,584 characters, approximately 31,146 tokens using a rough 4 characters/token heuristic. This is not a tokenizer count.
- Single extracted question (Q1 example): 1,892 characters, approximately 473 tokens by the same rough heuristic.

## Previous Q3 workload (pre-1.4.0)

- 19 evidence claims across Situation (1), Solution (5), CS Concepts (2), Agentic Engineering Concepts (8), and Links (3). Recommendations had not yet been implemented or assessed.
- Previous Q3 evidence JSON contained approximately 14,532 characters. This predates the 1.3.0 addition of mandatory `verification_details.semantic_status`, `null` relevance handling, source recalculation, and richer execution-mode reporting.
- No exact input/output token telemetry is exposed by the Free chat workflow. The following budget therefore remains an estimate, not a measured reduction claim.

## Historical pre-1.4.0 per-question estimate (not a current budget)

The breakdown below belongs to the earlier five-field workflow. It has not been recalculated for Recommendations, additional recommendation evidence, or the new six-field verification sequence. Do not use the figures as a validated budget for the current six-field workflow.

| Component | Historical planning estimate |
|---|---:|
| Skill instructions and runtime constraints | 3,000–5,000 |
| One extracted question and source framing | 500–900 |
| Takeaway drafting, claim decomposition, sequential semantic audit | 4,500–7,500 |
| Structured evidence output / JSON draft | 4,000–6,500 |
| Validation summaries, corrections, retries, final status | 1,000–2,000 |
| **Total** | **13,000–21,900** |

**Do not treat 24,000 tokens as a validated planning reserve for the current six-field workflow.** It was a heuristic for the earlier five-field Q3 workflow. Recommendations adds concept-aware drafting, classification, per-claim verification, and possible extra evidence. Re-measure actual usage on a complete six-field question before setting a new planning reserve. The old 24,000 figure is historical only, not a claimed Free context-window limit.

## Recommendation

- **One question per fresh ChatGPT Free conversation** as a conservative workflow rule. The previous token estimates do not establish that one-question processing will always fit; verify the current skill run against available context and output limits.
- Avoid processing two evidence-heavy questions in the same conversation. Start a fresh conversation per question, then aggregate finalized JSON locally with Python.
- Never upload the full raw 1 MB HTML/MHTML when local extraction is available. Extract one requested question and upload only its JSON.
- Keep evidence JSON and Markdown artifacts local when possible; deterministic code should render reports rather than asking the model to reproduce them in prose.

## Cache and context caveats

- No input-cache allowance is assumed. The ChatGPT Free interface does not expose a dependable per-chat cache-token budget to this skill.
- Do not infer the available context size from a community post, a different plan, or a different model mode. Free plan limits may vary by product/version and can change; consult current official product information before making a plan-specific claim.
- A fresh conversation avoids carrying the previous transcript into the next question. It does not create independent verification within an individual conversation.

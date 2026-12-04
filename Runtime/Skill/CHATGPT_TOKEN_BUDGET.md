# ChatGPT Free token budget (planning estimate)

## Recommendation

**Use one question per fresh conversation.** The previous Q3 run contained 19 evidence claims across the five original takeaway fields. The six-field workflow introduced in skill package v1.4.0 added Recommendations and may add recommendation evidence claims. The prior **24,000-token** planning reserve has not been re-measured for the six-field workflow and must not be assumed sufficient. Treat it as a historical baseline until a real six-field run is measured, not as an official ChatGPT Free context-window specification.

## Historical v1.3.0 Q3 estimate (not validated for the current six-field workflow)

The following breakdown describes the earlier five-field workload only. It is not a measured or recommended token budget for the current six-field workflow.

| Component | Historical planning estimate |
|---|---:|
| Skill instructions and runtime constraints | 3,000–5,000 tokens |
| One extracted question and source framing | 500–900 tokens |
| Takeaway drafting, claim decomposition, and sequential semantic audit | 4,500–7,500 tokens |
| Structured evidence output / JSON draft | 4,000–6,500 tokens |
| Validation summaries, corrections, retries, and final status | 1,000–2,000 tokens |
| **Total** | **13,000–21,900 tokens** |

The earlier 24,000-token reserve was a heuristic for the five-field Q3 workload. It is not validated for the current six-field workflow, which adds Recommendations and may add further evidence claims. Do not rely on that figure as a current budget until a complete six-field run has been measured. This remains a character/structure estimate rather than tokenizer telemetry; actual consumption varies by model, interface, tool execution, and conversation history.

## Context hygiene

- Do not upload a 1 MB HTML/MHTML source when local `extract_qa.py` can produce a single-question JSON record.
- Prefer one extracted question per conversation. Do not append a second question after a long evidence audit.
- Keep the extraction, draft, and finalizer files local. Upload or display only the single selected question and necessary skill instructions.
- Let Python generate the evidence Markdown and takeaway Markdown. Avoid asking the model to reproduce the same structured evidence in another prose response.
- Start a fresh conversation for the next question. The complete old transcript still consumes context while it remains in the same conversation.
- No input-cache allowance is included. ChatGPT Free does not expose a dependable per-chat cache-token budget or a live exact token counter to the skill.

## Do not overstate the limit

An earlier non-official community post cited a 27,000-token Free context estimate. That is not an authoritative product specification and must not be presented as a guaranteed ceiling. The 24,000-token figure is retained only as a historical heuristic for the earlier five-field workflow. This document does not establish a current numeric budget for the current six-field workflow. Re-measure actual usage before setting one, and re-check official product documentation before making any current claim about plan limits.

## Scaling

- **1 question:** recommended on Free.
- **2 questions:** avoid in one conversation for evidence-heavy work; use two fresh conversations.
- **3 or more:** process independently, one fresh conversation per question, then aggregate finalized JSON with the deterministic script.

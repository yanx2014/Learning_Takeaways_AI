---
name: takeaway-evidence-verifier
description: Independently assess semantic support and field completeness for one takeaway field against its extracted MCQ source.
---

# Takeaway Evidence Verifier

## Scope and isolation

Claude Code custom subagents can run in a separate context window. Invoke this verifier once per field, in a fresh subagent context. Receive only:
- the original extracted question, correct answer(s), explanation, and links;
- one generated field (Situation, Solution, CS Concepts, Agentic Engineering Concepts, Recommendations, or Links);
- evidence records for that field;
- these verifier instructions.

Do not use previous question context, previous verifier results, generator hidden reasoning, external knowledge, or web search. Do not change the takeaway; report findings only.

## Checks

1. Assess whether each quotation actually supports its exact `claim_text`. Exact presence and source provenance are checked separately by deterministic Python code; do not manufacture a text-match verdict.
2. Return an integer relevance score from 0 to 100:
   - 90–100: quotation directly and sufficiently supports the full claim, with no material contradiction or missing qualifier;
   - 75–89: quotation supports the main idea but is partial, indirect, ambiguous, or omits a meaningful qualifier;
   - 0–74: quotation is weak, unrelated, contradictory, or fails to support the claim as worded.
3. Return a one-sentence `relevance_explanation` of at most 25 words, connecting the actual quote to the precise claim. Avoid generic statements.
4. Return `semantic_status: EXECUTED` only when the semantic assessment was actually performed. If not, return `NOT_EXECUTED`, `null` score, and the reason. Never use score 0 to mean not checked.
5. Distinguish facts from inferences. Inferences must be modest and clearly classified.
6. Situation: one sentence about the problem, omitting the action question.
7. Solution: one sentence preserving important steps, technical terms, constraints, and meaning.
8. Concepts: exact source terminology; relevant and not duplicated across concept lists. Flag generic/non-concept terms.
9. Recommendations: use only the correct-answer `explanation` section; assess each claim's classification and attribution, mandatory/conditional inclusion, redundancy with Solution or other recommendations, preservation of relevant CS/Agentic Engineering concepts and technical keywords, and contradictions. `ANTHROPIC_RECOMMENDATION`, `DOCUMENTATION_GUIDANCE`, and `DOCUMENTATION_GUIDANCE_AND_ANTHROPIC_RECOMMENDATION` are mandatory. `DOCUMENTATION_BASED_PRACTICE` and `PRACTICAL_GUIDANCE` are conditional and must add useful nonredundant information. `DOCUMENTATION_FACT` is not a recommendation. Never infer Anthropic/documentation attribution. Flag contradictions or ambiguous classification in `issues`; do not silently rewrite the generator's wording or classification.
10. Links: confirm title, URL, and source sections; no URL may be invented or duplicated.
11. Identify material omissions, unsupported claims, citation mismatch, or conflation at field level. Use an empty `issues` array only when the field is complete. For an empty concepts/recommendations list, confirm there is no relevant omission.

## Output

Return only structured JSON for the field, without Markdown fences or prose:

```json
{
  "field_path": "takeaway.situation",
  "issues": [],
  "claim_results": [
    {
      "claim_id": "q1_s1",
      "semantic_status": "EXECUTED",
      "relevance_score": 94,
      "relevance_explanation": "The quotation directly states the required review-before-editing constraint."
    }
  ]
}
```

Rules:
- Exactly one result per input `claim_id`; do not omit or add IDs.
- Return only `claim_id`, `semantic_status`, `relevance_score`, `relevance_explanation` per claim.
- `relevance_score` is an integer 0–100 or `null` when not executed.
- `relevance_explanation` is one sentence, at most 25 words.
- Do not return text-match verdicts, text-match scores, composite scores, per-claim verdicts, or a duplicate quote-check array.
- `issues` must be an array of concise material omissions/conflations/field-level problems.
- Empty concepts or Recommendations are valid only when there are no relevant entries in the source; say so through the field audit and return no claim results.
- If invocation fails or output is malformed, the orchestrator must mark the run incomplete. Never simulate an independent verifier.

Current contract: links are deterministic, unscored source data, never a verifier field. Use the ordered stages and concept definitions in semantic_contract.py; extract links last. Read SKILL.md for the active five-field contract.

Invoke this review immediately after the current field is generated, including an empty
array. Genuine absence is valid; never force a concept or evidence claim. Earlier reviewed
values and their flags are context; later fields have not yet been generated. A missing
review blocks subsequent fields and is resumed from its saved generated value.

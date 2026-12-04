> Historical v2 workflow reference. For new runs, SKILL.md and semantic_contract.py define contract 3.0.0: five ordered semantic stages, then deterministic unscored links. Six-review/link-selection instructions below are superseded.

# ChatGPT workflow (Free-compatible, one question per conversation)

## Purpose and hard limit

This workflow adapts the skill to ChatGPT without pretending that ChatGPT has Claude Code's custom subagents, Agent isolation, or MCP tracker. ChatGPT uses `SEQUENTIAL_SAME_MODEL` review: the same model first creates the claims and then conducts a separately prompted audit of each field. That improves completeness and makes the steps explicit, but it is **not independent verification**. The finalizer will never output `PASS` for this mode.

Use a fresh ChatGPT conversation for each question on the Free plan. Do not rely on an assumed context-window size, a cached-input discount, or an unofficial token limit.

## Inputs

Preferred input is a single-question `extract_qa` JSON file. It must include:

```json
{
  "question_number": 3,
  "question": "...",
  "correct_answers": ["..."],
  "explanation": "...",
  "links": [
    {"title": "...", "url": "https://...", "source_sections": ["references"]}
  ]
}
```

A list of records or `{ "questions": [...] }` is also accepted by the deterministic finalizer. If the source is the standardized Markdown handoff, convert it to JSON locally first:

```bash
python extraction_io.py <extracted_questions.md> --output <input_label>_extraction.json
```

This parser is deterministic. If it rejects the Markdown, do not ask the model to guess the missing structure. Correct the source handoff or report the parse error.

If starting from HTML/MHTML, use the local extractor before opening the ChatGPT conversation:

```bash
python extract_qa.py <quiz_results.html> --question-range 3 --format json --output <input_label>_extraction.json
```

The `extract_qa.py` default file name, when `--output` is omitted, is `<input_stem>_extracted_questions.json` or `.md`, matching the requested format. Upload only the single requested question's JSON to ChatGPT, not the full raw HTML or the entire batch.

## Legacy takeaway/evidence inputs

The current serialized contract is `2.0.0`, separate from the skill package release. A legacy v1.3.0 or unversioned v1.4.0 draft can be structurally migrated with:

```bash
python finalize_takeaway.py migrate --input <legacy_draft.json> --output <current_draft.json>
```

This command does not create Recommendations, verify claims, or recalculate final scores. A v1.3.0 migration explicitly sets the Recommendations field result to `assessment_status: "NOT_ASSESSED"`. Complete the Recommendations step using the correct-answer explanation before finalization. Unknown versions and ambiguous structures must stop rather than be guessed.

The four per-claim `verification_details` properties keep their existing meanings. The serialized contract as a whole is not backward-compatible with strict v1.3.0/v1.4.0 consumers.

## Conversation procedure

### Phase A: source lock and input audit

1. Upload this skill package's `SKILL.md`, `takeaway_output_schema.json`, and the one-question extraction JSON. Also upload `CHATGPT_WORKFLOW.md` when using this runtime as a standalone workflow. Current output drafts must declare `schema_version: "2.0.0"`. For older takeaway drafts, include the frozen `schemas/` directory and run the migration step before continuing.
2. State the question number. The model must repeat the selected question number and source sections exactly. Do not proceed if more than one question record matches or required source text is missing.
3. Ask the model to produce the draft takeaway JSON only. No outside knowledge or browsing. Do not ask it to score or finalize evidence.

### Phase B: claim generation

4. Inspect previous workflow output for already-generated **CS Concepts** and **Agentic Engineering Concepts**. Reuse an existing category as-is; do not regenerate it. Generate only a missing category. Do not repeat either concept-generation operation just to support Recommendations.
5. After both concept categories are available, identify recommendation-relevant keywords and technical terms. Generate Recommendations using those concepts/keywords as terminology guidance, without forcing irrelevant terms or adding unsupported advice. Recommendations must come only from the `explanation` section (correct-answer explanation), never from the question, correct answer text alone, References, incorrect answers, or incorrect-answer explanations.
6. Classify each recommendation claim independently, not the paragraph. Use only `ANTHROPIC_RECOMMENDATION`, `DOCUMENTATION_GUIDANCE`, `DOCUMENTATION_GUIDANCE_AND_ANTHROPIC_RECOMMENDATION`, `DOCUMENTATION_BASED_PRACTICE`, or `PRACTICAL_GUIDANCE` for included claims. The first three are mandatory; the last two are conditional on being useful and nonredundant. Exclude `DOCUMENTATION_FACT`. Do not infer attribution. Retain mandatory recommendations even when overlapping Solution; remove/shorten redundant conditional recommendations. Flag contradictions for human review.
7. Generate Situation and Solution as one concise sentence each; select exact relevant concepts (unless already generated), selected recommendations, and relevant extracted links.
8. Create one evidence record per atomic factual/inferential clause, per concept, per recommendation claim, and per selected link. Each Situation/Solution claim text must be a verbatim contiguous span of the final field sentence after whitespace normalization. Concept claim text must equal its exact concept term; recommendation claim text must exactly equal the corresponding recommendation; link claim text must contain the URL. Recommendation evidence must use `claim_type: recommendation`, `quotation_source: explanation`, and a `recommendation_classification` value.
9. Assign a unique claim ID and correct `field_path` to every evidence record. Situation and Solution must have at least one record each. Do not omit Recommendations or Links from verification just because they are prose guidance or URLs.
10. Do not author model-supplied final `verification` scores or verdicts. The finalizer will overwrite these fields.
11. Save the draft JSON and run the deterministic pre-verification audit before asking the model for relevance scores:

```bash
python finalize_takeaway.py audit --input <draft_json> --source <extraction_json>
```

Fix missing claim records, wrong source sections, quotation transcription defects, unmatched concept terms, and link metadata defects. A genuine missing quotation must remain a visible defect; do not rewrite it to create a match. The audit's source-match report determines which claims may proceed to semantic scoring.

### Phase C: sequential semantic audit

12. Start a distinct audit phase after the generation draft is complete. Do not rely on the generation-phase conclusion. Audit each of the six fields separately and in this fixed order: Situation, Solution, CS Concepts, Agentic Engineering Concepts, Recommendations, Links.
13. For each field, supply only the source extraction, that field's value, and its evidence records. Review every claim ID exactly once. Do not skip empty fields: return `issues: []` when an empty array is genuinely complete, or describe the omission in `issues`.
14. For Recommendations, explicitly verify explanation-only provenance, classification correctness and attribution, mandatory/conditional inclusion, duplication with Solution or other recommendations, preservation of relevant concepts/keywords, and contradictions. Do not treat capability descriptions as advice. A contradiction or unresolved attribution issue must appear in `issues`.
15. For every claim whose quotation was confirmed by the deterministic preflight audit, assess semantic support and provide a 0–100 relevance score plus a one-sentence explanation (maximum 25 words). For claims with `NOT_FOUND`, `INVALID_SECTION`, or `NOT_EXECUTED` source matching, use `semantic_status: NOT_EXECUTED`, `relevance_score: null`, and a reason. Do not invent a score.
16. Return exactly one result per input `claim_id`, with no extras or duplicates. Save each field response as a JSON file and run the deterministic merger:

```bash
python merge_verifier_result.py merge --input <draft_json> --response <field_response.json> \
  --field takeaway.situation --output <draft_after_situation.json>
```

Use the updated draft as the next input. The merger checks exact `claim_id` coverage, duplicate IDs, score types/ranges, explanation length, and field identity. A failed merge leaves the input draft unchanged. Retry malformed or incomplete responses at most three times after the first attempt. Never retry a valid low score to improve it. After retry exhaustion, record the failure explicitly:

```bash
python merge_verifier_result.py mark-not-executed --input <draft_json> \
  --field takeaway.situation --reason "Verifier response remained incomplete after four attempts." \
  --output <draft_with_failure_record.json>
```

17. Set `independent_verification.execution_mode` to `SEQUENTIAL_SAME_MODEL` only when the sequential review phase ran for all six fields. If any field did not execute, use `NOT_EXECUTED`. Do not claim independent agent verification, separate model review, separate context isolation, or tracker enforcement.

### Phase D: deterministic audit and finalization

18. Save the final merged draft JSON and source extraction as local files. Re-run the deterministic audit:

```bash
python finalize_takeaway.py audit --input <draft_json> --source <extraction_json>
```

The audit checks source quotations and structural claim coverage. It does not evaluate semantic support. Fix missing claims, wrong source sections, missing evidence, and invalid URLs in the draft; do not ask the model to override audit results.

19. Finalize and render the three durable question outputs. The finalizer requires a typed JSON matrix, so override that path into the runtime temporary workspace:

```bash
python finalize_takeaway.py finalize \
  --input <draft_json> --source <extraction_json> \
  --output <question_evidence.json> \
  --takeaways-md <question_takeaways.md> \
  --evidence-md <question_evidence.md> \
  --matrix <runtime_temporary/question_execution_matrix.json> \
  --execution-mode SEQUENTIAL_SAME_MODEL
```

20. Confirm that the finalizer completed, the evidence JSON and temporary execution matrix pass their respective schemas, and every evidence record has all four `verification_details` fields. The finalizer performs source quote lookup itself, overwriting any draft-supplied `text_match_verdict`.
21. If Python/file execution is unavailable in ChatGPT, do not present a model-generated file or matrix as finalized. Return the draft clearly labelled **UNFINALIZED**, and run the commands locally before claiming deterministic validation.
22. Retain only evidence JSON, evidence Markdown, and takeaway Markdown for the question. After the asynchronous batch completes, rebuild the single exam-level `execution_matrix.csv` from all finalized evidence JSON files. Explain that `NEEDS_HUMAN_REVIEW` is expected for ChatGPT's same-model execution mode; this is a truthful distinction, not a failed run.

## Semantic audit JSON contract

The model may supply this staging structure for each field (then the deterministic merger validates it):

```json
{
  "field_path": "takeaway.situation",
  "issues": [],
  "claim_results": [
    {
      "claim_id": "q3_s1",
      "semantic_status": "EXECUTED",
      "relevance_score": 94,
      "relevance_explanation": "The quotation directly states the review-before-editing constraint."
    }
  ]
}
```

Merge `semantic_status`, `relevance_score`, and `relevance_explanation` into the matching record's `verification_details`. Do **not** merge a text-match verdict from model output. Use `NOT_EXECUTED` and `null` for a semantic check that did not run.

## Recommendation output contract

The `takeaway.recommendations` value is an array of concise recommendation strings. Every recommendation evidence record must contain `recommendation_classification`, use `claim_type: recommendation`, and cite only `quotation_source: explanation`. The allowed stored classifications are:

- `ANTHROPIC_RECOMMENDATION`
- `DOCUMENTATION_GUIDANCE`
- `DOCUMENTATION_GUIDANCE_AND_ANTHROPIC_RECOMMENDATION`
- `DOCUMENTATION_BASED_PRACTICE`
- `PRACTICAL_GUIDANCE`

The `DOCUMENTATION_FACT` category is excluded from the Recommendations field. `takeaways.md` shows only individually supported recommendations in a two-column table with the exact headers `Recommendation` and `Classification`; unverified or unsupported recommendation claims remain in the detailed evidence audit.

## What the ChatGPT runtime cannot claim

- It cannot launch Claude Code custom subagents or guarantee separate verifier contexts.
- It cannot invoke this package's MCP tracker unless the user has separately configured a compatible integration.
- A second prompt to the same model is not independent verification.
- A successful deterministic quote match proves only that the quotation is present in the named section, not that it supports the claim.
- `SEQUENTIAL_SAME_MODEL` results cannot be overall `PASS` by design.

# Question 36

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Agentic Engineering Concepts

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 5 claim(s) assessed; material field issue(s): Omitted the source's agentic techniques: restating the format near the end of the context and trimming history.
Issues:
- Omitted the source's agentic techniques: restating the format near the end of the context and trimming history.

### Claim q36_agentic_engineering_concepts_1

- Claim: format-drift failure
- Claim type: fact
- Quotation:
  > Recognize the format-drift failure
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer identifies format-drift failure as the behavior to diagnose.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q36_agentic_engineering_concepts_2

- Claim: context management
- Claim type: fact
- Quotation:
  > apply appropriate context management plus output-contract validation before downstream use
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer recommends context management to address changing model behavior across turns.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q36_agentic_engineering_concepts_3

- Claim: finite attention budget
- Claim type: fact
- Quotation:
  > context is a finite attention budget and that long histories can dilute important instructions
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: The explanation describes context as a finite attention budget whose important instructions can be diluted by long histories.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

### Claim q36_agentic_engineering_concepts_4

- Claim: format instructions
- Claim type: fact
- Quotation:
  > Later turns may bury the format instructions under accumulated content
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **90/100**
- Relevance explanation: The explanation says accumulated conversation content can bury format instructions.
- Composite score: **90**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 90/100 meets the support threshold.

### Claim q36_agentic_engineering_concepts_5

- Claim: conflicting guidance
- Claim type: fact
- Quotation:
  > user messages may introduce conflicting guidance
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **90/100**
- Relevance explanation: The explanation identifies conflicting guidance in user messages as a possible cause of format drift.
- Composite score: **90**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 90/100 meets the support threshold.

## Field: CS Concepts

Verdict: **SUPPORTED** (score 95/100)
Explanation: 4/4 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q36_cs_concepts_1

- Claim: JSON
- Claim type: fact
- Quotation:
  > A Claude equipment assistant returns valid JSON at the start of each conversation
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly identifies JSON as the required response format.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q36_cs_concepts_2

- Claim: output-contract validation
- Claim type: fact
- Quotation:
  > apply appropriate context management plus output-contract validation before downstream use
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly calls for output-contract validation before downstream use.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q36_cs_concepts_3

- Claim: structured outputs
- Claim type: fact
- Quotation:
  > using structured outputs to enforce the schema
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: The explanation identifies structured outputs as a way to enforce the schema.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

### Claim q36_cs_concepts_4

- Claim: schema
- Claim type: fact
- Quotation:
  > using structured outputs to enforce the schema
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly refers to enforcing the schema.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Situation

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 2 claim(s) assessed; material field issue(s): The situation omits that the team must diagnose the failure before fixing it.
Issues:
- The situation omits that the team must diagnose the failure before fixing it.

### Claim q36_situation_1

- Claim: A Claude equipment assistant's initially valid JSON responses add prose and omit required fields after several follow-up turns
- Claim type: fact
- Quotation:
  > A Claude equipment assistant returns valid JSON at the start of each conversation, but after several follow-up turns its answers start adding prose and omitting required fields.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly describes initially valid JSON responses later adding prose and omitting required fields.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q36_situation_2

- Claim: despite an unchanged system prompt and an end_turn stop_reason
- Claim type: fact
- Quotation:
  > The stop_reason is end_turn in both cases, and the system prompt is unchanged.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question states that the system prompt is unchanged and the stop_reason is end_turn in both cases.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 4 claim(s) assessed; material field issue(s): The solution does not explicitly state that diagnosis should precede fixes, a sequencing requirement in the question.
Issues:
- The solution does not explicitly state that diagnosis should precede fixes, a sequencing requirement in the question.

### Claim q36_solution_1

- Claim: Recognize the format-drift failure
- Claim type: fact
- Quotation:
  > Recognize the format-drift failure
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly calls for recognizing the format-drift failure.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q36_solution_2

- Claim: compare the full requests behind valid and invalid answers
- Claim type: fact
- Quotation:
  > the team should compare the full requests behind valid and invalid answers
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends comparing the full requests behind valid and invalid answers.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q36_solution_3

- Claim: inspect how instructions and conversation context evolve across turns
- Claim type: fact
- Quotation:
  > inspect how instructions and conversation context evolve across turns
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly calls for inspecting how instructions and conversation context evolve across turns.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q36_solution_4

- Claim: apply appropriate context management plus output-contract validation before downstream use
- Claim type: fact
- Quotation:
  > apply appropriate context management plus output-contract validation before downstream use
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly recommends context management and output-contract validation before downstream use.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 4 claim(s) assessed; material field issue(s): The recommendations do not explicitly state that diagnosis must precede fixes, as required by the question.
Issues:
- The recommendations do not explicitly state that diagnosis must precede fixes, as required by the question.

### Claim q36_recommendations_1

- Claim: Recognize the format-drift failure and inspect how instructions and conversation context evolve across turns.
- Claim type: recommendation
- Quotation:
  > Recognize the format-drift failure, inspect how instructions and conversation context evolve across turns
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation directly recommends recognizing format drift and inspecting how instructions and conversation context evolve across turns.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q36_recommendations_2

- Claim: Compare the full requests behind valid and invalid answers.
- Claim type: recommendation
- Quotation:
  > the team should compare the full requests behind valid and invalid answers.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends comparing the full requests behind valid and invalid answers.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q36_recommendations_3

- Claim: Restate the format near the end of the context, trim history, or use structured outputs to enforce the schema.
- Claim type: recommendation
- Quotation:
  > Fixes include restating the format near the end of the context, trimming history, or using structured outputs to enforce the schema
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation lists all three measures as possible fixes for format drift.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q36_recommendations_4

- Claim: Validate the output before downstream use in any case.
- Claim type: recommendation
- Quotation:
  > with validation before downstream use in any case.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly calls for validation before downstream use in every case.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Source Links

Deterministic extraction; no semantic score.
Question character range: [71587, 73691)

- [Anthropic Engineering: Effective context engineering for AI agents – The anatomy of effective context](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents#the-anatomy-of-effective-context)
- [Claude Platform documentation: Structured outputs – Why use structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#why-use-structured-outputs)
- [Claude Platform documentation: Prompting best practices – Control the format of responses](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#control-the-format-of-responses)

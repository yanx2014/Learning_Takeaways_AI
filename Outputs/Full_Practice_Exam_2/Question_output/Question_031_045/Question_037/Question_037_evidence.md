# Question 37

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Agentic Engineering Concepts

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 4 claim(s) assessed; material field issue(s): The source also describes rejected decisions being retried or routed to a person; these agentic recovery and human-interaction concepts are omitted.
Issues:
- The source also describes rejected decisions being retried or routed to a person; these agentic recovery and human-interaction concepts are omitted.

### Claim q37_agentic_engineering_concepts_1

- Claim: structured outputs
- Claim type: fact
- Quotation:
  > Structured outputs constrain the response to the decision schema, which gives the downstream service the stable contract it needs.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: Structured outputs constrain the model's decision to a schema for downstream use.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q37_agentic_engineering_concepts_2

- Claim: stop_reason
- Claim type: fact
- Quotation:
  > Checking stop_reason before parsing catches those.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The application checks stop_reason to identify incomplete or refused model responses.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q37_agentic_engineering_concepts_3

- Claim: refusal
- Claim type: fact
- Quotation:
  > Structured outputs can still fail to match the schema in specific cases, such as a refusal or a response cut off at max_tokens.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: A refusal is a model response condition the application must detect before processing.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q37_agentic_engineering_concepts_4

- Claim: max_tokens
- Claim type: fact
- Quotation:
  > Structured outputs can still fail to match the schema in specific cases, such as a refusal or a response cut off at max_tokens.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: A response cut off at max_tokens must be detected before the model's decision is applied.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: CS Concepts

Verdict: **SUPPORTED** (score 100/100)
Explanation: 4/4 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q37_cs_concepts_1

- Claim: decision schema
- Claim type: fact
- Quotation:
  > Structured outputs constrain the response to the decision schema, which gives the downstream service the stable contract it needs.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The decision schema defines the structure expected by the downstream service.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q37_cs_concepts_2

- Claim: parsing
- Claim type: fact
- Quotation:
  > Checking stop_reason before parsing catches those.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The source explicitly requires checking the stop reason before parsing the response.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q37_cs_concepts_3

- Claim: Business-rule validation
- Claim type: fact
- Quotation:
  > Business-rule validation then checks that the decision makes sense for the claim, so only well-formed, complete, and valid decisions reach customer records.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: Business-rule validation checks whether the decision makes sense before customer records are updated.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q37_cs_concepts_4

- Claim: stable contract
- Claim type: fact
- Quotation:
  > The downstream service needs a stable contract and must reject anything that is malformed, refused, or cut off before a record is updated.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly requires a stable contract for the downstream service.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Situation

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q37_situation_1

- Claim: A claims application needs a stable contract for automatically applying Claude eligibility decisions
- Claim type: fact
- Quotation:
  > A claims application asks Claude for an eligibility decision that another service applies to customer records automatically. The downstream service needs a stable contract
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question states that a claims application requests Claude eligibility decisions for automatic application and that the downstream service needs a stable contract.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q37_situation_2

- Claim: preventing malformed, refused, or cut-off responses from updating customer records
- Claim type: fact
- Quotation:
  > must reject anything that is malformed, refused, or cut off before a record is updated
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly requires rejecting malformed, refused, or cut-off responses before customer records are updated.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q37_solution_1

- Claim: Define the decision schema with structured outputs
- Claim type: fact
- Quotation:
  > Define the decision schema with structured outputs
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly calls for defining the decision schema with structured outputs.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q37_solution_2

- Claim: check stop_reason for refusal or max_tokens before parsing
- Claim type: fact
- Quotation:
  > check stop_reason for refusal or max_tokens before parsing
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly calls for checking stop_reason for refusal or max_tokens before parsing.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q37_solution_3

- Claim: validate the decision against business rules before updating customer records
- Claim type: fact
- Quotation:
  > Business-rule validation then checks that the decision makes sense for the claim, so only well-formed, complete, and valid decisions reach customer records.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation requires business-rule validation so only valid decisions reach customer records.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q37_recommendations_1

- Claim: Define the decision schema with structured outputs, check stop_reason for refusal or max_tokens before parsing, and validate the decision against business rules before updating.
- Claim type: recommendation
- Quotation:
  > Define the decision schema with structured outputs, check stop_reason for refusal or max_tokens before parsing, and validate the decision against business rules before updating
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends the schema, stop_reason checks, and business-rule validation before updating records.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q37_recommendations_2

- Claim: Retry rejected decisions or route them to a person so no record is updated on bad data.
- Claim type: recommendation
- Quotation:
  > Rejected decisions can be retried or routed to a person, so no record is updated on bad data.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly identifies retrying rejected decisions or routing them to a person as recovery options.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Source Links

Deterministic extraction; no semantic score.
Question character range: [72343, 74202)

- [Claude Platform documentation: Structured outputs – How it works](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#how-it-works)
- [Claude Platform documentation: Structured outputs – Invalid outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#invalid-outputs)
- [Claude Platform documentation: Stop reasons and fallback – Always check stop_reason](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons#always-check-stop-reason)

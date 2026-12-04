# Question 38

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 100/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Agentic Engineering Concepts

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q38_agentic_engineering_concepts_1

- Claim: structured outputs
- Claim type: fact
- Quotation:
  > A form-extraction service builds a new JSON schema for each request with structured outputs
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly uses structured outputs to constrain the form-extraction service's generated responses.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q38_agentic_engineering_concepts_2

- Claim: constrained sampling
- Claim type: fact
- Quotation:
  > Structured outputs use constrained sampling with compiled grammar artifacts.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation identifies constrained sampling as the model-generation mechanism behind structured outputs.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: CS Concepts

Verdict: **SUPPORTED** (score 100/100)
Explanation: 4/4 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q38_cs_concepts_1

- Claim: JSON schema
- Claim type: fact
- Quotation:
  > A form-extraction service builds a new JSON schema for each request
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The schema defines the request structure, and changes to it trigger compilation.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q38_cs_concepts_2

- Claim: grammar
- Claim type: fact
- Quotation:
  > The first time a specific schema is used, there is extra latency while its grammar compiles.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: Grammar compilation explains the initial latency for each schema structure.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q38_cs_concepts_3

- Claim: compiled grammars
- Claim type: fact
- Quotation:
  > reuse fixed schemas so that compiled grammars stay cached for later requests
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: Compiled grammars are reused through caching when schema structures remain fixed.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q38_cs_concepts_4

- Claim: cache
- Claim type: fact
- Quotation:
  > the cache is invalidated when the JSON schema structure changes
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The cache stores compiled grammars and is invalidated when the schema structure changes.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Situation

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q38_situation_1

- Claim: A form-extraction service using a new JSON schema for each request experiences extra latency before generation
- Claim type: fact
- Quotation:
  > A form-extraction service builds a new JSON schema for each request with structured outputs, adding or dropping optional properties to match each customer's form. Every request shows extra latency before generation starts
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly states that a new schema is built for each request and every request has extra latency before generation.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q38_situation_2

- Claim: unlike a sister service that reuses a fixed schema
- Claim type: fact
- Quotation:
  > unlike a sister service that reuses one fixed schema for all requests
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly contrasts the service with a sister service that reuses one fixed schema for all requests.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q38_solution_1

- Claim: Each new JSON schema structure requires grammar compilation on first use
- Claim type: fact
- Quotation:
  > Each new schema structure needs its grammar compiled on first use
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly states that each new schema structure requires grammar compilation on first use.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q38_solution_2

- Claim: reusing a small set of fixed schemas keeps compiled grammars cached for later requests, avoiding per-request compilation delays
- Claim type: fact
- Quotation:
  > Reusing a small set of fixed schemas, as the sister service does, keeps compiled grammars in the cache and removes the per-request compilation delay.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly links reuse of a small set of fixed schemas to cached grammars and removal of per-request compilation delays.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **SUPPORTED** (score 100/100)
Explanation: 1/1 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q38_recommendations_1

- Claim: Reuse a small set of fixed schemas to keep compiled grammars cached and avoid per-request compilation delays.
- Claim type: recommendation
- Quotation:
  > Reusing a small set of fixed schemas, as the sister service does, keeps compiled grammars in the cache and removes the per-request compilation delay.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends reusing a small set of fixed schemas to cache compiled grammars and eliminate per-request compilation delays.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Source Links

Deterministic extraction; no semantic score.
Question character range: [75548, 77434)

- [Claude Platform documentation: Structured outputs – Grammar compilation and caching](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#grammar-compilation-and-caching)
- [Claude Platform documentation: Structured outputs – Important considerations](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#important-considerations)
- [Claude Platform documentation: Reduce latency – How to measure latency](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-latency#how-to-measure-latency)

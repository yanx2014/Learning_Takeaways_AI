# Question 18

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 100/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Agentic Engineering Concepts

Verdict: **SUPPORTED** (score 100/100)
Explanation: The verifier found no relevant entries or material omissions in this empty field.

No claim-level evidence records.


## Field: CS Concepts

Verdict: **SUPPORTED** (score 100/100)
Explanation: 8/8 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q18_cs_concepts_1

- Claim: structured outputs
- Claim type: fact
- Quotation:
  > A lead-capture service uses structured outputs with a schema that lists notes, name, email, and age in that order
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: Structured outputs are central to the schema-driven ordering described in the question.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q18_cs_concepts_2

- Claim: schema
- Claim type: fact
- Quotation:
  > A lead-capture service uses structured outputs with a schema that lists notes, name, email, and age in that order
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The schema defines the properties and their order, making it central to the problem.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q18_cs_concepts_3

- Claim: required properties
- Claim type: fact
- Quotation:
  > required properties appear first, followed by optional properties, each group in schema order.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: Required properties appear first in the described output ordering.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q18_cs_concepts_4

- Claim: optional properties
- Claim type: fact
- Quotation:
  > required properties appear first, followed by optional properties, each group in schema order.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: Optional properties follow required properties in the described output ordering.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q18_cs_concepts_5

- Claim: output order
- Claim type: fact
- Quotation:
  > For this schema, the output order is name, email, notes, age
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: Output order explains why positional mapping places values in the wrong columns.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q18_cs_concepts_6

- Claim: Mapping fields by name
- Claim type: fact
- Quotation:
  > Mapping fields by name removes the dependency on order entirely
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: Mapping fields by name is an explicitly recommended solution to the ordering dependency.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q18_cs_concepts_7

- Claim: position-based writer
- Claim type: fact
- Quotation:
  > a position-based writer puts values in the wrong columns.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The position-based writer causes the column mismatch when output order differs from schema order.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q18_cs_concepts_8

- Claim: CSV
- Claim type: fact
- Quotation:
  > A downstream CSV writer maps values by position
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: CSV is the downstream data format whose columns receive the incorrectly mapped values.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Situation

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q18_situation_1

- Claim: A lead-capture service has a valid schema
- Claim type: fact
- Quotation:
  > A lead-capture service uses structured outputs with a schema that lists notes, name, email, and age in that order, with only name and email required. A downstream CSV writer maps values by position and now puts email addresses in the notes column. The schema itself is valid.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly describes a lead-capture service and states that its schema is valid.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q18_situation_2

- Claim: its position-based CSV writer puts email addresses in the notes column
- Claim type: fact
- Quotation:
  > A downstream CSV writer maps values by position and now puts email addresses in the notes column.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly says the downstream CSV writer maps values by position and puts email addresses in the notes column.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q18_solution_1

- Claim: Map fields by name instead of position
- Claim type: fact
- Quotation:
  > Map fields by name instead of position
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly recommends mapping fields by name instead of position.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q18_solution_2

- Claim: mark all properties as required so they appear in schema order
- Claim type: fact
- Quotation:
  > required properties appear first, followed by optional properties, each group in schema order
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation states that required properties appear first in schema order and recommends making all properties required when order matters.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q18_recommendations_1

- Claim: Map fields by name instead of position.
- Claim type: recommendation
- Quotation:
  > Map fields by name instead of position, or mark all properties as required, as required properties come first in the output
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends mapping fields by name instead of position to avoid dependence on output order.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q18_recommendations_2

- Claim: If order matters, mark all properties as required.
- Claim type: recommendation
- Quotation:
  > the documentation adds that if order matters, you can mark all properties as required
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation attributes marking all properties required to the documentation as an option when order matters.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Source Links

Deterministic extraction; no semantic score.
Question character range: [35915, 37605)

- [Claude Platform documentation: Structured outputs – Property ordering](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#property-ordering)
- [Claude Platform documentation: Structured outputs – How it works](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#how-it-works)
- [Claude Platform documentation: Structured outputs – Common use cases](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#common-use-cases)

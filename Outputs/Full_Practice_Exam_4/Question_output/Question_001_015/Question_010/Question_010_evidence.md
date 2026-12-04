# Question 10

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Situation

Verdict: **SUPPORTED** (score 100/100)
Explanation: 1/1 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q10_situation_1

- Claim: About 2% of repeated byte-identical ticket-classification requests to one pinned Claude model snapshot return different labels.
- Claim type: fact
- Quotation:
  > A ticket-classification service sends byte-identical requests, with the same prompt and parameters, to one pinned Claude model snapshot. About 2% of repeated calls return a different label.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The claim accurately restates the question’s identical requests, pinned model snapshot, and approximately 2% label disagreement.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q10_solution_1

- Claim: Each token is sampled from a probability distribution, so identical requests can still diverge
- Claim type: fact
- Quotation:
  > Each token is sampled from a probability distribution, so identical requests can still diverge
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The claim exactly matches the correct answer and explains why identical requests can produce different labels.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q10_solution_2

- Claim: measure label consistency on an evaluation set
- Claim type: fact
- Quotation:
  > measure label consistency on an evaluation set
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The claim exactly matches the correct answer’s recommended first step.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q10_solution_3

- Claim: then add labeled examples of borderline tickets to the prompt
- Claim type: fact
- Quotation:
  > then add labeled examples of borderline tickets to the prompt
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The claim exactly matches the correct answer’s proposed prompt improvement.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: CS Concepts

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q10_cs_1

- Claim: probability distribution
- Claim type: fact
- Quotation:
  > Claude generates text by sampling each next token from a probability distribution.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly identifies a probability distribution as the basis for selecting each next token.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q10_cs_2

- Claim: sampling
- Claim type: fact
- Quotation:
  > Claude generates text by sampling each next token from a probability distribution.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly describes sampling each next token.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q10_cs_3

- Claim: deterministic
- Claim type: fact
- Quotation:
  > outputs are not fully deterministic even at the lowest temperature.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation directly discusses determinism, stating that outputs are not fully deterministic even at the lowest temperature.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Agentic Engineering Concepts

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 4 claim(s) assessed; material field issue(s): The field omits clear label definitions and re-measuring consistency on the same evaluation set after prompt changes.
Issues:
- The field omits clear label definitions and re-measuring consistency on the same evaluation set after prompt changes.

### Claim q10_agentic_1

- Claim: evaluation set
- Claim type: fact
- Quotation:
  > measure label consistency on an evaluation set
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends measuring label consistency on an evaluation set.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q10_agentic_2

- Claim: label consistency
- Claim type: fact
- Quotation:
  > measure label consistency on an evaluation set
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly identifies label consistency as the measurement of interest.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q10_agentic_3

- Claim: labeled examples
- Claim type: fact
- Quotation:
  > labeled examples of borderline tickets
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation recommends adding labeled examples of borderline tickets to the prompt.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q10_agentic_4

- Claim: constrained output format
- Claim type: fact
- Quotation:
  > a constrained output format
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends a constrained output format to improve consistency.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q10_recommendation_1

- Claim: Measure how often labels disagree across a representative evaluation set and which ticket types cause it.
- Claim type: recommendation
- Quotation:
  > The right first step is to measure how often labels disagree across a representative evaluation set and which ticket types cause it.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends measuring disagreement across a representative evaluation set and identifying the ticket types responsible.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q10_recommendation_2

- Claim: Use clear label definitions, labeled examples of borderline tickets, and a constrained output format in the prompt.
- Claim type: recommendation
- Quotation:
  > Consistency then improves through the prompt: clear label definitions, labeled examples of borderline tickets, and a constrained output format.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation recommends all three prompt changes and attributes the consistency guidance to Claude Platform documentation.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q10_recommendation_3

- Claim: Re-measure on the same set to determine whether the change worked.
- Claim type: recommendation
- Quotation:
  > Re-measuring on the same set shows whether the change worked.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends re-measuring on the same set to assess whether the change worked.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Links

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 1 claim(s) assessed; material field issue(s): The field omits three links listed in the question extraction's references: Temperature, Constrain with examples, and Multiple conversational turns.
Issues:
- The field omits three links listed in the question extraction's references: Temperature, Constrain with examples, and Multiple conversational turns.

### Claim q10_link_1

- Claim: Claude Platform documentation: Increase output consistency — https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/increase-consistency
- Claim type: fact
- Quotation:
  > Claude Platform documentation: Increase output consistency
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The link exactly matches the documentation title and URL listed for the explanation and directly relates to output consistency.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

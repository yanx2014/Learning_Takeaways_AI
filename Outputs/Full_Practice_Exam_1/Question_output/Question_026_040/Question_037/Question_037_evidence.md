# Question 37

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Situation

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q37_situation_1

- Claim: Two contract-summary prompt revisions fix different sample-case failures
- Claim type: fact
- Quotation:
  > Two revisions of a contract-summary prompt each fix different failures found in a handful of sample cases
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The field accurately preserves that two contract-summary prompt revisions address different failures observed in sample cases.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q37_situation_2

- Claim: reviewers disagree which to ship
- Claim type: fact
- Quotation:
  > reviewers disagree about which to ship
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The field directly and accurately states that reviewers disagree about which revision to ship.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q37_solution_1

- Claim: Run both revisions and the current prompt on a representative held-out set
- Claim type: inference
- Quotation:
  > Run both revisions and the current prompt on a representative held-out set, score them against the predefined accuracy, completeness, and latency criteria, and ship the best performer
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly instructs testing both revisions and the current prompt on a representative held-out set.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q37_solution_2

- Claim: score them against the predefined accuracy, completeness, and latency criteria
- Claim type: inference
- Quotation:
  > Run both revisions and the current prompt on a representative held-out set, score them against the predefined accuracy, completeness, and latency criteria, and ship the best performer
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly requires scoring candidates against the predefined accuracy, completeness, and latency criteria.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q37_solution_3

- Claim: ship the best performer
- Claim type: inference
- Quotation:
  > Run both revisions and the current prompt on a representative held-out set, score them against the predefined accuracy, completeness, and latency criteria, and ship the best performer
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly directs shipping the best-performing prompt after comparative evaluation.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: CS Concepts

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q37_cs_concept_1

- Claim: held-out set
- Claim type: fact
- Quotation:
  > representative held-out set
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly specifies a representative held-out set for comparing the prompt revisions and current prompt.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q37_cs_concept_2

- Claim: baseline
- Claim type: fact
- Quotation:
  > baseline
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly describes the current prompt as the baseline against which both revisions should be evaluated.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q37_cs_concept_3

- Claim: edge cases
- Claim type: fact
- Quotation:
  > edge cases
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly states that a representative evaluation set should include edge cases.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Agentic Engineering Concepts

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q37_agentic_concept_1

- Claim: measurable success criteria
- Claim type: fact
- Quotation:
  > measurable success criteria
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends defining “measurable success criteria,” exactly supporting this concept.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q37_agentic_concept_2

- Claim: real task distribution
- Claim type: fact
- Quotation:
  > real task distribution
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly says the evaluation set should mirror the “real task distribution,” exactly supporting this concept.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q37_agentic_concept_3

- Claim: accuracy, completeness, and latency criteria
- Claim type: fact
- Quotation:
  > accuracy, completeness, and latency criteria
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly requires scoring against predefined accuracy, completeness, and latency criteria, exactly supporting this concept.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 2 claim(s) assessed; material field issue(s): q37_recommendation_2 omits the explicit Anthropic attribution present in its evidence quotation and substantially overlaps q37_recommendation_1's evaluation guidance.
Issues:
- q37_recommendation_2 omits the explicit Anthropic attribution present in its evidence quotation and substantially overlaps q37_recommendation_1's evaluation guidance.

### Claim q37_recommendation_1

- Claim: Run both revisions and the current prompt on a representative held-out set, score them against the predefined accuracy, completeness, and latency criteria, and ship the best performer.
- Claim type: recommendation
- Quotation:
  > Run both revisions and the current prompt on a representative held-out set, score them against the predefined accuracy, completeness, and latency criteria, and ship the best performer
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The recommendation exactly matches the correct answer and the explanation’s primary prescribed next step.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q37_recommendation_2

- Claim: Define measurable success criteria and evaluate against a set that mirrors the real task distribution, including edge cases.
- Claim type: recommendation
- Quotation:
  > Anthropic's guidance is to define measurable success criteria and evaluate against a set that mirrors the real task distribution, including edge cases.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: The explanation directly supports measurable criteria, representative task distribution, and edge cases, though the field omits its explicit Anthropic attribution.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

## Field: Links

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q37_link_1

- Claim: https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#define-your-success-criteria
- Claim type: fact
- Quotation:
  > Claude Platform documentation: Define success criteria and build evaluations – Define your success criteria
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The linked success-criteria section directly supports defining measurable accuracy, completeness, and latency criteria before comparing prompt revisions.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q37_link_2

- Claim: https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#eval-design-principles
- Claim type: fact
- Quotation:
  > Claude Platform documentation: Define success criteria and build evaluations – Eval design principles
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The linked evaluation-design section directly supports testing prompt variants on representative held-out cases reflecting the real task distribution.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q37_link_3

- Claim: https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#grade-your-evaluations
- Claim type: fact
- Quotation:
  > Claude Platform documentation: Define success criteria and build evaluations – Grade your evaluations
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The linked grading section directly supports scoring each prompt consistently against predefined criteria to select the strongest performer.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

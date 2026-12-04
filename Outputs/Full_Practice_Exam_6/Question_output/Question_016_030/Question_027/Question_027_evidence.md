# Question 27

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 85/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Agentic Engineering Concepts

Verdict: **NEEDS_HUMAN_REVIEW** (score 85/100)
Explanation: 0/1 claims supported; 1 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q27_agentic_engineering_concepts_1

- Claim: prompt change
- Claim type: fact
- Quotation:
  > Using the 400 reference summaries gives engineering a repeatable test it can run before the release review and after every prompt change.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **85/100**
- Relevance explanation: The explanation explicitly identifies prompt changes as occasions to rerun the model-summary evaluation.
- Composite score: **85**/100
- Final verdict: **NEEDS_HUMAN_REVIEW**
- Final explanation: Exact quotation match; semantic relevance 85/100 requires human review.

## Field: CS Concepts

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 4 claim(s) assessed; material field issue(s): The source's word limit is a distinct, omitted validation criterion for concision.
Issues:
- The source's word limit is a distinct, omitted validation criterion for concision.

### Claim q27_cs_concepts_1

- Claim: held-out test set
- Claim type: fact
- Quotation:
  > a numeric target on a defined held-out test set
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly identifies a defined held-out test set as the basis for measuring performance.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q27_cs_concepts_2

- Claim: obligation coverage
- Claim type: fact
- Quotation:
  > obligation coverage against lawyer references for accuracy
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: The explanation explicitly uses obligation coverage against lawyer references as an accuracy measure.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

### Claim q27_cs_concepts_3

- Claim: percentile latency target
- Claim type: fact
- Quotation:
  > a percentile latency target for speed
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly identifies a percentile latency target as the speed criterion.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q27_cs_concepts_4

- Claim: repeatable test
- Claim type: fact
- Quotation:
  > a repeatable test it can run before the release review and after every prompt change
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: The explanation explicitly calls for a repeatable test using the reference summaries.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

## Field: Situation

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 2 claim(s) assessed; material field issue(s): The situation omits the 400 contracts with lawyer-written reference summaries, a key resource available to the team.
Issues:
- The situation omits the 400 contracts with lawyer-written reference summaries, a key resource available to the team.

### Claim q27_situation_1

- Claim: The contract-summary feature has vague requirements that engineering cannot test
- Claim type: fact
- Quotation:
  > A legal team's requirement for a contract-summary feature says summaries must be "accurate, concise, and fast." Engineering cannot write a test for any of these words
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question states that the requirements use vague adjectives and engineering cannot write tests for them.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q27_situation_2

- Claim: a release review in three weeks
- Claim type: fact
- Quotation:
  > the release review is in three weeks
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly states that the release review is in three weeks.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q27_solution_1

- Claim: On the 400 held-out contracts, at least 95% of summaries list each obligation in the reference
- Claim type: fact
- Quotation:
  > On the 400 held-out contracts, at least 95% of summaries list each obligation in the reference, stay under 250 words, and return within 8 seconds at the 95th percentile
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly requires at least 95% of summaries to list each reference obligation on 400 held-out contracts.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q27_solution_2

- Claim: stay under 250 words
- Claim type: fact
- Quotation:
  > stay under 250 words
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly requires summaries to stay under 250 words.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q27_solution_3

- Claim: return within 8 seconds at the 95th percentile
- Claim type: fact
- Quotation:
  > return within 8 seconds at the 95th percentile
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly sets a response time of 8 seconds at the 95th percentile.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q27_recommendations_1

- Claim: Define success criteria that are specific, measurable, achievable, and relevant.
- Claim type: recommendation
- Quotation:
  > Anthropic's guidance says good success criteria are specific, measurable, achievable, and relevant.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly attributes these four qualities of good success criteria to Anthropic's guidance.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q27_recommendations_2

- Claim: Set explicit thresholds for obligation coverage, summary length, and percentile latency.
- Claim type: recommendation
- Quotation:
  > This criterion does the same for each vague word: obligation coverage against lawyer references for accuracy, a word limit for concision, and a percentile latency target for speed.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation recommends explicit measures for obligation coverage, summary length, and percentile latency.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q27_recommendations_3

- Claim: Use the 400 reference summaries for a repeatable test before the release review and after every prompt change.
- Claim type: recommendation
- Quotation:
  > Using the 400 reference summaries gives engineering a repeatable test it can run before the release review and after every prompt change.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly proposes using the 400 reference summaries for repeatable testing before release review and after each prompt change.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Source Links

Deterministic extraction; no semantic score.
Question character range: [53371, 55401)

- [Claude Platform documentation: Define success criteria and build evaluations – Define your success criteria](https://platform.claude.com/docs/en/test-and-evaluate/define-success#define-your-success-criteria)
- [Claude Platform documentation: Define success criteria and build evaluations – Common success criteria](https://platform.claude.com/docs/en/test-and-evaluate/define-success#common-success-criteria)
- [Claude Platform documentation: Define success criteria and build evaluations – Build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/define-success#build-evaluations)

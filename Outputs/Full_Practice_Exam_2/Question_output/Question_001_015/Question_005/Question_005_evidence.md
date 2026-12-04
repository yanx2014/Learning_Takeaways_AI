# Question 5

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 0/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Agentic Engineering Concepts

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 3 claim(s) assessed; material field issue(s): The field omits the offline rubric used to grade production conversations and the previous version's baseline used to detect quality regressions. The field omits prompt versioning and rollback, which enable recovery from a detected regression.
Issues:
- The field omits the offline rubric used to grade production conversations and the previous version's baseline used to detect quality regressions.
- The field omits prompt versioning and rollback, which enable recovery from a detected regression.

### Claim q5_agentic_engineering_concepts_1

- Claim: system prompt
- Claim type: fact
- Quotation:
  > A support application has just released a revised system prompt that passed the team's offline evaluation set.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The revised system prompt is the model instruction whose release and quality are being monitored.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q5_agentic_engineering_concepts_2

- Claim: offline evaluation set
- Claim type: fact
- Quotation:
  > A support application has just released a revised system prompt that passed the team's offline evaluation set.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The offline evaluation set assesses the revised prompt before release but only lightly covers some production question types.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q5_agentic_engineering_concepts_3

- Claim: production monitoring
- Claim type: fact
- Quotation:
  > Anthropic describes production monitoring as part of a complete picture alongside offline evals.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: Production monitoring detects quality regressions in real conversations after the revised prompt is released.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: CS Concepts

Verdict: **NEEDS_HUMAN_REVIEW** (score 0/100)
Explanation: The verifier reported a field-level issue despite there being no claim records.
Issues:
- The field omits versioning and rollback, general software release techniques expressed in the source as "prompt versioned" and "rollback"; the prior review also flags them as agentic, so their classification requires reconciliation.

No claim-level evidence records.


## Field: Situation

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 3 claim(s) assessed; material field issue(s): The situation omits the team's goal of detecting regressions within a day and maintaining a fast path back to the previous version.
Issues:
- The situation omits the team's goal of detecting regressions within a day and maintaining a fast path back to the previous version.

### Claim q5_situation_1

- Claim: A revised system prompt passed offline evaluation
- Claim type: fact
- Quotation:
  > A support application has just released a revised system prompt that passed the team's offline evaluation set.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly states that the released revised system prompt passed the team's offline evaluation set.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q5_situation_2

- Claim: production traffic includes lightly covered question types
- Claim type: fact
- Quotation:
  > Production traffic includes question types the set covers only lightly
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly says production traffic includes question types covered only lightly by the evaluation set.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q5_situation_3

- Claim: creating a risk of undetected quality regressions
- Claim type: inference
- Quotation:
  > the team wants to detect any regression within a day
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: Light evaluation coverage supports the inference that production quality regressions could go undetected, consistent with the team's detection goal.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q5_solution_1

- Claim: Grade a daily sample of production conversations with the offline rubric
- Claim type: fact
- Quotation:
  > Grade a daily sample of production conversations with the offline rubric
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly calls for grading a daily sample of production conversations with the offline rubric.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q5_solution_2

- Claim: compare scores with the previous version's baseline
- Claim type: fact
- Quotation:
  > compare scores with the previous version's baseline
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly calls for comparing scores with the previous version's baseline.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q5_solution_3

- Claim: roll back through the prompt version if quality drops
- Claim type: fact
- Quotation:
  > roll back through the prompt version if quality drops
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly calls for rolling back the prompt version if quality drops.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q5_recommendations_1

- Claim: Grade a daily sample of production conversations with the offline rubric, compare scores with the previous version's baseline, and roll back through the prompt version if quality drops.
- Claim type: recommendation
- Quotation:
  > Grade a daily sample of production conversations with the offline rubric, compare scores with the previous version's baseline, and roll back through the prompt version if quality drops
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends daily grading, comparison with the previous baseline, and prompt rollback if quality drops.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q5_recommendations_2

- Claim: Monitor real production traffic alongside offline evaluations.
- Claim type: recommendation
- Quotation:
  > Offline evaluations cannot cover everything production sends, so a release needs monitoring on real traffic.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation recommends monitoring real production traffic alongside offline evaluations because offline sets cannot cover everything production sends.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Source Links

Deterministic extraction; no semantic score.
Question character range: [7319, 9530)

- [Anthropic Engineering: Demystifying evals for AI agents – How evals fit with other methods for a holistic understanding of agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#how-evals-fit-with-other-methods-for-a-holistic-understanding-of-agents)
- [Anthropic Engineering: Demystifying evals for AI agents – Maintain and use the eval long-term](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#maintain-and-use-the-eval-long-term)
- [Claude Platform documentation: Define success criteria and build evaluations – Grade your evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#grade-your-evaluations)

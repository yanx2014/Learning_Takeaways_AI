# Question 20

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Agentic Engineering Concepts

Verdict: **SUPPORTED** (score 100/100)
Explanation: 1/1 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q20_agentic_engineering_concepts_1

- Claim: production system prompt
- Claim type: fact
- Quotation:
  > A support team edits its production system prompt directly in an admin console whenever an operator reports a bad response.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The production system prompt is the model instruction whose changes drive the configuration and reproducibility problem.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: CS Concepts

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 7 claim(s) assessed; material field issue(s): The field omits the source's change review practice: "review changes like code". The field omits recording the "prompt version used by each release", a version traceability practice central to diagnosing failures.
Issues:
- The field omits the source's change review practice: "review changes like code".
- The field omits recording the "prompt version used by each release", a version traceability practice central to diagnosing failures.

### Claim q20_cs_concepts_1

- Claim: versioned files
- Claim type: fact
- Quotation:
  > Storing prompts as versioned files gives every change a history, an author, and a diff
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: Versioned files preserve change history and enable retrieval of earlier versions.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q20_cs_concepts_2

- Claim: source control
- Claim type: fact
- Quotation:
  > Keep prompts as versioned files in source control
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: Source control manages changes to files and is explicitly recommended.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q20_cs_concepts_3

- Claim: diff
- Claim type: fact
- Quotation:
  > Storing prompts as versioned files gives every change a history, an author, and a diff
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: A diff represents changes between versions and supports inspection of prompt edits.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q20_cs_concepts_4

- Claim: evaluation set
- Claim type: fact
- Quotation:
  > run the evaluation set in CI on each change
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: An evaluation set supplies test cases for detecting changes in behavior.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q20_cs_concepts_5

- Claim: CI
- Claim type: fact
- Quotation:
  > running the evaluation set in CI catches regressions before they reach production
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: CI runs the evaluation set on changes to catch regressions before production.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q20_cs_concepts_6

- Claim: regressions
- Claim type: fact
- Quotation:
  > running the evaluation set in CI catches regressions before they reach production
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: Regressions are failures introduced by changes, which the proposed evaluations aim to catch.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q20_cs_concepts_7

- Claim: Rollback
- Claim type: fact
- Quotation:
  > Rollback then means deploying a known earlier version rather than reconstructing old text.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: Rollback restores a known earlier deployed version when needed.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Situation

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q20_situation_1

- Claim: A support team editing its production system prompt directly
- Claim type: fact
- Quotation:
  > A support team edits its production system prompt directly in an admin console whenever an operator reports a bad response.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly says the support team edits its production system prompt directly in an admin console.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q20_situation_2

- Claim: cannot reproduce earlier behavior or determine whether new failures came from a prompt edit or another change
- Claim type: fact
- Quotation:
  > After several weeks it cannot reproduce earlier behavior, and it cannot tell whether new failures came from a prompt edit or from something else that changed.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly states both the inability to reproduce earlier behavior and the uncertainty about the cause of new failures.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 4/4 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q20_solution_1

- Claim: Keep prompts as versioned files in source control
- Claim type: fact
- Quotation:
  > Keep prompts as versioned files in source control
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly recommends keeping prompts as versioned files in source control.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q20_solution_2

- Claim: review changes like code
- Claim type: fact
- Quotation:
  > review changes like code
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly recommends reviewing prompt changes like code.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q20_solution_3

- Claim: run the evaluation set in CI on each change
- Claim type: fact
- Quotation:
  > run the evaluation set in CI on each change
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly recommends running the evaluation set in CI on each change.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q20_solution_4

- Claim: record the prompt version used by each release
- Claim type: fact
- Quotation:
  > record the prompt version used by each release
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly recommends recording the prompt version used by each release.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **SUPPORTED** (score 100/100)
Explanation: 4/4 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q20_recommendations_1

- Claim: Keep prompts as versioned files in source control.
- Claim type: recommendation
- Quotation:
  > Keep prompts as versioned files in source control
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends keeping prompts as versioned files in source control.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q20_recommendations_2

- Claim: Review changes like code.
- Claim type: recommendation
- Quotation:
  > review changes like code
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends reviewing prompt changes like code.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q20_recommendations_3

- Claim: Run the evaluation set in CI on each change.
- Claim type: recommendation
- Quotation:
  > run the evaluation set in CI on each change
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends running the evaluation set in CI on each change.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q20_recommendations_4

- Claim: Record the prompt version used by each release.
- Claim type: recommendation
- Quotation:
  > record the prompt version used by each release
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends recording the prompt version used by each release.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Source Links

Deterministic extraction; no semantic score.
Question character range: [37339, 39321)

- [Claude Platform documentation: Define success criteria and build evaluations – Build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#build-evaluations)
- [Anthropic Engineering: Demystifying evals for AI agents – Maintain and use the eval long-term](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#maintain-and-use-the-eval-long-term)
- [Anthropic Engineering: Demystifying evals for AI agents – Capability vs. regression evals](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#capability-vs-regression-evals)

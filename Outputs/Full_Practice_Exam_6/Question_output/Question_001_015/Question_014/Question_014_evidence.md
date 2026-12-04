# Question 14

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Agentic Engineering Concepts

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 1 claim(s) assessed; material field issue(s): The field omits the model evaluation loop: defining success criteria, building an evaluation set from representative failures, and comparing proposed prompt wording for improvements and regressions.
Issues:
- The field omits the model evaluation loop: defining success criteria, building an evaluation set from representative failures, and comparing proposed prompt wording for improvements and regressions.

### Claim q14_agentic_engineering_concepts_1

- Claim: engineering prompts
- Claim type: fact
- Quotation:
  > Anthropic's guidance is to define success criteria and test against them before engineering prompts.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly identifies engineering prompts as the activity to follow defining success criteria and testing against them.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: CS Concepts

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q14_cs_concepts_1

- Claim: test cases
- Claim type: fact
- Quotation:
  > Collecting real failing claims and recording the correct decision for each turns the failure pattern into test cases.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly identifies recorded failing claims and correct decisions as test cases.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q14_cs_concepts_2

- Claim: evaluation set
- Claim type: fact
- Quotation:
  > Adding them to the evaluation set lets every proposed wording be measured on the same inputs, including the ten original examples, so the team sees improvements and regressions together.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The source explicitly uses an evaluation set to compare proposed wording against the same inputs.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q14_cs_concepts_3

- Claim: regressions
- Claim type: fact
- Quotation:
  > The winning wording is then chosen on evidence, and the new cases protect against future regressions.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly describes the new cases as protection against future regressions.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Situation

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q14_situation_1

- Claim: A claims-triage prompt succeeds on ten development examples but fails on real claims with multiple dates and conflicting adjuster notes
- Claim type: fact
- Quotation:
  > A claims-triage prompt works well on the ten examples used during development but fails on real claims that contain several dates and conflicting adjuster notes.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question states that the prompt works on ten development examples but fails on real claims with several dates and conflicting adjuster notes.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q14_situation_2

- Claim: the team cannot show which proposed wording fix helps
- Claim type: fact
- Quotation:
  > Different team members have proposed different wording fixes, and nobody can show which one helps.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question states that team members proposed different wording fixes and nobody can show which one helps.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q14_solution_1

- Claim: Collect representative failing claims, record the correct decision for each, add them to the evaluation set, and compare each proposed wording against that set
- Claim type: fact
- Quotation:
  > Collect representative failing claims, record the correct decision for each, add them to the evaluation set, and compare each proposed wording against that set
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The claim exactly states the correct approach given in the source.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q14_solution_2

- Claim: including the ten original examples, to identify improvements and regressions
- Claim type: fact
- Quotation:
  > Adding them to the evaluation set lets every proposed wording be measured on the same inputs, including the ten original examples, so the team sees improvements and regressions together.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly includes the ten original examples and measuring improvements and regressions together.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q14_recommendations_1

- Claim: Collect representative failing claims, record the correct decision for each, add them to the evaluation set, and compare each proposed wording against that set.
- Claim type: recommendation
- Quotation:
  > Collect representative failing claims, record the correct decision for each, add them to the evaluation set, and compare each proposed wording against that set
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends collecting representative failures, recording correct decisions, adding them to the evaluation set, and comparing proposed wording.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q14_recommendations_2

- Claim: Define success criteria and test against them before engineering prompts.
- Claim type: recommendation
- Quotation:
  > Anthropic's guidance is to define success criteria and test against them before engineering prompts.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation attributes defining success criteria and testing against them before engineering prompts to Anthropic's guidance.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q14_recommendations_3

- Claim: Choose the winning wording based on evidence.
- Claim type: recommendation
- Quotation:
  > The winning wording is then chosen on evidence, and the new cases protect against future regressions.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly says to choose the winning wording based on evidence.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Source Links

Deterministic extraction; no semantic score.
Question character range: [26903, 28889)

- [Claude Platform documentation: Define success criteria and build evaluations – Build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#build-evaluations)
- [Claude Platform documentation: Prompting best practices – Use examples effectively](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#use-examples-effectively)
- [Anthropic Engineering: Demystifying evals for AI agents – Collect tasks for the initial eval dataset](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#collect-tasks-for-the-initial-eval-dataset)

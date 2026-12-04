# Question 4

## Evidence Audit

Overall verdict: **FAIL** (score 70/100)
Verification status: **FAIL** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Agentic Engineering Concepts

Verdict: **UNSUPPORTED** (score 70/100)
Explanation: At least one claim is unsupported by its declared evidence.

### Claim q4_agentic_engineering_concepts_1

- Claim: Stop hook
- Claim type: fact
- Quotation:
  > A Stop hook of type prompt
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The Stop hook triggers the completion check when Claude Code stops, making it central to the requested setup.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q4_agentic_engineering_concepts_2

- Claim: prompt-based hooks
- Claim type: fact
- Quotation:
  > prompt-based hooks (type: "prompt") that use an LLM to evaluate whether to allow or block an action
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: Prompt-based hooks use a model to decide whether an action should proceed, directly matching the requested completion judgment.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q4_agentic_engineering_concepts_3

- Claim: hook input
- Claim type: fact
- Quotation:
  > A prompt-based hook sends the hook input and your prompt to a Claude model
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **85/100**
- Relevance explanation: Hook input supplies context to the model evaluating whether Claude Code should continue.
- Composite score: **85**/100
- Final verdict: **NEEDS_HUMAN_REVIEW**
- Final explanation: Exact quotation match; semantic relevance 85/100 requires human review.

### Claim q4_agentic_engineering_concepts_4

- Claim: Agent hooks
- Claim type: fact
- Quotation:
  > Agent hooks are an option when the check needs tool access.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **70/100**
- Relevance explanation: Agent hooks are a relevant alternative when the completion check requires tool access.
- Composite score: **70**/100
- Final verdict: **UNSUPPORTED**
- Final explanation: Exact text match alone is insufficient; semantic relevance 70/100 is below threshold.

## Field: CS Concepts

Verdict: **SUPPORTED** (score 95/100)
Explanation: 1/1 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q4_cs_concepts_1

- Claim: structured JSON
- Claim type: fact
- Quotation:
  > A prompt-based hook sends the hook input and your prompt to a Claude model, which responds with structured JSON containing a decision that Claude Code processes.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: The explanation explicitly identifies structured JSON as the format containing the model's decision.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

## Field: Situation

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 2 claim(s) assessed; material field issue(s): The situation omits the team's preference for configuration over custom code.
Issues:
- The situation omits the team's preference for configuration over custom code.

### Claim q4_situation_1

- Claim: Claude Code stops before completing multi-part requests
- Claim type: fact
- Quotation:
  > Claude Code to keep working when it stops before finishing each item in a multi-part request
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question states that Claude Code stops before finishing each item in a multi-part request.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q4_situation_2

- Claim: whose completion depends on reading the conversation rather than checking files or exit codes
- Claim type: fact
- Quotation:
  > Whether the work is complete depends on reading the conversation, not on any file or exit code a shell script could check.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question says completion depends on reading the conversation rather than checking files or exit codes.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 4/4 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q4_solution_1

- Claim: Configure a Stop hook of type prompt
- Claim type: fact
- Quotation:
  > A Stop hook of type prompt
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly specifies a Stop hook of type prompt.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q4_solution_2

- Claim: sends the hook input and the team's prompt to a Claude model
- Claim type: fact
- Quotation:
  > sends the hook input and the team's prompt to a Claude model
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly states that the hook sends its input and the team's prompt to a Claude model.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q4_solution_3

- Claim: returns structured JSON with a decision on whether to continue
- Claim type: fact
- Quotation:
  > which responds with structured JSON containing a decision that Claude Code processes.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation specifies structured JSON containing a decision, and the correct answer identifies it as a decision on whether to continue.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q4_solution_4

- Claim: based on whether the conversation's request is complete
- Claim type: fact
- Quotation:
  > That fits a judgment about whether the conversation's request is complete, which a shell script cannot make reliably, and it needs only configuration.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation states that the hook fits judging whether the conversation's request is complete.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q4_recommendations_1

- Claim: Use a Stop hook of type prompt to judge whether a conversation's request is complete when the check requires only configuration.
- Claim type: recommendation
- Quotation:
  > That fits a judgment about whether the conversation's request is complete, which a shell script cannot make reliably, and it needs only configuration.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation recommends a prompt-based Stop hook for judging conversation completion using configuration.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q4_recommendations_2

- Claim: Consider Agent hooks when the check needs tool access.
- Claim type: recommendation
- Quotation:
  > Agent hooks are an option when the check needs tool access.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly identifies Agent hooks as an option when a check needs tool access.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Source Links

Deterministic extraction; no semantic score.
Question character range: [6682, 8328)

- [Claude Code documentation: Hooks reference – Prompt-based hooks](https://code.claude.com/docs/en/hooks#prompt-based-hooks)
- [Claude Code documentation: Hooks reference – How prompt-based hooks work](https://code.claude.com/docs/en/hooks#how-prompt-based-hooks-work)
- [Claude Code documentation: Hooks reference – Hook events](https://code.claude.com/docs/en/hooks#hook-events)

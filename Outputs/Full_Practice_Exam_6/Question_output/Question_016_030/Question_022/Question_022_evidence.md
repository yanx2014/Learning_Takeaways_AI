# Question 22

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 100/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Agentic Engineering Concepts

Verdict: **SUPPORTED** (score 100/100)
Explanation: 5/5 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q22_agentic_engineering_concepts_1

- Claim: memory tool
- Claim type: fact
- Quotation:
  > Anthropic's multisession pattern for the memory tool sets up memory files deliberately instead of writing them ad hoc.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The memory tool provides persistent project context across the coding agent’s sessions.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q22_agentic_engineering_concepts_2

- Claim: multisession pattern
- Claim type: fact
- Quotation:
  > Anthropic's multisession pattern for the memory tool sets up memory files deliberately instead of writing them ad hoc.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The multisession pattern structures how the agent retains and restores context across sessions.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q22_agentic_engineering_concepts_3

- Claim: initializer session
- Claim type: fact
- Quotation:
  > An initializer session creates a progress log, a feature checklist that defines the scope, and a reference to any startup script.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The initializer session prepares the files later agent sessions use to recover project state and scope.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q22_agentic_engineering_concepts_4

- Claim: progress log
- Claim type: fact
- Quotation:
  > Before a session ends, it updates the progress log with what was completed and what remains, so the next session starts from an accurate point.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The progress log carries completed and remaining work into subsequent agent sessions.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q22_agentic_engineering_concepts_5

- Claim: feature checklist
- Claim type: fact
- Quotation:
  > An initializer session creates a progress log, a feature checklist that defines the scope, and a reference to any startup script.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The feature checklist defines scope and tracks verified completion across agent sessions.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: CS Concepts

Verdict: **SUPPORTED** (score 100/100)
Explanation: 1/1 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q22_cs_concepts_1

- Claim: end-to-end verification
- Claim type: fact
- Quotation:
  > mark it complete only after end-to-end verification confirms it works
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly requires end-to-end verification before marking a feature complete, addressing failures discovered in later testing.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Situation

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q22_situation_1

- Claim: A coding agent implementing a forty-feature backlog across many sessions repeatedly re-reads code
- Claim type: fact
- Quotation:
  > A coding agent on the Messages API implements a forty-feature backlog across many sessions, using the memory tool with a handler that maps /memories to per-project storage. Each new session spends its first hour re-reading code
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question states that the coding agent implements a forty-feature backlog across many sessions and repeatedly re-reads code.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q22_situation_2

- Claim: features marked done later fail end-to-end testing
- Claim type: fact
- Quotation:
  > features marked done have failed later when tested end to end
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly says features marked done later failed when tested end to end.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 4/4 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q22_solution_1

- Claim: Have an initializer session create a progress log, a feature checklist, and a pointer to the startup script before feature work
- Claim type: fact
- Quotation:
  > Have an initializer session create a progress log, a feature checklist, and a pointer to the startup script before feature work, and have each later session read them first
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly calls for the initializer to create these three resources before feature work.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q22_solution_2

- Claim: have each later session read them first
- Claim type: fact
- Quotation:
  > have each later session read them first
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly says each later session should read the resources first.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q22_solution_3

- Claim: mark a feature complete only after end-to-end verification passes
- Claim type: fact
- Quotation:
  > Mark a feature complete in the checklist only after end-to-end verification passes
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly requires end-to-end verification to pass before marking a feature complete.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q22_solution_4

- Claim: update the progress log with completed and remaining work before a session ends
- Claim type: fact
- Quotation:
  > update the progress log with completed and remaining work before a session ends
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly requires logging completed and remaining work before a session ends.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q22_recommendations_1

- Claim: Have an initializer session create a progress log, a feature checklist, and a pointer to the startup script before feature work, and have each later session read them first.
- Claim type: recommendation
- Quotation:
  > Have an initializer session create a progress log, a feature checklist, and a pointer to the startup script before feature work, and have each later session read them first
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends creating these project-state files during initialization and reading them at the start of later sessions.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q22_recommendations_2

- Claim: Work on one feature at a time and mark it complete only after end-to-end verification confirms it works.
- Claim type: recommendation
- Quotation:
  > The pattern's key principle is to work on one feature at a time and to mark it complete only after end-to-end verification confirms it works, not when the code is written.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends working on one feature at a time and marking it complete only after successful end-to-end verification.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q22_recommendations_3

- Claim: Before a session ends, update the progress log with what was completed and what remains.
- Claim type: recommendation
- Quotation:
  > Before a session ends, it updates the progress log with what was completed and what remains, so the next session starts from an accurate point.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends updating the progress log with completed and remaining work before each session ends.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Source Links

Deterministic extraction; no semantic score.
Question character range: [43233, 46108)

- [Claude Platform documentation: Memory tool – Multisession software development pattern](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool#multisession-software-development-pattern)
- [Claude Platform documentation: Memory tool – How it works](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool#how-it-works)
- [Anthropic Engineering: Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)

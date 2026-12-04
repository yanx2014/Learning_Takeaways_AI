# Question 26

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 85/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Situation

Verdict: **SUPPORTED** (score 100/100)
Explanation: 1/1 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q26_situation

- Claim: Developers spend many turns correcting results from short Claude Code requests for small tasks.
- Claim type: fact
- Quotation:
  > Developers on a team give Claude Code short requests such as "add tests for foo.py" or "add a calendar widget," then spend many turns correcting the results.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly describes developers making short Claude Code requests and spending many turns correcting the results.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q26_solution_scope

- Claim: Scope each task by naming the file, scenario, and testing preferences, such as a specific edge case and no mocks
- Claim type: fact
- Quotation:
  > Scope each task by naming the file, the scenario to cover, and any testing preferences, such as a specific edge case and no mocks
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The claim accurately restates the first correct practice, including its examples of an edge case and avoiding mocks.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q26_solution_pattern

- Claim: point Claude to an existing implementation in the codebase as the pattern to follow
- Claim type: fact
- Quotation:
  > Point Claude to an existing implementation in the codebase as the pattern to follow, such as a similar widget on the same page
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The claim accurately restates the second correct practice of referencing an existing implementation as a pattern.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: CS Concepts

Verdict: **NEEDS_HUMAN_REVIEW** (score 85/100)
Explanation: 2/3 claims supported; 1 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q26_cs_edge_case

- Claim: edge case
- Claim type: fact
- Quotation:
  > The documentation's example turns "add tests for foo.py" into a test for a specific logged-out edge case, without mocks.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly identifies a logged-out edge case as the scenario for a scoped test request.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q26_cs_mocks

- Claim: mocks
- Claim type: fact
- Quotation:
  > The documentation's example turns "add tests for foo.py" into a test for a specific logged-out edge case, without mocks.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly mentions avoiding mocks as a testing preference in the scoped request.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q26_cs_git_history

- Claim: git history
- Claim type: fact
- Quotation:
  > Pointing Claude to sources, such as a file's git history, is a related practice for questions about why code looks the way it does.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **85/100**
- Relevance explanation: The explanation explicitly mentions a file's git history as a related source for understanding existing code.
- Composite score: **85**/100
- Final verdict: **NEEDS_HUMAN_REVIEW**
- Final explanation: Exact quotation match; semantic relevance 85/100 requires human review.

## Field: Agentic Engineering Concepts

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q26_agent_scope

- Claim: scoping the task
- Claim type: fact
- Quotation:
  > Scoping the task means specifying which file, what scenario, and any testing preferences.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly identifies scoping the task as specifying the file, scenario, and testing preferences.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q26_agent_patterns

- Claim: referencing existing patterns
- Claim type: fact
- Quotation:
  > The same guidance recommends referencing existing patterns: pointing Claude to how similar features are already implemented in the codebase.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends referencing existing patterns by pointing Claude to similar implementations in the codebase.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q26_recommend_scope

- Claim: Scope each task by naming the file, the scenario to cover, and any testing preferences, such as a specific edge case and no mocks.
- Claim type: recommendation
- Quotation:
  > Scope each task by naming the file, the scenario to cover, and any testing preferences, such as a specific edge case and no mocks
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends naming the file, scenario, and testing preferences, including the edge case and no-mocks example.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q26_recommend_pattern

- Claim: Point Claude to an existing implementation in the codebase as the pattern to follow, such as a similar widget on the same page.
- Claim type: recommendation
- Quotation:
  > The same guidance recommends referencing existing patterns: pointing Claude to how similar features are already implemented in the codebase.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation recommends referencing existing implementations and gives a similar widget as the pattern for a calendar widget.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q26_recommend_sources

- Claim: Point Claude to sources, such as a file's git history, for questions about why code looks the way it does.
- Claim type: recommendation
- Quotation:
  > Pointing Claude to sources, such as a file's git history, is a related practice for questions about why code looks the way it does.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly identifies pointing Claude to git history as a related practice for understanding why code looks as it does.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Links

Verdict: **SUPPORTED** (score 90/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q26_link_context

- Claim: Claude Code documentation: Best practices for Claude Code – Provide specific context in your prompts: https://code.claude.com/docs/en/best-practices#provide-specific-context-in-your-prompts
- Claim type: fact
- Quotation:
  > https://code.claude.com/docs/en/best-practices#provide-specific-context-in-your-prompts
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The supplied reference exactly matches the link and identifies guidance directly relevant to the question’s two recommended practices.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q26_link_communicate

- Claim: Claude Code documentation: Best practices for Claude Code – Communicate effectively: https://code.claude.com/docs/en/best-practices#communicate-effectively
- Claim type: fact
- Quotation:
  > https://code.claude.com/docs/en/best-practices#communicate-effectively
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **90/100**
- Relevance explanation: The supplied reference exactly matches the link and identifies the broader communication guidance relevant to making requests more effective.
- Composite score: **90**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 90/100 meets the support threshold.

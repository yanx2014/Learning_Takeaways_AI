# Question 13

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 85/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Agentic Engineering Concepts

Verdict: **SUPPORTED** (score 100/100)
Explanation: 4/4 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q13_agentic_engineering_concepts_1

- Claim: allowedTools
- Claim type: fact
- Quotation:
  > allowedTools pre-approves the read-only investigation tools, so those calls run without interruption.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The source identifies allowedTools as the mechanism for pre-approving read-only agent tools.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q13_agentic_engineering_concepts_2

- Claim: canUseTool callback
- Claim type: fact
- Quotation:
  > The deploy tool is left out of that list, so its calls reach the canUseTool callback, which fires when Claude wants a tool that nothing earlier has approved.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The canUseTool callback handles the deploy request and obtains a release manager's approval decision.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q13_agentic_engineering_concepts_3

- Claim: external approval
- Claim type: fact
- Quotation:
  > each production rollout must receive an external approval from the release manager.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: External approval is required from the release manager before each production rollout.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q13_agentic_engineering_concepts_4

- Claim: permission controls
- Claim type: fact
- Quotation:
  > The Agent SDK's permission controls let different tools follow different rules.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The source describes permission controls as governing different rules for the agent's tools.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: CS Concepts

Verdict: **NEEDS_HUMAN_REVIEW** (score 85/100)
Explanation: 0/1 claims supported; 1 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q13_cs_concepts_1

- Claim: tests
- Claim type: fact
- Quotation:
  > inspects a release, runs tests
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **85/100**
- Relevance explanation: The question explicitly says the deployment agent runs tests, a general software engineering technique.
- Composite score: **85**/100
- Final verdict: **NEEDS_HUMAN_REVIEW**
- Final explanation: Exact quotation match; semantic relevance 85/100 requires human review.

## Field: Situation

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q13_situation_1

- Claim: A TypeScript deployment agent needs uninterrupted read-only investigation
- Claim type: fact
- Quotation:
  > A TypeScript deployment agent built on the Claude Agent SDK inspects a release, runs tests, and can request a production rollout through a deploy tool. Read-only investigation should run without interruption
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly describes a TypeScript deployment agent whose read-only investigation should run without interruption.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q13_situation_2

- Claim: each production rollout requires external approval from the release manager
- Claim type: fact
- Quotation:
  > each production rollout must receive an external approval from the release manager
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly requires external approval from the release manager for each production rollout.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q13_solution_1

- Claim: Pre-approve the read-only tools with allowedTools
- Claim type: fact
- Quotation:
  > Pre-approve the read-only tools with allowedTools
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly pre-approves read-only tools using allowedTools.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q13_solution_2

- Claim: handle the deploy tool in a canUseTool callback that asks the release manager and allows the call only after approval
- Claim type: fact
- Quotation:
  > handle the deploy tool in a canUseTool callback that asks the release manager and allows the call only after approval
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly requires the canUseTool callback to obtain release manager approval before allowing deployment.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **SUPPORTED** (score 100/100)
Explanation: 1/1 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q13_recommendations_1

- Claim: Pre-approve the read-only tools with allowedTools, and handle the deploy tool in a canUseTool callback that asks the release manager and allows the call only after approval
- Claim type: recommendation
- Quotation:
  > Pre-approve the read-only tools with allowedTools, and handle the deploy tool in a canUseTool callback that asks the release manager and allows the call only after approval
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends pre-approving read-only tools and using the callback to obtain release-manager approval before allowing deployment.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Source Links

Deterministic extraction; no semantic score.
Question character range: [22499, 24431)

- [Claude Code documentation: Configure permissions – Allow and deny rules](https://code.claude.com/docs/en/agent-sdk/permissions#allow-and-deny-rules)
- [Claude Code documentation: Handle approvals and user input – Handle tool approval requests](https://code.claude.com/docs/en/agent-sdk/user-input#handle-tool-approval-requests)
- [Claude Code documentation: Configure permissions – How permissions are evaluated](https://code.claude.com/docs/en/agent-sdk/permissions#how-permissions-are-evaluated)

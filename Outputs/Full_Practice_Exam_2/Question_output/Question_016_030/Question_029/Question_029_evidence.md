# Question 29

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Agentic Engineering Concepts

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q29_agentic_engineering_concepts_1

- Claim: least-privilege principle
- Claim type: fact
- Quotation:
  > This follows the least-privilege principle: the agent gets exactly the authority routine refunds require.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly applies the least-privilege principle to limiting the agent's refund authority.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q29_agentic_engineering_concepts_2

- Claim: approval callback
- Claim type: fact
- Quotation:
  > The Agent SDK's approval callback fires when Claude wants to use a tool that nothing earlier has approved, so a person can allow or deny the call.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation identifies the approval callback as the mechanism for allowing or denying a tool call.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q29_agentic_engineering_concepts_3

- Claim: explicit human approval
- Claim type: fact
- Quotation:
  > Route refunds above the threshold to a person through the SDK's approval callback, so they run only after explicit human approval
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer requires explicit human approval before above-threshold refunds run.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: CS Concepts

Verdict: **SUPPORTED** (score 95/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q29_cs_concepts_1

- Claim: maximum amount
- Claim type: fact
- Quotation:
  > A maximum amount and a fixed set of allowed fields mean an oversized or malformed refund is rejected before any payment is made.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: The maximum amount is a validation constraint that rejects oversized refunds before payment.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

### Claim q29_cs_concepts_2

- Claim: allowed fields
- Claim type: fact
- Quotation:
  > A maximum amount and a fixed set of allowed fields mean an oversized or malformed refund is rejected before any payment is made.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: The allowed fields define a validation constraint that rejects malformed refund requests.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

## Field: Situation

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q29_situation_1

- Claim: A refund agent can issue refunds through a payments tool
- Claim type: fact
- Quotation:
  > A refund agent built on the Claude Agent SDK can look up orders and issue refunds through a payments tool.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly states that the refund agent can issue refunds through a payments tool.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q29_situation_2

- Claim: a few large refunds have caused losses
- Claim type: fact
- Quotation:
  > Most refunds are under $50, but a few large ones have caused losses.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly states that a few large refunds have caused losses.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q29_situation_3

- Claim: the team wants routine refunds automated without giving the agent unlimited authority
- Claim type: fact
- Quotation:
  > The team wants routine refunds automated without giving the agent unlimited authority.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The claim directly matches the team's stated goal in the question.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 2 claim(s) assessed; material field issue(s): The field does not explain how refunds above the executor's maximum can proceed after approval; as stated, the executor would reject them regardless of approval.
Issues:
- The field does not explain how refunds above the executor's maximum can proceed after approval; as stated, the executor would reject them regardless of approval.

### Claim q29_solution_1

- Claim: Enforce a maximum amount and allowed fields inside the payments tool's executor so refunds above the routine limit are rejected before money moves
- Claim type: fact
- Quotation:
  > Enforce a maximum amount and the allowed fields inside the payments tool's executor, so that any refund above the routine limit is rejected before money moves
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The source explicitly calls for enforcing a maximum amount and allowed fields in the payments tool executor before money moves.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q29_solution_2

- Claim: route refunds above the threshold to a person through the SDK's approval callback so they run only after explicit human approval
- Claim type: fact
- Quotation:
  > Route refunds above the threshold to a person through the SDK's approval callback, so they run only after explicit human approval
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The source explicitly calls for routing above-threshold refunds through the SDK approval callback for explicit human approval.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 2 claim(s) assessed; material field issue(s): The recommendations do not explain how an above-limit refund can proceed after approval when the executor rejects all refunds above the routine limit.
Issues:
- The recommendations do not explain how an above-limit refund can proceed after approval when the executor rejects all refunds above the routine limit.

### Claim q29_recommendations_1

- Claim: Enforce a maximum amount and the allowed fields inside the payments tool's executor, so that any refund above the routine limit is rejected before money moves.
- Claim type: recommendation
- Quotation:
  > Enforce a maximum amount and the allowed fields inside the payments tool's executor, so that any refund above the routine limit is rejected before money moves
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends enforcing the maximum amount and allowed fields in the payments tool executor before money moves.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q29_recommendations_2

- Claim: Route refunds above the threshold to a person through the SDK's approval callback, so they run only after explicit human approval.
- Claim type: recommendation
- Quotation:
  > Route refunds above the threshold to a person through the SDK's approval callback, so they run only after explicit human approval
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends routing above-threshold refunds through the SDK approval callback for explicit human approval.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Source Links

Deterministic extraction; no semantic score.
Question character range: [55497, 57781)

- [Claude Code documentation: Handle approvals and user input – Handle tool approval requests](https://code.claude.com/docs/en/agent-sdk/user-input#handle-tool-approval-requests)
- [Claude Code documentation: Securely deploying AI agents – Least privilege](https://code.claude.com/docs/en/agent-sdk/secure-deployment#least-privilege)
- [Claude Code documentation: Configure permissions – How permissions are evaluated](https://code.claude.com/docs/en/agent-sdk/permissions#how-permissions-are-evaluated)

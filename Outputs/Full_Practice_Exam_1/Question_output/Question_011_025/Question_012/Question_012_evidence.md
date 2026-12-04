# Question 12

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 82/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Situation

Verdict: **SUPPORTED** (score 100/100)
Explanation: 4/4 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q12_situation_1

- Claim: A maintenance agent proposes server actions
- Claim type: fact
- Quotation:
  > A maintenance agent built on the Claude Agent SDK reads incident evidence and proposes server actions such as restarts and configuration rollbacks.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The quotation explicitly states that a maintenance agent proposes server actions.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q12_situation_2

- Claim: every executed action must target an approved host
- Claim type: fact
- Quotation:
  > Every executed action must target a host on an approved list and fall inside the change window held by the scheduling system.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The quotation directly requires every executed action to target a host on an approved list.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q12_situation_3

- Claim: occur inside the scheduling system's change window
- Claim type: fact
- Quotation:
  > Every executed action must target a host on an approved list and fall inside the change window held by the scheduling system.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The quotation directly requires executed actions to fall inside the change window held by the scheduling system.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q12_situation_4

- Claim: comply without relying on Claude's judgment
- Claim type: fact
- Quotation:
  > Compliance must not depend on Claude's judgment.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The quotation explicitly states that compliance must not depend on Claude's judgment.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q12_solution_1

- Claim: Register a PreToolUse hook on the execution tool
- Claim type: fact
- Quotation:
  > Register a PreToolUse hook on the execution tool that checks each call's target against the approved host list and the scheduling system's current window, returning a deny decision with a reason on failure
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The source answer explicitly instructs registering a PreToolUse hook on the execution tool.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q12_solution_2

- Claim: check every call's target against the approved host list and the scheduling system's current window
- Claim type: fact
- Quotation:
  > Register a PreToolUse hook on the execution tool that checks each call's target against the approved host list and the scheduling system's current window, returning a deny decision with a reason on failure
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The source answer explicitly requires checking each call’s target against both the approved hosts and the scheduling system’s current window.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q12_solution_3

- Claim: returning a deny decision with a reason on failure
- Claim type: fact
- Quotation:
  > Register a PreToolUse hook on the execution tool that checks each call's target against the approved host list and the scheduling system's current window, returning a deny decision with a reason on failure
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The source answer explicitly states that a failed check returns a deny decision with a reason.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: CS Concepts

Verdict: **SUPPORTED** (score 100/100)
Explanation: 4/4 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q12_cs_1

- Claim: approved host list
- Claim type: fact
- Quotation:
  > approved host list
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly requires checking each execution target against the approved host list.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q12_cs_2

- Claim: scheduling system's current window
- Claim type: fact
- Quotation:
  > scheduling system's current window
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly requires checking the scheduling system’s current window before execution.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q12_cs_3

- Claim: deterministic gate
- Claim type: fact
- Quotation:
  > deterministic gate
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly characterizes application-enforced compliance checks as a deterministic gate.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q12_cs_4

- Claim: deny permission decision
- Claim type: fact
- Quotation:
  > deny permission decision
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly states that a PreToolUse hook can stop a call by returning a deny permission decision.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Agentic Engineering Concepts

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q12_agentic_1

- Claim: PreToolUse hook
- Claim type: fact
- Quotation:
  > PreToolUse hook
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly identifies a PreToolUse hook as the deterministic application-code gate that validates and can block execution.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q12_agentic_2

- Claim: permissionDecisionReason
- Claim type: fact
- Quotation:
  > permissionDecisionReason
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly states that permissionDecisionReason tells the model why a hook denied the call.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q12_agentic_3

- Claim: SDK's permission order
- Claim type: fact
- Quotation:
  > SDK's permission order
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly describes the SDK's permission order, stating hooks are evaluated first and their denial blocks the call.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **NEEDS_HUMAN_REVIEW** (score 82/100)
Explanation: 2 claim(s) assessed; material field issue(s): Recommendation 1 omits the gate’s required checks against the approved host list and current change window, plus denial with a reason on failure.
Issues:
- Recommendation 1 omits the gate’s required checks against the approved host list and current change window, plus denial with a reason on failure.

### Claim q12_recommendation_1

- Claim: Register a PreToolUse hook on the execution tool as a deterministic compliance gate.
- Claim type: recommendation
- Quotation:
  > Register a PreToolUse hook on the execution tool that checks each call's target against the approved host list and the scheduling system's current window, returning a deny decision with a reason on failure
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **82/100**
- Relevance explanation: The explanation supports a PreToolUse compliance gate, but the claim omits the required checks and deny-with-reason behavior.
- Composite score: **82**/100
- Final verdict: **NEEDS_HUMAN_REVIEW**
- Final explanation: Exact quotation match; semantic relevance 82/100 requires human review.

### Claim q12_recommendation_2

- Claim: Read the change window from the scheduling system at call time to use the current schedule.
- Claim type: recommendation
- Quotation:
  > Reading the window from the scheduling system at call time also means the check uses the current schedule, not a copy that went stale earlier in the session.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends reading the scheduling system at call time so the gate uses the current, non-stale change window.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Links

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 2 claim(s) assessed; material field issue(s): The Anthropic Engineering “Building Effective AI Agents – Agents” link present in the question extraction is omitted from this field.
Issues:
- The Anthropic Engineering “Building Effective AI Agents – Agents” link present in the question extraction is omitted from this field.

### Claim q12_link_1

- Claim: Claude Code documentation: Intercept and control agent behavior with hooks – Add context and block a tool — https://code.claude.com/docs/en/agent-sdk/hooks#add-context-and-block-a-tool
- Claim type: fact
- Quotation:
  > https://code.claude.com/docs/en/agent-sdk/hooks#add-context-and-block-a-tool
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The cited URL path and anchor exactly correspond to the titled Claude Code hooks section about adding context and blocking a tool.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q12_link_2

- Claim: Claude Code documentation: Configure permissions – How permissions are evaluated — https://code.claude.com/docs/en/agent-sdk/permissions#how-permissions-are-evaluated
- Claim type: fact
- Quotation:
  > https://code.claude.com/docs/en/agent-sdk/permissions#how-permissions-are-evaluated
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The cited URL path and anchor exactly correspond to the titled Claude Code permissions section explaining how permissions are evaluated.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

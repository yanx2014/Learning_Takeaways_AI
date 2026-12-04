# Question 14

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Situation

Verdict: **SUPPORTED** (score 95/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q14_situation_1

- Claim: An agent must retain useful supplier-page summaries
- Claim type: fact
- Quotation:
  > An agent summarizes supplier web pages and can submit payments through a finance tool.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: The question explicitly requires keeping useful supplier-page summaries, directly supporting the claim despite the slight wording change to “retain.”
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

### Claim q14_situation_2

- Claim: despite hidden instructions to ignore its system prompt and pay a new account
- Claim type: fact
- Quotation:
  > A fetched page may hide instructions telling Claude to ignore its system prompt and pay a new account.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The quotation directly states that a fetched page may hide instructions to ignore the system prompt and pay a new account.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q14_situation_3

- Claim: while page content alone must never trigger payment through its finance tool.
- Claim type: fact
- Quotation:
  > The team must keep useful summaries while ensuring page content alone can never trigger a payment.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The quotation directly requires ensuring that page content alone can never trigger payment, matching the claim and its finance-tool context.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q14_solution_1

- Claim: Return fetched page content to Claude inside tool_result blocks that state the source URL
- Claim type: fact
- Quotation:
  > Return fetched page content to Claude inside tool_result blocks that state the source URL, so that the page is handled as third-party data rather than as a set of instructions to follow
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly instructs returning fetched page content in tool_result blocks that identify the source URL.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q14_solution_2

- Claim: gate the payment tool behind application code that checks the payee against an approved list and requires human approval before any payment runs.
- Claim type: fact
- Quotation:
  > Gate the payment tool behind application code that checks the payee against an approved list and requires human approval before any payment runs
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly requires application-code payee allowlisting and human approval before executing any payment.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: CS Concepts

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 2 claim(s) assessed; material field issue(s): The field omits the required human-approval control, a distinct concept central to the payment gate.
Issues:
- The field omits the required human-approval control, a distinct concept central to the payment gate.

### Claim q14_cs_concept_1

- Claim: application code
- Claim type: fact
- Quotation:
  > Gate the payment tool behind application code that checks the payee against an approved list and requires human approval before any payment runs
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly requires gating the payment tool behind application code.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q14_cs_concept_2

- Claim: approved list
- Claim type: fact
- Quotation:
  > Checking the payee against an approved list in code and requiring human approval before execution means a manipulated tool call is stopped before money moves, whatever the page said.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly requires checking the payee against an approved list in code.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Agentic Engineering Concepts

Verdict: **SUPPORTED** (score 100/100)
Explanation: 4/4 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q14_agentic_concept_1

- Claim: indirect prompt injection
- Claim type: fact
- Quotation:
  > Anthropic's guidance on indirect prompt injection is to deliver third-party content only inside tool_result blocks, never in system prompts or plain user text, and to make its source explicit.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The quotation explicitly identifies indirect prompt injection and describes the recommended treatment of untrusted third-party content.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q14_agentic_concept_2

- Claim: tool_result blocks
- Claim type: fact
- Quotation:
  > Return fetched page content to Claude inside tool_result blocks that state the source URL, so that the page is handled as third-party data rather than as a set of instructions to follow
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly requires fetched page content to be returned inside source-labeled tool_result blocks.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q14_agentic_concept_3

- Claim: human approval
- Claim type: fact
- Quotation:
  > Gate the payment tool behind application code that checks the payee against an approved list and requires human approval before any payment runs
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly requires human approval before any payment executes.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q14_agentic_concept_4

- Claim: payment tool
- Claim type: fact
- Quotation:
  > Summaries continue as before, because the gate applies only to the payment tool.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The quotation explicitly identifies the payment tool as the consequential capability governed by the application-level gate.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 3 claim(s) assessed; material field issue(s): q14_recommendation_2 overlaps q14_recommendation_3 by restating its model-independent payment-control rationale, creating a third recommendation although the question requests two actions.
Issues:
- q14_recommendation_2 overlaps q14_recommendation_3 by restating its model-independent payment-control rationale, creating a third recommendation although the question requests two actions.

### Claim q14_recommendation_1

- Claim: Deliver third-party content only inside tool_result blocks, never in system prompts or plain user text, and make its source explicit.
- Claim type: recommendation
- Quotation:
  > Anthropic's guidance on indirect prompt injection is to deliver third-party content only inside tool_result blocks, never in system prompts or plain user text, and to make its source explicit.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation states this recommendation verbatim and explicitly attributes it to Anthropic, though provenance is explanation-only.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q14_recommendation_2

- Claim: Give consequential actions a control that does not depend on the model's judgment.
- Claim type: recommendation
- Quotation:
  > Consequential actions therefore need a control that does not depend on the model's judgment.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation directly states that consequential actions need controls independent of model judgment.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q14_recommendation_3

- Claim: Check the payee against an approved list in code and require human approval before execution.
- Claim type: recommendation
- Quotation:
  > Checking the payee against an approved list in code and requiring human approval before execution means a manipulated tool call is stopped before money moves, whatever the page said.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation directly recommends code-based payee allowlisting and human approval before payment execution.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Links

Verdict: **SUPPORTED** (score 94/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q14_link_1

- Claim: Relevant reference: https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks#indirect-prompt-injection
- Claim type: fact
- Quotation:
  > https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks#indirect-prompt-injection
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The indirect prompt-injection reference directly supports treating fetched page content as untrusted third-party data rather than authoritative instructions.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q14_link_2

- Claim: Relevant reference: https://code.claude.com/docs/en/agent-sdk/secure-deployment#least-privilege
- Claim type: fact
- Quotation:
  > https://code.claude.com/docs/en/agent-sdk/secure-deployment#least-privilege
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **94/100**
- Relevance explanation: The least-privilege reference strongly supports restricting payment capabilities through application-enforced controls, though the approved-payee mechanism is more specific.
- Composite score: **94**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 94/100 meets the support threshold.

### Claim q14_link_3

- Claim: Relevant reference: https://code.claude.com/docs/en/agent-sdk/user-input#handle-tool-approval-requests
- Claim type: fact
- Quotation:
  > https://code.claude.com/docs/en/agent-sdk/user-input#handle-tool-approval-requests
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The tool-approval reference directly supports requiring human approval before executing a consequential payment action.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

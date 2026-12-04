# Question 30

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Situation

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 2 claim(s) assessed; material field issue(s): The situation omits that the assistant can call an approve_contract tool exposed by the company's MCP server.
Issues:
- The situation omits that the assistant can call an approve_contract tool exposed by the company's MCP server.

### Claim q30_situation_1

- Claim: A contract-review assistant retrieves external clauses that may contain text aimed at the model
- Claim type: fact
- Quotation:
  > A contract-review assistant retrieves clauses from external repositories and can call an approve_contract tool exposed by the company's MCP server. Retrieved clauses may contain text aimed at the model
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly states that the assistant retrieves external clauses that may contain text aimed at the model.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q30_situation_2

- Claim: approvals must reflect the signed-in employee's authorization
- Claim type: fact
- Quotation:
  > approvals must reflect only what the signed-in employee is authorized to do
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly requires approvals to reflect only what the signed-in employee is authorized to do.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q30_solution_1

- Claim: Enforce the employee's identity and approval scope inside the MCP server using the authenticated session instead of any value the model supplies
- Claim type: fact
- Quotation:
  > Enforce the employee's identity and approval scope inside the MCP server, using the authenticated session instead of any value that the model supplies
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The claim exactly matches the first correct design choice.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q30_solution_2

- Claim: return retrieved clauses as tool results naming their source repository while keeping the review policy and tool rules in trusted instructions
- Claim type: fact
- Quotation:
  > Return retrieved clauses as tool results that name their source repository, keeping the review policy and tool rules in trusted instructions
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The claim exactly matches the second correct design choice.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: CS Concepts

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 3 claim(s) assessed; material field issue(s): The field omits prompt injection, trust boundaries, and source provenance, which are central to the second design choice. Access controls and authorization substantially overlap, though both are supported.
Issues:
- The field omits prompt injection, trust boundaries, and source provenance, which are central to the second design choice.
- Access controls and authorization substantially overlap, though both are supported.

### Claim q30_cs_1

- Claim: authenticated session
- Claim type: fact
- Quotation:
  > using the authenticated session instead of any value that the model supplies
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly requires using the authenticated session to establish the employee's identity and approval scope.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q30_cs_2

- Claim: access controls
- Claim type: fact
- Quotation:
  > The MCP specification requires servers to validate tool inputs and implement proper access controls.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly identifies access controls as a server requirement.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q30_cs_3

- Claim: Authorization
- Claim type: fact
- Quotation:
  > Authorization belongs in the server that performs the approval.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly places authorization in the server performing the approval.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Agentic Engineering Concepts

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 3 claim(s) assessed; material field issue(s): The field omits server-side authorization based on the authenticated employee's identity and approval scope, and the trust boundary for third-party content.
Issues:
- The field omits server-side authorization based on the authenticated employee's identity and approval scope, and the trust boundary for third-party content.

### Claim q30_agentic_1

- Claim: MCP server
- Claim type: fact
- Quotation:
  > the company's MCP server
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly identifies the company's MCP server as exposing the approval tool.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q30_agentic_2

- Claim: tool results
- Claim type: fact
- Quotation:
  > Return retrieved clauses as tool results that name their source repository
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer directs the developer to return retrieved clauses as source-identified tool results.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q30_agentic_3

- Claim: trusted instructions
- Claim type: fact
- Quotation:
  > keeping the review policy and tool rules in trusted instructions
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer places review policy and tool rules in trusted instructions.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q30_recommendation_1

- Claim: Enforce the employee's identity and approval scope inside the MCP server using the authenticated session instead of any value the model supplies.
- Claim type: recommendation
- Quotation:
  > Enforce the employee's identity and approval scope inside the MCP server, using the authenticated session instead of any value that the model supplies
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends server-side authorization based on the authenticated employee session rather than model-supplied values.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q30_recommendation_2

- Claim: Return retrieved clauses as tool results that name their source repository, keeping the review policy and tool rules in trusted instructions.
- Claim type: recommendation
- Quotation:
  > Return retrieved clauses as tool results that name their source repository, keeping the review policy and tool rules in trusted instructions
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends source-labeled tool results for retrieved clauses and keeping review policy and tool rules in trusted instructions.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Links

Verdict: **SUPPORTED** (score 95/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q30_link_1

- Claim: Model Context Protocol: Tools – Security considerations: https://modelcontextprotocol.io/specification/2025-11-25/server/tools#security-considerations
- Claim type: fact
- Quotation:
  > https://modelcontextprotocol.io/specification/2025-11-25/server/tools#security-considerations
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: The referenced MCP tool security section directly relates to server-side access controls for the approval tool.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

### Claim q30_link_2

- Claim: Claude Platform documentation: Mitigate jailbreaks and prompt injections – Indirect prompt injection: https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks#indirect-prompt-injection
- Claim type: fact
- Quotation:
  > https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks#indirect-prompt-injection
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The referenced indirect prompt injection guidance directly relates to handling retrieved clauses as untrusted tool results with explicit sources.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q30_link_3

- Claim: Model Context Protocol: Understanding Authorization in MCP: https://modelcontextprotocol.io/docs/tutorials/security/authorization
- Claim type: fact
- Quotation:
  > https://modelcontextprotocol.io/docs/tutorials/security/authorization
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: The MCP authorization reference directly relates to enforcing the employee’s identity and approval scope on the server.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

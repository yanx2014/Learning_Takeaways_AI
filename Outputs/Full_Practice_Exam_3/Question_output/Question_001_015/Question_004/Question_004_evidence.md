# Question 4

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 100/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Situation

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q4_situation_agent_capabilities

- Claim: A travel agent built on the Claude Agent SDK reads untrusted hotel web pages and can change bookings through an internal API that needs an API key
- Claim type: fact
- Quotation:
  > A travel agent built on the Claude Agent SDK reads untrusted hotel web pages and can change bookings through an internal API that needs an API key.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The field reproduces the question’s agent framework, untrusted web access, booking authority, internal API, and API-key requirement exactly.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q4_situation_hidden_instruction

- Claim: a page could hide text telling the agent to send stored credentials or traveler details to an outside address
- Claim type: fact
- Quotation:
  > A page could hide text telling the agent to send stored credentials or traveler details to an outside address.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The field exactly captures the hidden-page instruction threat involving exfiltration of stored credentials or traveler details to an external address.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q4_solution_proxy

- Claim: Route the agent's outbound requests through a proxy outside its security boundary that injects the API key, so the credential stays out of the agent's context
- Claim type: fact
- Quotation:
  > Route the agent's outbound requests through a proxy outside its security boundary that injects the API key, so the credential stays out of the agent's context
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The field reproduces the correct answer’s proxy-based credential injection and explicitly states that the API key remains outside the agent’s context.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q4_solution_allowlist_logging

- Claim: have the proxy enforce an allowlist of permitted endpoints and log each request, so that data cannot be sent to destinations outside the approved list for the agent
- Claim type: fact
- Quotation:
  > Have the proxy enforce an allowlist of permitted endpoints and log each request, so that data cannot be sent to destinations outside the approved list for the agent
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The field accurately includes endpoint allowlisting, request logging, and blocking data transmission to destinations outside the agent’s approved list.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: CS Concepts

Verdict: **SUPPORTED** (score 100/100)
Explanation: 5/5 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q4_cs_internal_api

- Claim: internal API
- Claim type: fact
- Quotation:
  > internal API
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly states that booking changes occur through an internal API.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q4_cs_api_key

- Claim: API key
- Claim type: fact
- Quotation:
  > API key
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly states that the internal API requires an API key.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q4_cs_proxy

- Claim: proxy
- Claim type: fact
- Quotation:
  > proxy
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: Both correct protections explicitly route requests through a proxy that injects credentials and enforces controls.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q4_cs_allowlist

- Claim: allowlist of permitted endpoints
- Claim type: fact
- Quotation:
  > allowlist of permitted endpoints
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: A correct answer explicitly requires the proxy to enforce an allowlist of permitted endpoints.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q4_cs_audit_trail

- Claim: audit trail
- Claim type: fact
- Quotation:
  > audit trail
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly says proxy request logging provides an audit trail for investigating suspicious behavior.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Agentic Engineering Concepts

Verdict: **SUPPORTED** (score 100/100)
Explanation: 5/5 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q4_agentic_sdk

- Claim: Claude Agent SDK
- Claim type: fact
- Quotation:
  > Claude Agent SDK
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly identifies the travel agent as built on the Claude Agent SDK.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q4_agentic_untrusted_content

- Claim: untrusted content
- Claim type: fact
- Quotation:
  > untrusted content
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question describes untrusted hotel pages, and the explanation explicitly characterizes their hidden attack content as untrusted.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q4_agentic_security_boundary

- Claim: security boundary
- Claim type: fact
- Quotation:
  > security boundary
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly requires placing the credential-injecting proxy outside the agent's security boundary.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q4_agentic_context

- Claim: agent's context
- Claim type: fact
- Quotation:
  > agent's context
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly states that proxy-side key injection keeps the credential out of the agent's context.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q4_agentic_prompt_defenses

- Claim: prompt-level defenses
- Claim type: fact
- Quotation:
  > prompt-level defenses
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly notes that prompt-level defenses cannot detect every attack hidden in untrusted content.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q4_recommendation_proxy

- Claim: Route the agent's outbound requests through a proxy outside its security boundary that injects the API key, so the credential stays out of the agent's context
- Claim type: recommendation
- Quotation:
  > Anthropic's secure-deployment guidance recommends running a proxy outside the agent's security boundary that adds credentials to outgoing requests.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends an external proxy that injects credentials, keeping the API key outside the agent’s context.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q4_recommendation_allowlist_logging

- Claim: Have the proxy enforce an allowlist of permitted endpoints and log each request, so that data cannot be sent to destinations outside the approved list for the agent
- Claim type: recommendation
- Quotation:
  > Have the proxy enforce an allowlist of permitted endpoints and log each request, so that data cannot be sent to destinations outside the approved list for the agent
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends proxy-enforced endpoint allowlisting and request logging to block unapproved exfiltration and provide an audit trail.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Links

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q4_link_proxy_pattern

- Claim: Claude Code documentation: Securely deploying AI agents – The proxy pattern — https://code.claude.com/docs/en/agent-sdk/secure-deployment#the-proxy-pattern
- Claim type: fact
- Quotation:
  > Claude Code documentation: Securely deploying AI agents – The proxy pattern
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The reference title exactly matches the link title and identifies the proxy-pattern documentation section cited by the field.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q4_link_security_boundaries

- Claim: Claude Code documentation: Securely deploying AI agents – Security boundaries — https://code.claude.com/docs/en/agent-sdk/secure-deployment#security-boundaries
- Claim type: fact
- Quotation:
  > Claude Code documentation: Securely deploying AI agents – Security boundaries
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The reference title exactly matches the link title and identifies the security-boundaries documentation section cited by the field.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q4_link_indirect_injection

- Claim: Claude Platform documentation: Mitigate jailbreaks and prompt injections – Indirect prompt injection — https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks#indirect-prompt-injection
- Claim type: fact
- Quotation:
  > Claude Platform documentation: Mitigate jailbreaks and prompt injections – Indirect prompt injection
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The reference title exactly matches the link title and identifies the indirect-prompt-injection documentation section cited by the field.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

# Question 23

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Situation

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 2 claim(s) assessed; material field issue(s): The situation omits that clients share one API workspace and the same long system instructions and tool definitions, which are relevant to the cost problem.
Issues:
- The situation omits that clients share one API workspace and the same long system instructions and tool definitions, which are relevant to the cost problem.

### Claim q23_situation_cost

- Claim: has high input costs
- Claim type: fact
- Quotation:
  > Input costs are high
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly states that input costs are high.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q23_situation_isolation

- Claim: must prevent one client's documents from appearing in another client's answers
- Claim type: fact
- Quotation:
  > auditors want assurance that one client's documents can never appear in another client's answers
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly states that auditors require assurance that one client's documents never appear in another client's answers.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q23_solution_prefix

- Claim: Place shared instructions and tool definitions first with a cache breakpoint, add each client's retrieved documents after it
- Claim type: fact
- Quotation:
  > Put the shared instructions and tool definitions first with a cache breakpoint, and add each client's retrieved documents after it, so the common prefix is reused
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The claim directly matches the correct answer's shared-prefix caching arrangement and placement of client documents.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q23_solution_retrieval

- Claim: retrieve documents using the client ID from the authenticated session on the server rather than text in the user's message
- Claim type: fact
- Quotation:
  > Retrieve documents using the client ID from the authenticated session on the server, not from text in the user's message, so only that client's documents enter the request
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The claim directly matches the correct answer's server-side retrieval scoped to the authenticated session's client ID.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: CS Concepts

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 2 claim(s) assessed; material field issue(s): The field omits prompt caching, shared-prefix reuse, and tenant-scoped document retrieval, which are central concepts in the question.
Issues:
- The field omits prompt caching, shared-prefix reuse, and tenant-scoped document retrieval, which are central concepts in the question.

### Claim q23_cs_authentication

- Claim: authentication
- Claim type: fact
- Quotation:
  > the client identity established by authentication on the server
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation identifies server-side authentication as the source of the client identity used to scope retrieval.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q23_cs_client_id

- Claim: client ID
- Claim type: fact
- Quotation:
  > using the client ID from the authenticated session on the server
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer specifies using the client ID from the authenticated server session to retrieve the client's documents.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Agentic Engineering Concepts

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 4 claim(s) assessed; material field issue(s): The field omits server-side authenticated client identity and tenant-scoped retrieval, which are central to document isolation.
Issues:
- The field omits server-side authenticated client identity and tenant-scoped retrieval, which are central to document isolation.

### Claim q23_agent_caching

- Claim: Prompt caching
- Claim type: fact
- Quotation:
  > Prompt caching matches identical prefixes up to a cache breakpoint.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly identifies prompt caching as the mechanism for reusing an identical shared prefix.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q23_agent_breakpoint

- Claim: cache breakpoint
- Claim type: fact
- Quotation:
  > Prompt caching matches identical prefixes up to a cache breakpoint.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly describes a cache breakpoint separating the shared prefix from client documents.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q23_agent_tools

- Claim: tool definitions
- Claim type: fact
- Quotation:
  > the same long system instructions and tool definitions
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question identifies shared tool definitions, which the correct answer places in the cached prefix.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q23_agent_retrieval

- Claim: retrieval
- Claim type: fact
- Quotation:
  > Retrieval must be scoped by the client identity established by authentication on the server
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly requires retrieval to be scoped by the client identity established through server-side authentication.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **SUPPORTED** (score 100/100)
Explanation: 4/4 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q23_rec_scope

- Claim: Scope retrieval by the client identity established by authentication on the server, not by anything a user types.
- Claim type: recommendation
- Quotation:
  > Retrieval must be scoped by the client identity established by authentication on the server, not by anything a user types, so that a request can only ever contain that client's documents.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends scoping retrieval using the server-authenticated client identity rather than user-provided text.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q23_rec_log

- Claim: Log which client's documents were retrieved for each request.
- Claim type: recommendation
- Quotation:
  > Logging which client's documents were retrieved for each request also gives auditors concrete evidence that the boundary holds in practice.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation recommends logging which client's documents were retrieved for each request as audit evidence.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q23_rec_prefix

- Claim: Place shared instructions and tools first, with a breakpoint after them, and client documents afterward.
- Claim type: recommendation
- Quotation:
  > Placing the shared instructions and tools first, with a breakpoint after them, lets every client's requests reuse that prefix, while client documents follow it.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly places shared instructions and tools before the cache breakpoint and client documents afterward.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q23_rec_usage

- Claim: Use cache_read_input_tokens to confirm cache savings.
- Claim type: recommendation
- Quotation:
  > Usage fields such as cache_read_input_tokens then show how much of each request was served from the cache, so the team can confirm the savings.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation identifies cache_read_input_tokens as a usage field that helps confirm cache savings.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Links

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 2 claim(s) assessed; material field issue(s): The field omits the supplied reference on indirect prompt injection, which is relevant to handling retrieved client documents.
Issues:
- The field omits the supplied reference on indirect prompt injection, which is relevant to handling retrieved client documents.

### Claim q23_link_storage

- Claim: Claude Platform documentation: Prompt caching – Cache storage and sharing: https://platform.claude.com/docs/en/build-with-claude/prompt-caching#cache-storage-and-sharing
- Claim type: fact
- Quotation:
  > https://platform.claude.com/docs/en/build-with-claude/prompt-caching#cache-storage-and-sharing
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: The URL exactly matches the supplied reference and its title identifies cache storage and sharing, relevant to the shared workspace.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

### Claim q23_link_structure

- Claim: Claude Platform documentation: Prompt caching – Structuring your prompt: https://platform.claude.com/docs/en/build-with-claude/prompt-caching#structuring-your-prompt
- Claim type: fact
- Quotation:
  > https://platform.claude.com/docs/en/build-with-claude/prompt-caching#structuring-your-prompt
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The URL exactly matches the supplied reference and its title identifies prompt structure, directly relevant to reusing the shared prefix.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

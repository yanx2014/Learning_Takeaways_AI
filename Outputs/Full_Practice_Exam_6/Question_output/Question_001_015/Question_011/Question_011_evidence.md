# Question 11

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Agentic Engineering Concepts

Verdict: **SUPPORTED** (score 90/100)
Explanation: 7/7 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q11_agentic_engineering_concepts_1

- Claim: context window
- Claim type: fact
- Quotation:
  > sessions begin with much of the context window already used by tool definitions
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The context window is the limited agent context consumed by upfront tool definitions.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q11_agentic_engineering_concepts_2

- Claim: tool definitions
- Claim type: fact
- Quotation:
  > Tool search keeps MCP context usage low by deferring tool definitions until Claude needs them.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: Tool definitions describe agent tools and are deferred to reduce context usage.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q11_agentic_engineering_concepts_3

- Claim: MCP servers
- Claim type: fact
- Quotation:
  > After developers connected nine MCP servers
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: MCP servers provide the connected tools whose definitions consume the agent's context.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q11_agentic_engineering_concepts_4

- Claim: tool search
- Claim type: fact
- Quotation:
  > Tool search keeps MCP context usage low by deferring tool definitions until Claude needs them.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: Tool search controls discovery and deferred loading of tools for Claude.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q11_agentic_engineering_concepts_5

- Claim: tool_reference blocks
- Claim type: fact
- Quotation:
  > most proxies do not forward tool_reference blocks
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: Tool_reference blocks carry tool-related information through the gateway and enable the described tool search behavior.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

### Claim q11_agentic_engineering_concepts_6

- Claim: server instructions
- Claim type: fact
- Quotation:
  > Only tool names and server instructions load at session start.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **90/100**
- Relevance explanation: Server instructions are agent-facing context loaded at session start alongside tool names.
- Composite score: **90**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 90/100 meets the support threshold.

### Claim q11_agentic_engineering_concepts_7

- Claim: on-demand loading
- Claim type: fact
- Quotation:
  > setting ENABLE_TOOL_SEARCH explicitly overrides the fallback and restores on-demand loading.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: On-demand loading defers MCP tool availability in context until Claude needs the tools.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: CS Concepts

Verdict: **SUPPORTED** (score 90/100)
Explanation: 1/1 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q11_cs_concepts_1

- Claim: proxies
- Claim type: fact
- Quotation:
  > most proxies do not forward tool_reference blocks
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **90/100**
- Relevance explanation: The explanation identifies proxies as intermediaries whose forwarding behavior determines whether the tool-search fallback applies.
- Composite score: **90**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 90/100 meets the support threshold.

## Field: Situation

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 2 claim(s) assessed; material field issue(s): The situation omits that nine MCP servers were connected and that the gateway forwards tool_reference blocks unchanged, a condition relevant to the fix.
Issues:
- The situation omits that nine MCP servers were connected and that the gateway forwards tool_reference blocks unchanged, a condition relevant to the fix.

### Claim q11_situation_1

- Claim: Claude Code sessions routed through an internal gateway
- Claim type: fact
- Quotation:
  > A company routes Claude Code through an internal gateway set in ANTHROPIC_BASE_URL.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly states that the company routes Claude Code through an internal gateway.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q11_situation_2

- Claim: start with much of the context window consumed by MCP tool definitions
- Claim type: fact
- Quotation:
  > After developers connected nine MCP servers, sessions begin with much of the context window already used by tool definitions.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question states that sessions begin with much of the context window used by tool definitions after nine MCP servers are connected.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 4/4 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q11_solution_1

- Claim: Set ENABLE_TOOL_SEARCH to true
- Claim type: fact
- Quotation:
  > Set ENABLE_TOOL_SEARCH to true, as Claude Code turns tool search off for non-first-party base URLs, so that MCP tools load on demand again
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly recommends setting ENABLE_TOOL_SEARCH to true.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q11_solution_2

- Claim: to restore on-demand loading of MCP tools through the gateway
- Claim type: fact
- Quotation:
  > Because this gateway does forward those blocks, setting ENABLE_TOOL_SEARCH explicitly overrides the fallback and restores on-demand loading.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation states that explicitly enabling tool search restores on-demand loading through this gateway.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q11_solution_3

- Claim: which forwards tool_reference blocks unchanged
- Claim type: fact
- Quotation:
  > The gateway team confirms it forwards tool_reference blocks unchanged to the Anthropic API.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question states that the gateway forwards tool_reference blocks unchanged to the Anthropic API.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q11_solution_4

- Claim: without changing the servers
- Claim type: fact
- Quotation:
  > The fix needs no change to the servers themselves, and developers keep every connected tool available on demand.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly says the fix requires no changes to the servers.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **SUPPORTED** (score 100/100)
Explanation: 1/1 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q11_recommendations_1

- Claim: Set ENABLE_TOOL_SEARCH to true to restore on-demand loading of MCP tools through the gateway.
- Claim type: recommendation
- Quotation:
  > Set ENABLE_TOOL_SEARCH to true, as Claude Code turns tool search off for non-first-party base URLs, so that MCP tools load on demand again
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends enabling tool search to restore on-demand MCP tool loading when the gateway forwards tool_reference blocks.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Source Links

Deterministic extraction; no semantic score.
Question character range: [21133, 22954)

- [Claude Code documentation: Connect Claude Code to tools via MCP – Configure tool search](https://code.claude.com/docs/en/mcp#configure-tool-search)
- [Claude Code documentation: Connect Claude Code to tools via MCP – Scale with MCP tool search](https://code.claude.com/docs/en/mcp#scale-with-mcp-tool-search)
- [Claude Code documentation: How the agent loop works – Keep context efficient](https://code.claude.com/docs/en/agent-sdk/agent-loop#keep-context-efficient)

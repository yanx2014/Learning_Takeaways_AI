# Question 44

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 100/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Situation

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q44_situation_1

- Claim: A team needs a long-running research agent whose users can disconnect and return later
- Claim type: fact
- Quotation:
  > A team builds a long-running research agent on Claude Managed Agents. Users start a session, close the browser, and return hours later to read results
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The quotation directly states that users can close the browser and return hours later to read the long-running agent’s results.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q44_situation_2

- Claim: with reviewer preferences carrying over between sessions
- Claim type: fact
- Quotation:
  > a memory store attached to each session keeps reviewer preferences between sessions
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The quotation directly states that the session-attached memory store retains reviewer preferences between sessions.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q44_solution_1

- Claim: Anthropic runs the agent loop
- Claim type: fact
- Quotation:
  > Anthropic runs the agent loop
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer and explanation explicitly state that Anthropic runs the agent loop.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q44_solution_2

- Claim: keeps each session's event history server-side
- Claim type: fact
- Quotation:
  > keeps each session's event history server-side
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly states that Anthropic keeps each session's event history server-side.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q44_solution_3

- Claim: the team chooses a cloud or self-hosted sandbox and attaches the memory store
- Claim type: fact
- Quotation:
  > the team chooses a cloud or self-hosted sandbox and attaches the memory store
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer directly states that the team chooses a cloud or self-hosted sandbox and attaches the memory store.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: CS Concepts

Verdict: **SUPPORTED** (score 100/100)
Explanation: 5/5 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q44_cs_concept_1

- Claim: event history
- Claim type: fact
- Quotation:
  > persists each session's event history server-side
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly states that each session's event history is persisted server-side.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q44_cs_concept_2

- Claim: cloud sandbox
- Claim type: fact
- Quotation:
  > An environment can be a cloud sandbox or a self-hosted sandbox on infrastructure the team controls.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly identifies a cloud sandbox as one environment option.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q44_cs_concept_3

- Claim: self-hosted sandbox
- Claim type: fact
- Quotation:
  > An environment can be a cloud sandbox or a self-hosted sandbox on infrastructure the team controls.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly identifies a self-hosted sandbox as the alternative environment option.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q44_cs_concept_4

- Claim: memory store
- Claim type: fact
- Quotation:
  > A memory store is a workspace-scoped collection of documents that the team attaches to a session
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly defines a memory store and describes its attachment to a session.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q44_cs_concept_5

- Claim: storage layer
- Claim type: fact
- Quotation:
  > without the team building its own storage layer
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly says this avoids the team building its own storage layer.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Agentic Engineering Concepts

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q44_agentic_concept_1

- Claim: agent loop
- Claim type: fact
- Quotation:
  > Anthropic runs the agent loop
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly states that Anthropic runs the agent loop.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q44_agentic_concept_2

- Claim: agent harness
- Claim type: fact
- Quotation:
  > Claude Managed Agents provides the agent harness and infrastructure
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly describes Claude Managed Agents as providing the agent harness and infrastructure.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q44_agentic_concept_3

- Claim: file tools
- Claim type: fact
- Quotation:
  > the agent reads and writes with its file tools
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly states that the agent reads and writes memory documents using file tools.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **SUPPORTED** (score 100/100)
Explanation: The verifier found no relevant entries or material omissions in this empty field.

No claim-level evidence records.


## Field: Links

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q44_link_1

- Claim: Claude Platform documentation: Claude Managed Agents overview – How it works — https://platform.claude.com/docs/en/managed-agents/overview#how-it-works
- Claim type: fact
- Quotation:
  > https://platform.claude.com/docs/en/managed-agents/overview#how-it-works
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The quoted URL exactly matches the first link and its How it works section attribution.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q44_link_2

- Claim: Claude Platform documentation: Claude Managed Agents overview – When to use Claude Managed Agents — https://platform.claude.com/docs/en/managed-agents/overview#when-to-use-claude-managed-agents
- Claim type: fact
- Quotation:
  > https://platform.claude.com/docs/en/managed-agents/overview#when-to-use-claude-managed-agents
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The quoted URL exactly matches the second link and its When to use Claude Managed Agents section attribution.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q44_link_3

- Claim: Claude Platform documentation: Using agent memory – Overview — https://platform.claude.com/docs/en/managed-agents/memory#overview
- Claim type: fact
- Quotation:
  > https://platform.claude.com/docs/en/managed-agents/memory#overview
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The quoted URL exactly matches the third link and its agent memory Overview section attribution.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

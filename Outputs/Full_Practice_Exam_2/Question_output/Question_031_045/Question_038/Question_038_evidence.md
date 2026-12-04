# Question 38

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 90/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Agentic Engineering Concepts

Verdict: **SUPPORTED** (score 95/100)
Explanation: 8/8 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q38_agentic_engineering_concepts_1

- Claim: Claude Managed Agents
- Claim type: fact
- Quotation:
  > Claude Managed Agents provides a pre-built agent harness and the infrastructure to run it
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: Claude Managed Agents is the recommended managed service for the team's agents.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q38_agentic_engineering_concepts_2

- Claim: agent harness
- Claim type: fact
- Quotation:
  > Claude Managed Agents provides a pre-built agent harness and the infrastructure to run it
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The service provides a pre-built agent harness, central to the proposed construction approach.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q38_agentic_engineering_concepts_3

- Claim: agent loop
- Claim type: fact
- Quotation:
  > The team has no platform engineers and does not want to run container scheduling, session storage, or an agent loop.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The team wants to avoid running an agent loop, which the managed service handles.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q38_agentic_engineering_concepts_4

- Claim: tool execution
- Claim type: fact
- Quotation:
  > so the team does not build its own loop, tool execution, or runtime.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: The managed service handles tool execution so the team need not build it.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

### Claim q38_agentic_engineering_concepts_5

- Claim: isolated sandboxes
- Claim type: fact
- Quotation:
  > A product team needs long-running agents that work for up to an hour per task in isolated sandboxes
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: Isolated sandboxes are an explicit requirement for running the agents.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

### Claim q38_agentic_engineering_concepts_6

- Claim: session per task
- Claim type: fact
- Quotation:
  > The team defines an agent and an environment once, then starts a session per task.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: Starting a session per task is part of the recommended agent workflow.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q38_agentic_engineering_concepts_7

- Claim: persisted event history
- Claim type: fact
- Quotation:
  > then fetch results from the persisted event history later
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: Persisted event history lets users retrieve agent results after returning later.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q38_agentic_engineering_concepts_8

- Claim: asynchronous work
- Claim type: fact
- Quotation:
  > Long-running and asynchronous work is what the service is designed for
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: Asynchronous work describes the agent workflow in which users check back later for results.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

## Field: CS Concepts

Verdict: **SUPPORTED** (score 90/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q38_cs_concepts_1

- Claim: container scheduling
- Claim type: fact
- Quotation:
  > The team has no platform engineers and does not want to run container scheduling, session storage, or an agent loop.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: The question explicitly identifies container scheduling as infrastructure the team does not want to manage.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

### Claim q38_cs_concepts_2

- Claim: session storage
- Claim type: fact
- Quotation:
  > The team has no platform engineers and does not want to run container scheduling, session storage, or an agent loop.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: The question explicitly identifies session storage as infrastructure the team does not want to manage.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

### Claim q38_cs_concepts_3

- Claim: API
- Claim type: fact
- Quotation:
  > The application only drives sessions through the API, which matches a team without platform engineers.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **90/100**
- Relevance explanation: The explanation identifies the API as the application's interface for driving sessions.
- Composite score: **90**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 90/100 meets the support threshold.

## Field: Situation

Verdict: **SUPPORTED** (score 100/100)
Explanation: 4/4 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q38_situation_1

- Claim: A product team without platform engineers
- Claim type: fact
- Quotation:
  > The team has no platform engineers
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly states that the product team has no platform engineers.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q38_situation_2

- Claim: needs agents that run for up to an hour per task in isolated sandboxes
- Claim type: fact
- Quotation:
  > A product team needs long-running agents that work for up to an hour per task in isolated sandboxes
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question specifies agents running for up to an hour per task in isolated sandboxes.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q38_situation_3

- Claim: and let users check back later
- Claim type: fact
- Quotation:
  > with users checking back later for results
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly says users will check back later for results.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q38_situation_4

- Claim: without the team running container scheduling, session storage, or an agent loop
- Claim type: fact
- Quotation:
  > does not want to run container scheduling, session storage, or an agent loop
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question states that the team does not want to run container scheduling, session storage, or an agent loop.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 4/4 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q38_solution_1

- Claim: Use Claude Managed Agents
- Claim type: fact
- Quotation:
  > Use Claude Managed Agents, defining the agent and its environment once and starting a session per task, then fetch results from the persisted event history later
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly recommends Claude Managed Agents.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q38_solution_2

- Claim: defining the agent and its environment once
- Claim type: fact
- Quotation:
  > The team defines an agent and an environment once, then starts a session per task.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation states that the team defines an agent and environment once.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q38_solution_3

- Claim: starting a session per task
- Claim type: fact
- Quotation:
  > The team defines an agent and an environment once, then starts a session per task.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly says to start a session per task.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q38_solution_4

- Claim: fetch results from the persisted event history later
- Claim type: fact
- Quotation:
  > event history is persisted server-side, so users can return later for results.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation states that server-side event history persists so users can return later for results.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **SUPPORTED** (score 100/100)
Explanation: 1/1 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q38_recommendations_1

- Claim: Use Claude Managed Agents, defining the agent and its environment once and starting a session per task, then fetch results from the persisted event history later
- Claim type: recommendation
- Quotation:
  > Use Claude Managed Agents, defining the agent and its environment once and starting a session per task, then fetch results from the persisted event history later
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends this approach and describes defining the agent and environment once, starting sessions per task, and retrieving persisted results later.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Source Links

Deterministic extraction; no semantic score.
Question character range: [74202, 76076)

- [Claude Platform documentation: Claude Managed Agents overview – When to use Claude Managed Agents](https://platform.claude.com/docs/en/managed-agents/overview#when-to-use-claude-managed-agents)
- [Claude Platform documentation: Claude Managed Agents overview – How it works](https://platform.claude.com/docs/en/managed-agents/overview#how-it-works)
- [Claude Code documentation: Agent SDK overview – Compare the Agent SDK to other Claude tools](https://code.claude.com/docs/en/agent-sdk/overview#compare-the-agent-sdk-to-other-claude-tools)

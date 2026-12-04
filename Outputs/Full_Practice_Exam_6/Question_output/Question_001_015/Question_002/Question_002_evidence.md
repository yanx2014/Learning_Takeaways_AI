# Question 2

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 80/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Agentic Engineering Concepts

Verdict: **SUPPORTED** (score 90/100)
Explanation: 5/5 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q2_agentic_engineering_concepts_1

- Claim: context engineering
- Claim type: fact
- Quotation:
  > Anthropic's context engineering guidance describes a shift from preloading everything to "just in time" context strategies.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly identifies context engineering as the guidance underlying the agent's context strategy.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q2_agentic_engineering_concepts_2

- Claim: "just in time" context strategies
- Claim type: fact
- Quotation:
  > Anthropic's context engineering guidance describes a shift from preloading everything to "just in time" context strategies.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly describes just-in-time context strategies as the shift relevant to this agent.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q2_agentic_engineering_concepts_3

- Claim: lightweight identifiers
- Claim type: fact
- Quotation:
  > Agents keep lightweight identifiers, such as file paths, stored queries, and web links, and use tools to load data into context at runtime.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: The explanation says agents retain lightweight identifiers to access information as needed.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

### Claim q2_agentic_engineering_concepts_4

- Claim: use tools to load data into context at runtime
- Claim type: fact
- Quotation:
  > Agents keep lightweight identifiers, such as file paths, stored queries, and web links, and use tools to load data into context at runtime.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly describes agents using tools to load data into context at runtime.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q2_agentic_engineering_concepts_5

- Claim: hybrid designs
- Claim type: fact
- Quotation:
  > The guidance also notes that hybrid designs can preload a small amount of high-value context and explore the rest on demand.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **90/100**
- Relevance explanation: The explanation identifies hybrid designs as combining preloaded context with exploration on demand.
- Composite score: **90**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 90/100 meets the support threshold.

## Field: CS Concepts

Verdict: **NEEDS_HUMAN_REVIEW** (score 85/100)
Explanation: 0/1 claims supported; 1 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q2_cs_concepts_1

- Claim: embedding search
- Claim type: fact
- Quotation:
  > an embedding search returns for a question
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **85/100**
- Relevance explanation: The question explicitly identifies embedding search as the retrieval technique that returns documents, a general computing concept independent of agents.
- Composite score: **85**/100
- Final verdict: **NEEDS_HUMAN_REVIEW**
- Final explanation: Exact quotation match; semantic relevance 85/100 requires human review.

## Field: Situation

Verdict: **NEEDS_HUMAN_REVIEW** (score 80/100)
Explanation: 2 claim(s) assessed; material field issue(s): “Up to 150,000 tokens” incorrectly presents a frequently observed amount as an upper limit; the source says “often 150,000 tokens.”
Issues:
- “Up to 150,000 tokens” incorrectly presents a frequently observed amount as an upper limit; the source says “often 150,000 tokens.”

### Claim q2_situation_1

- Claim: A research agent preloads up to 150,000 tokens of search results
- Claim type: fact
- Quotation:
  > A research agent preloads every document that an embedding search returns for a question into its first request, often 150,000 tokens.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **80/100**
- Relevance explanation: The source describes preloading all embedding-search documents, often totaling 150,000 tokens, but does not establish that figure as a maximum.
- Composite score: **80**/100
- Final verdict: **NEEDS_HUMAN_REVIEW**
- Final explanation: Exact quotation match; semantic relevance 80/100 requires human review.

### Claim q2_situation_2

- Claim: causing wasted context, high latency, and missed files added during the task
- Claim type: fact
- Quotation:
  > Many documents go unused, latency is high, and relevant files added during the task are missed.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question states that many documents go unused, latency is high, and relevant files added during the task are missed.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q2_solution_1

- Claim: Give the agent lightweight references such as file paths and stored queries
- Claim type: fact
- Quotation:
  > Give the agent lightweight references such as file paths and stored queries, and let it load the content it needs through tools as the task progresses
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly recommends giving the agent lightweight references, including file paths and stored queries.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q2_solution_2

- Claim: let it load the content it needs through tools as the task progresses
- Claim type: fact
- Quotation:
  > Give the agent lightweight references such as file paths and stored queries, and let it load the content it needs through tools as the task progresses
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly recommends loading needed content through tools as the task progresses.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 1 claim(s) assessed; material field issue(s): The explanation also recommends hybrid designs that preload a small amount of high-value context and explore the rest on demand; this alternative is omitted.
Issues:
- The explanation also recommends hybrid designs that preload a small amount of high-value context and explore the rest on demand; this alternative is omitted.

### Claim q2_recommendations_1

- Claim: Give the agent lightweight references such as file paths and stored queries, and let it load the content it needs through tools as the task progresses
- Claim type: recommendation
- Quotation:
  > Give the agent lightweight references such as file paths and stored queries, and let it load the content it needs through tools as the task progresses
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The recommendation exactly matches the explanation and directly addresses loading relevant context as the agent works.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Source Links

Deterministic extraction; no semantic score.
Question character range: [1853, 3991)

- [Anthropic Engineering: Effective context engineering for AI agents – Context retrieval and agentic search](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents#context-retrieval-and-agentic-search)
- [Anthropic Engineering: Effective context engineering for AI agents – Why context engineering is important to building capable agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents#why-context-engineering-is-important-to-building-capable-agents)
- [Anthropic Engineering: Effective context engineering for AI agents – Context engineering for long-horizon tasks](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents#context-engineering-for-long-horizon-tasks)

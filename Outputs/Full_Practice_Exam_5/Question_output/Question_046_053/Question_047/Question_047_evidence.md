# Question 47

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 85/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Agentic Engineering Concepts

Verdict: **NEEDS_HUMAN_REVIEW** (score 85/100)
Explanation: 4/5 claims supported; 1 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q47_agentic_engineering_concepts_1

- Claim: Skills
- Claim type: fact
- Quotation:
  > Skills package instructions and reference material that Claude loads when a task calls for them
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: Skills package task-specific instructions and reference material for Claude to load when needed.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q47_agentic_engineering_concepts_2

- Claim: custom Skills
- Claim type: fact
- Quotation:
  > custom Skills do not sync between Claude Code and the API on their own
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: Custom Skills require separate installation across Claude Code and API surfaces.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q47_agentic_engineering_concepts_3

- Claim: MCP server
- Claim type: fact
- Quotation:
  > An MCP server exposes tools that many Claude applications can share
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: An MCP server provides shared live issue-tracker access to multiple Claude applications.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q47_agentic_engineering_concepts_4

- Claim: tools
- Claim type: fact
- Quotation:
  > Read and update operations become tools with defined inputs
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The issue tracker's operations become tools available to Claude applications through the server.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q47_agentic_engineering_concepts_5

- Claim: Access control
- Claim type: fact
- Quotation:
  > Access control for the tracker can also be enforced once, inside the server.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **85/100**
- Relevance explanation: Access control governs the permissions available through the shared tracker integration.
- Composite score: **85**/100
- Final verdict: **NEEDS_HUMAN_REVIEW**
- Final explanation: Exact quotation match; semantic relevance 85/100 requires human review.

## Field: CS Concepts

Verdict: **SUPPORTED** (score 90/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q47_cs_concepts_1

- Claim: read and update operations
- Claim type: fact
- Quotation:
  > Expose the issue tracker's read and update operations through one MCP server that each Claude application connects to for live data
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: The source explicitly identifies read and update operations as the issue tracker capabilities exposed through the server.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

### Claim q47_cs_concepts_2

- Claim: defined inputs
- Claim type: fact
- Quotation:
  > Read and update operations become tools with defined inputs, so each application gets the same contract without duplicating integration code.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **90/100**
- Relevance explanation: Defined inputs describe a general interface specification, even though the inputs belong to agent-accessible tools here.
- Composite score: **90**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 90/100 meets the support threshold.

### Claim q47_cs_concepts_3

- Claim: contract
- Claim type: fact
- Quotation:
  > Read and update operations become tools with defined inputs, so each application gets the same contract without duplicating integration code.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **90/100**
- Relevance explanation: The shared contract describes a general software interface agreement across applications.
- Composite score: **90**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 90/100 meets the support threshold.

## Field: Situation

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 2 claim(s) assessed; material field issue(s): The situation omits that the internal issue tracker must support both queries and updates.
Issues:
- The situation omits that the internal issue tracker must support both queries and updates.

### Claim q47_situation_1

- Claim: A development organization needs consistent code-review guidance across Claude Code and an API-based review bot
- Claim type: fact
- Quotation:
  > One is a documented code-review procedure that should guide Claude the same way in Claude Code and in an API-based review bot.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly calls for the same documented code-review guidance in Claude Code and an API-based review bot.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q47_situation_2

- Claim: plus live issue-tracker access for multiple Claude applications
- Claim type: fact
- Quotation:
  > The other is live access to an internal issue tracker that several Claude applications need to query and update.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: The question specifies live access to an internal issue tracker for several Claude applications, including querying and updating.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q47_solution_1

- Claim: Package the review procedure as a Skill and install it on each surface because custom Skills do not sync between Claude Code and the API on their own
- Claim type: fact
- Quotation:
  > Package the review procedure as a Skill and install it on each surface that needs it, as custom Skills do not sync between Claude Code and the API on their own
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The source directly recommends installing the review Skill on each surface because custom Skills do not sync automatically.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q47_solution_2

- Claim: expose the issue tracker's read and update operations through one MCP server that each Claude application connects to for live data
- Claim type: fact
- Quotation:
  > Expose the issue tracker's read and update operations through one MCP server that each Claude application connects to for live data
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The source directly recommends a shared MCP server exposing issue-tracker read and update operations for live access.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q47_recommendations_1

- Claim: Package the review procedure as a Skill and install it on each surface that needs it, as custom Skills do not sync between Claude Code and the API on their own
- Claim type: recommendation
- Quotation:
  > Package the review procedure as a Skill and install it on each surface that needs it, as custom Skills do not sync between Claude Code and the API on their own
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends installing the review Skill on each surface because custom Skills do not sync across surfaces.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q47_recommendations_2

- Claim: Expose the issue tracker's read and update operations through one MCP server that each Claude application connects to for live data
- Claim type: recommendation
- Quotation:
  > Expose the issue tracker's read and update operations through one MCP server that each Claude application connects to for live data
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends a shared MCP server exposing issue-tracker read and update operations for live access.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Source Links

Deterministic extraction; no semantic score.
Question character range: [93818, 96212)

- [Claude Platform documentation: Agent Skills – Cross-surface availability](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview#cross-surface-availability)
- [Claude Platform documentation: Agent Skills – How Skills work](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview#how-skills-work)
- [Model Context Protocol: Understanding MCP servers – Core server features](https://modelcontextprotocol.io/docs/learn/server-concepts#core-server-features)

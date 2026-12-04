# Question 15

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Agentic Engineering Concepts

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 6 claim(s) assessed; material field issue(s): The source also identifies hooks as an agentic SDK capability, but the field omits them.
Issues:
- The source also identifies hooks as an agentic SDK capability, but the field omits them.

### Claim q15_agentic_engineering_concepts_1

- Claim: agent loop
- Claim type: fact
- Quotation:
  > The Claude Agent SDK embeds Claude Code's agent loop in a Python or TypeScript application.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The source explicitly identifies the agent loop as a core SDK capability.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q15_agentic_engineering_concepts_2

- Claim: built-in tools
- Claim type: fact
- Quotation:
  > It provides built-in tools for reading and editing files and running commands, along with permissions, hooks, and sessions.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The source identifies built-in tools for the agent to read and edit files and run commands.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q15_agentic_engineering_concepts_3

- Claim: allowed-tools list
- Claim type: fact
- Quotation:
  > An explicit allowed-tools list and a permission mode control which tools run without approval, which matters for an unattended scheduled job.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The allowed-tools list controls which agent tools can run without approval.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q15_agentic_engineering_concepts_4

- Claim: permission mode
- Claim type: fact
- Quotation:
  > An explicit allowed-tools list and a permission mode control which tools run without approval, which matters for an unattended scheduled job.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The permission mode controls approval requirements for tool use.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q15_agentic_engineering_concepts_5

- Claim: tool execution
- Claim type: fact
- Quotation:
  > The team writes the scheduling and prompt logic, while the SDK handles the loop and tool execution.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The SDK handles tool execution as part of the agent's work.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q15_agentic_engineering_concepts_6

- Claim: sessions
- Claim type: fact
- Quotation:
  > It provides built-in tools for reading and editing files and running commands, along with permissions, hooks, and sessions.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: Sessions retain context and can be resumed by ID on the next run.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: CS Concepts

Verdict: **SUPPORTED** (score 90/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q15_cs_concepts_1

- Claim: scheduling
- Claim type: fact
- Quotation:
  > The team writes the scheduling and prompt logic, while the SDK handles the loop and tool execution.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: The explanation explicitly assigns scheduling to the team, making it a general computing concept relevant to the recurring job.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

### Claim q15_cs_concepts_2

- Claim: tests
- Claim type: fact
- Quotation:
  > it reads files, edits code, runs tests, and keeps a session it can resume the next day.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **90/100**
- Relevance explanation: The question explicitly says the service runs tests, a general software development technique.
- Composite score: **90**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 90/100 meets the support threshold.

## Field: Situation

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q15_situation_1

- Claim: A team is building a scheduled Python repository maintenance service
- Claim type: fact
- Quotation:
  > A team is building a Python service that maintains repositories on a schedule
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly describes a Python service that maintains repositories on a schedule.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q15_situation_2

- Claim: needs file and command tools, permission controls, an existing agent loop
- Claim type: fact
- Quotation:
  > The team wants built-in file and command tools, permission controls, and an existing agent loop rather than building each piece itself.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly states that the team wants built-in file and command tools, permission controls, and an existing agent loop.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q15_situation_3

- Claim: a session that can resume the next day
- Claim type: fact
- Quotation:
  > keeps a session it can resume the next day
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly says the service keeps a session it can resume the next day.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q15_solution_1

- Claim: Use the Claude Agent SDK's query function with an explicit allowed-tools list and a permission mode
- Claim type: fact
- Quotation:
  > Use the Claude Agent SDK's query function with an explicit allowed-tools list and a permission mode
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly recommends the query function, an allowed-tools list, and a permission mode.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q15_solution_2

- Claim: its built-in loop runs the file and command tools
- Claim type: fact
- Quotation:
  > its built-in loop runs the file and command tools
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer states that the SDK’s built-in loop runs the file and command tools.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q15_solution_3

- Claim: resume the stored session ID on the next run
- Claim type: fact
- Quotation:
  > resume the stored session ID on the next run
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly recommends resuming the stored session ID on the next run.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **SUPPORTED** (score 100/100)
Explanation: 1/1 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q15_recommendations_1

- Claim: Use the Claude Agent SDK's query function with an explicit allowed-tools list and a permission mode, so its built-in loop runs the file and command tools, and resume the stored session ID on the next run.
- Claim type: recommendation
- Quotation:
  > Use the Claude Agent SDK's query function with an explicit allowed-tools list and a permission mode, so its built-in loop runs the file and command tools, and resume the stored session ID on the next run
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends the SDK query function, allowed-tools list, permission mode, built-in loop, and resuming the stored session ID.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Source Links

Deterministic extraction; no semantic score.
Question character range: [28889, 31397)

- [Claude Code documentation: How the agent loop works – The loop at a glance](https://code.claude.com/docs/en/agent-sdk/agent-loop#the-loop-at-a-glance)
- [Claude Code documentation: How the agent loop works – Tool execution](https://code.claude.com/docs/en/agent-sdk/agent-loop#tool-execution)
- [Claude Code documentation: Agent SDK overview – Capabilities](https://code.claude.com/docs/en/agent-sdk/overview#capabilities)
- [Claude Code documentation: Agent SDK overview – Compare the Agent SDK to other Claude tools](https://code.claude.com/docs/en/agent-sdk/overview#compare-the-agent-sdk-to-other-claude-tools)
- [Claude Code documentation: How the agent loop works – Sessions and continuity](https://code.claude.com/docs/en/agent-sdk/agent-loop#sessions-and-continuity)

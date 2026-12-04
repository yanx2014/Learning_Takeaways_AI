# Question 46

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 85/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Agentic Engineering Concepts

Verdict: **NEEDS_HUMAN_REVIEW** (score 85/100)
Explanation: 5 claim(s) assessed; material field issue(s): The field omits the agent workflow's durable checkpoints for pausing and resuming runs and the graph's record of branches for operator inspection. The field omits the state graph and explicit transitions used to orchestrate the workflow.
Issues:
- The field omits the agent workflow's durable checkpoints for pausing and resuming runs and the graph's record of branches for operator inspection.
- The field omits the state graph and explicit transitions used to orchestrate the workflow.

### Claim q46_agentic_engineering_concepts_1

- Claim: workflows
- Claim type: fact
- Quotation:
  > Anthropic recommends workflows over autonomous agents
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation identifies workflows as the recommended approach for this fixed process.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q46_agentic_engineering_concepts_2

- Claim: autonomous agents
- Claim type: fact
- Quotation:
  > Anthropic recommends workflows over autonomous agents
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: The explanation contrasts autonomous agents with the recommended workflow approach.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

### Claim q46_agentic_engineering_concepts_3

- Claim: interrupts for underwriter approval
- Claim type: fact
- Quotation:
  > durable checkpoints, interrupts for underwriter approval, and Claude called only within the stages that need it
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer specifies interrupts for required human underwriter approval.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q46_agentic_engineering_concepts_4

- Claim: Claude called only within the stages that need it
- Claim type: fact
- Quotation:
  > Claude called only within the stages that need it
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer limits Claude calls to stages that need them.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q46_agentic_engineering_concepts_5

- Claim: prompts and responses
- Claim type: fact
- Quotation:
  > Anthropic notes that frameworks can obscure prompts and responses.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **85/100**
- Relevance explanation: The explanation discusses visibility of prompts and responses when using frameworks.
- Composite score: **85**/100
- Final verdict: **NEEDS_HUMAN_REVIEW**
- Final explanation: Exact quotation match; semantic relevance 85/100 requires human review.

## Field: CS Concepts

Verdict: **SUPPORTED** (score 100/100)
Explanation: The verifier found no relevant entries or material omissions in this empty field.

No claim-level evidence records.


## Field: Situation

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q46_situation_1

- Claim: An eleven-stage loan-processing workflow has explicit transition rules, two mandatory underwriter approval points, and runs that can pause for days
- Claim type: fact
- Quotation:
  > A loan-processing workflow has eleven stages with explicit transition rules, two points where a human underwriter must approve before work continues, and runs that can pause for days.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly describes eleven stages, transition rules, two mandatory human underwriter approvals, and runs that can pause for days.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q46_situation_2

- Claim: operators need to inspect each case's branches and resume interrupted runs from the last completed step
- Claim type: fact
- Quotation:
  > Operators need to inspect each branch a case took and resume interrupted runs from the last completed step.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly requires operators to inspect each case's branch history and resume interrupted runs from the last completed step.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 5 claim(s) assessed; material field issue(s): The solution omits that the graph records each case's branch history for operator inspection.
Issues:
- The solution omits that the graph records each case's branch history for operator inspection.

### Claim q46_solution_1

- Claim: Model the workflow as a state graph in a framework such as LangGraph
- Claim type: fact
- Quotation:
  > Model the workflow as a state graph in a framework such as LangGraph
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly recommends modeling the workflow as a state graph using a framework such as LangGraph.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q46_solution_2

- Claim: explicit transitions
- Claim type: fact
- Quotation:
  > explicit transitions
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer specifies explicit transitions, matching the workflow's defined transition rules.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q46_solution_3

- Claim: durable checkpoints
- Claim type: fact
- Quotation:
  > durable checkpoints
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer specifies durable checkpoints, which the explanation connects to pausing and resuming runs.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q46_solution_4

- Claim: interrupts for underwriter approval
- Claim type: fact
- Quotation:
  > interrupts for underwriter approval
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer specifies interrupts for underwriter approval at the required human decision points.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q46_solution_5

- Claim: Claude called only within the stages that need it
- Claim type: fact
- Quotation:
  > Claude called only within the stages that need it
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer limits Claude calls to stages that need them, keeping the model's role visible and bounded.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q46_recommendations_1

- Claim: Use workflows over autonomous agents when the process has fixed transitions and approval points.
- Claim type: recommendation
- Quotation:
  > The workflow is defined in advance, with fixed transitions and approval points, which is where Anthropic recommends workflows over autonomous agents.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation attributes this workflow choice to Anthropic for fixed transitions and approval points.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q46_recommendations_2

- Claim: Keep Claude's calls inside a few well-defined nodes to keep the model's role visible and limited.
- Claim type: recommendation
- Quotation:
  > Keeping Claude's calls inside a few well-defined nodes keeps the model's role visible and limited.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation directly recommends well-defined Claude nodes to keep the model's role visible and limited.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Source Links

Deterministic extraction; no semantic score.
Question character range: [90326, 92484)

- [Anthropic Engineering: Building Effective AI Agents – When and how to use frameworks](https://www.anthropic.com/engineering/building-effective-agents#when-and-how-to-use-frameworks)
- [Anthropic Engineering: Building Effective AI Agents – When (and when not) to use agents](https://www.anthropic.com/engineering/building-effective-agents#when-and-when-not-to-use-agents)
- [Anthropic Engineering: Building Effective AI Agents – Combining and customizing these patterns](https://www.anthropic.com/engineering/building-effective-agents#combining-and-customizing-these-patterns)

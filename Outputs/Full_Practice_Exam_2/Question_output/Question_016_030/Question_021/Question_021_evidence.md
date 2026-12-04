# Question 21

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Agentic Engineering Concepts

Verdict: **SUPPORTED** (score 100/100)
Explanation: 6/6 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q21_agentic_engineering_concepts_1

- Claim: deterministic workflow stages
- Claim type: fact
- Quotation:
  > Implement the mandatory checks and the approval step as deterministic workflow stages in code
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The answer places mandatory checks and approval in deterministic workflow stages that govern the agent's investigation.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q21_agentic_engineering_concepts_2

- Claim: bounded agent
- Claim type: fact
- Quotation:
  > Inside the investigation stage, let a bounded agent choose which evidence tools to call for each case
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The answer assigns case-specific investigation choices to a bounded agent.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q21_agentic_engineering_concepts_3

- Claim: evidence tools
- Claim type: fact
- Quotation:
  > let a bounded agent choose which evidence tools to call for each case
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The bounded agent selects evidence tools according to the case and its findings.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q21_agentic_engineering_concepts_4

- Claim: approved read-only tools
- Claim type: fact
- Quotation:
  > limited to approved read-only tools and a turn budget
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: Approved read-only tools constrain which actions the investigation agent can take.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q21_agentic_engineering_concepts_5

- Claim: turn budget
- Claim type: fact
- Quotation:
  > Bounding it to approved read-only tools and a turn budget keeps its autonomy inside the stage
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The turn budget limits the agent's autonomy within the investigation stage.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q21_agentic_engineering_concepts_6

- Claim: human approval step
- Claim type: fact
- Quotation:
  > The final decision must pass a human approval step
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: A human approval step controls the final decision at a fixed point in the workflow.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: CS Concepts

Verdict: **SUPPORTED** (score 100/100)
Explanation: 1/1 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q21_cs_concepts_1

- Claim: audit record
- Claim type: fact
- Quotation:
  > Every case passes through them in order, and the workflow writes the audit record itself.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The workflow writes an audit record so auditors can verify that each case passed the required checks.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Situation

Verdict: **SUPPORTED** (score 100/100)
Explanation: 4/4 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q21_situation_1

- Claim: A compliance system must run three mandatory checks in a fixed order for each case
- Claim type: fact
- Quotation:
  > A compliance system must run three mandatory checks on each case in a fixed order
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly requires three mandatory checks in a fixed order for each case.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q21_situation_2

- Claim: investigate case-specific evidence
- Claim type: fact
- Quotation:
  > then carry out an investigation whose evidence sources differ from case to case
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question requires an investigation with evidence sources that vary by case.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q21_situation_3

- Claim: secure human approval for the final decision
- Claim type: fact
- Quotation:
  > The final decision must pass a human approval step
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly requires a human approval step for the final decision.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q21_situation_4

- Claim: show auditors that no case skipped the checks
- Claim type: fact
- Quotation:
  > auditors must see that no case skipped the checks
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly requires auditors to see that no case skipped the checks.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q21_solution_1

- Claim: Implement the three mandatory checks and human approval step as deterministic workflow stages in code
- Claim type: fact
- Quotation:
  > Implement the mandatory checks and the approval step as deterministic workflow stages in code
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer specifies implementing the mandatory checks and approval as deterministic workflow stages in code.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q21_solution_2

- Claim: ensuring each case passes through them in the same order and leaves an audit record
- Claim type: fact
- Quotation:
  > so that each case passes through them in the same order and leaves an audit record
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer states that each case passes through the stages in the same order and leaves an audit record.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q21_solution_3

- Claim: let a bounded agent within the investigation stage choose evidence tools for each case from approved read-only tools within a turn budget
- Claim type: fact
- Quotation:
  > Inside the investigation stage, let a bounded agent choose which evidence tools to call for each case, limited to approved read-only tools and a turn budget
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer places a bounded agent in the investigation stage, choosing evidence tools under read-only and turn-budget limits.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 3 claim(s) assessed; material field issue(s): The second recommendation omits the explanation's attribution to Anthropic.
Issues:
- The second recommendation omits the explanation's attribution to Anthropic.

### Claim q21_recommendations_1

- Claim: Implement the mandatory checks and the approval step as deterministic workflow stages in code, so that each case passes through them in the same order and leaves an audit record.
- Claim type: recommendation
- Quotation:
  > Implement the mandatory checks and the approval step as deterministic workflow stages in code, so that each case passes through them in the same order and leaves an audit record
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends deterministic stages for mandatory checks and approval, preserving their order and producing an audit record.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q21_recommendations_2

- Claim: Use workflows for well-defined steps that need predictability.
- Claim type: recommendation
- Quotation:
  > Anthropic recommends workflows for well-defined steps that need predictability.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation attributes this recommendation to Anthropic, although the field value omits that attribution.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q21_recommendations_3

- Claim: Inside the investigation stage, let a bounded agent choose which evidence tools to call for each case, limited to approved read-only tools and a turn budget.
- Claim type: recommendation
- Quotation:
  > Inside the investigation stage, let a bounded agent choose which evidence tools to call for each case, limited to approved read-only tools and a turn budget
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends a bounded investigation agent using approved read-only evidence tools within a turn budget.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Source Links

Deterministic extraction; no semantic score.
Question character range: [39321, 41650)

- [Anthropic Engineering: Building Effective AI Agents – When (and when not) to use agents](https://www.anthropic.com/engineering/building-effective-agents#when-and-when-not-to-use-agents)
- [Anthropic Engineering: Building Effective AI Agents – Combining and customizing these patterns](https://www.anthropic.com/engineering/building-effective-agents#combining-and-customizing-these-patterns)
- [Claude Code documentation: How the agent loop works – Turns and budget](https://code.claude.com/docs/en/agent-sdk/agent-loop#turns-and-budget)

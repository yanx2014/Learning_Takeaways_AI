# Question 2

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 90/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Agentic Engineering Concepts

Verdict: **SUPPORTED** (score 100/100)
Explanation: 4/4 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q2_agentic_engineering_concepts_1

- Claim: AskUserQuestion
- Claim type: fact
- Quotation:
  > Claude interviews you first using the AskUserQuestion tool.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The source identifies AskUserQuestion as the tool Claude uses to interview the developer about requirements.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q2_agentic_engineering_concepts_2

- Claim: self-contained SPEC.md
- Claim type: fact
- Quotation:
  > write a self-contained SPEC.md, then implement it in a fresh session
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The self-contained SPEC.md preserves requirements as the agent's reference for implementation in a subsequent session.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q2_agentic_engineering_concepts_3

- Claim: fresh session
- Claim type: fact
- Quotation:
  > Implementing in a fresh session gives Claude clean context focused on the work, with the spec as its reference
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: A fresh session resets the working context before Claude implements the specification.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q2_agentic_engineering_concepts_4

- Claim: clean context
- Claim type: fact
- Quotation:
  > Implementing in a fresh session gives Claude clean context focused on the work, with the spec as its reference
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: Clean context keeps Claude focused on implementation while using the specification as its reference.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: CS Concepts

Verdict: **SUPPORTED** (score 90/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q2_cs_concepts_1

- Claim: edge cases
- Claim type: fact
- Quotation:
  > unstated edge cases surfaced halfway through implementation
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly identifies edge cases as implementation problems that should be considered early.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q2_cs_concepts_2

- Claim: interfaces
- Claim type: fact
- Quotation:
  > they name the files and interfaces involved
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **90/100**
- Relevance explanation: The explanation identifies interfaces as technical elements a specification should name.
- Composite score: **90**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 90/100 meets the support threshold.

### Claim q2_cs_concepts_3

- Claim: end-to-end verification
- Claim type: fact
- Quotation:
  > end with an end-to-end verification step
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends an end-to-end verification step in the specification.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Situation

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q2_situation_1

- Claim: A customer data-export feature has only a two-line ticket
- Claim type: fact
- Quotation:
  > a customer data-export feature, but the requirements exist only as a two-line ticket
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly states that the customer data-export feature's requirements exist only as a two-line ticket.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q2_situation_2

- Claim: earlier attempts went off course when unstated edge cases surfaced after the session's context had filled with exploration
- Claim type: fact
- Quotation:
  > Earlier attempts at similar features went off course because unstated edge cases surfaced halfway through implementation, after the session's context had filled with exploration.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question attributes earlier failures on similar features to unstated edge cases surfacing after exploration filled the session's context.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q2_solution_1

- Claim: Ask Claude to interview the developer using AskUserQuestion about implementation, UI, edge cases, and tradeoffs
- Claim type: fact
- Quotation:
  > It asks about implementation, UI, edge cases, and tradeoffs you may not have considered
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends an AskUserQuestion interview covering implementation, UI, edge cases, and tradeoffs.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q2_solution_2

- Claim: write a self-contained SPEC.md naming files, interfaces, scope exclusions, and an end-to-end verification step
- Claim type: fact
- Quotation:
  > The most useful specs are self-contained: they name the files and interfaces involved, state what is out of scope, and end with an end-to-end verification step.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation specifies a self-contained SPEC.md that names files and interfaces, states exclusions, and ends with end-to-end verification.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q2_solution_3

- Claim: then implement it in a fresh session with the spec as its reference
- Claim type: fact
- Quotation:
  > Implementing in a fresh session gives Claude clean context focused on the work, with the spec as its reference
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation recommends implementing in a fresh session with the spec as the reference to provide clean context.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q2_recommendations_1

- Claim: For larger features, have Claude interview you using AskUserQuestion about implementation, UI, edge cases, and tradeoffs, then write a complete spec to SPEC.md.
- Claim type: recommendation
- Quotation:
  > Claude Code's best practices recommend that, for larger features, Claude interviews you first using the AskUserQuestion tool. It asks about implementation, UI, edge cases, and tradeoffs you may not have considered, then writes a complete spec to SPEC.md.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends an AskUserQuestion interview covering these topics and producing SPEC.md for larger features.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q2_recommendations_2

- Claim: Make specs self-contained by naming the files and interfaces involved, stating what is out of scope, and ending with an end-to-end verification step.
- Claim type: recommendation
- Quotation:
  > The most useful specs are self-contained: they name the files and interfaces involved, state what is out of scope, and end with an end-to-end verification step.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation identifies these elements as characteristics of useful, self-contained specs.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q2_recommendations_3

- Claim: Implement the spec in a fresh session so Claude has clean context focused on the work, with the spec as its reference.
- Claim type: recommendation
- Quotation:
  > Implementing in a fresh session gives Claude clean context focused on the work, with the spec as its reference, which avoids the context problem from earlier attempts.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation recommends a fresh implementation session for clean context with the spec as reference.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Source Links

Deterministic extraction; no semantic score.
Question character range: [1828, 3667)

- [Claude Code documentation: Best practices for Claude Code – Let Claude interview you](https://code.claude.com/docs/en/best-practices#let-claude-interview-you)
- [Claude Code documentation: Best practices for Claude Code – Manage context aggressively](https://code.claude.com/docs/en/best-practices#manage-context-aggressively)
- [Claude Code documentation: Best practices for Claude Code – Avoid common failure patterns](https://code.claude.com/docs/en/best-practices#avoid-common-failure-patterns)

# Question 7

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Agentic Engineering Concepts

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 2 claim(s) assessed; material field issue(s): The field omits implementing in bounded steps and delivering small changes for reviewers to approve one at a time, both relevant to agent workflow and human review.
Issues:
- The field omits implementing in bounded steps and delivering small changes for reviewers to approve one at a time, both relevant to agent workflow and human review.

### Claim q7_agentic_engineering_concepts_1

- Claim: plan mode
- Claim type: fact
- Quotation:
  > using plan mode to separate research from implementation
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: Plan mode structures Claude's exploration and planning before implementation.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q7_agentic_engineering_concepts_2

- Claim: tests that Claude runs after each step
- Claim type: fact
- Quotation:
  > with tests that Claude runs after each step to verify security behavior
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: Claude runs tests after each step to verify its work and preserve security behavior.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

## Field: CS Concepts

Verdict: **SUPPORTED** (score 95/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q7_cs_concepts_1

- Claim: authentication module
- Claim type: fact
- Quotation:
  > A developer asks Claude Code to modernize a widely used authentication module that spans about forty files.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: The authentication module is the software component being modernized and represents a general security concept.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

### Claim q7_cs_concepts_2

- Claim: security behavior
- Claim type: fact
- Quotation:
  > A single large patch could silently change security behavior
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: Security behavior is the property that the changes and tests must preserve.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

### Claim q7_cs_concepts_3

- Claim: commit
- Claim type: fact
- Quotation:
  > each commit can be reverted on its own if something goes wrong
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: Each commit records a bounded change that can be reviewed and reverted independently.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

## Field: Situation

Verdict: **SUPPORTED** (score 98/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q7_situation_1

- Claim: Modernizing a widely used authentication module spanning about forty files
- Claim type: fact
- Quotation:
  > A developer asks Claude Code to modernize a widely used authentication module that spans about forty files.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly describes modernizing a widely used authentication module spanning about forty files.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q7_situation_2

- Claim: risks silently changing security behavior in a large patch
- Claim type: fact
- Quotation:
  > A single large patch could silently change security behavior
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly states that a single large patch could silently change security behavior.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q7_situation_3

- Claim: reviewers cannot approve unless they can review it in pieces
- Claim type: fact
- Quotation:
  > reviewers have said they will not approve a change they cannot review in pieces
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **98/100**
- Relevance explanation: The question states that reviewers will not approve a change they cannot review in pieces.
- Composite score: **98**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 98/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q7_solution_1

- Claim: Explore and plan in plan mode first
- Claim type: fact
- Quotation:
  > Explore and plan in plan mode first
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly calls for exploring and planning in plan mode before implementation.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q7_solution_2

- Claim: implement in bounded steps, each with its own commit
- Claim type: fact
- Quotation:
  > implement in bounded steps, each with its own commit
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly recommends bounded implementation steps, each with its own commit.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q7_solution_3

- Claim: tests that Claude runs after each step to verify security behavior
- Claim type: fact
- Quotation:
  > tests that Claude runs after each step to verify security behavior
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer specifies tests Claude runs after each step to verify security behavior.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **SUPPORTED** (score 100/100)
Explanation: 4/4 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q7_recommendations_1

- Claim: Explore and plan before coding, using plan mode to separate research from implementation.
- Claim type: recommendation
- Quotation:
  > Anthropic's Claude Code best practices recommend exploring and planning before coding, using plan mode to separate research from implementation.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly attributes exploration and planning before coding, with plan mode separating research from implementation, to Anthropic's best practices.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q7_recommendations_2

- Claim: Implement in bounded steps, each with its own commit.
- Claim type: recommendation
- Quotation:
  > Explore and plan in plan mode first, then implement in bounded steps, each with its own commit and with tests that Claude runs after each step to verify security behavior
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation directly recommends implementing in bounded steps, each with its own commit.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q7_recommendations_3

- Claim: Give Claude tests it can run after each step to verify that security behavior is unchanged.
- Claim type: recommendation
- Quotation:
  > Giving Claude tests it can run after each step lets it verify that security behavior is unchanged, rather than stopping when the work merely looks done.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation directly recommends giving Claude tests to run after each step to verify that security behavior remains unchanged.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q7_recommendations_4

- Claim: Provide reviewers with small, tested changes they can approve one at a time.
- Claim type: recommendation
- Quotation:
  > Reviewers receive a series of small, tested changes they can approve one at a time.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation says reviewers receive small, tested changes they can approve one at a time.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Source Links

Deterministic extraction; no semantic score.
Question character range: [11408, 13155)

- [Claude Code documentation: Best practices – Explore first, then plan, then code](https://code.claude.com/docs/en/best-practices#explore-first-then-plan-then-code)
- [Claude Code documentation: Best practices – Give Claude a way to verify its work](https://code.claude.com/docs/en/best-practices#give-claude-a-way-to-verify-its-work)
- [Claude Code documentation: Common workflows – Refactor code](https://code.claude.com/docs/en/common-workflows#refactor-code)

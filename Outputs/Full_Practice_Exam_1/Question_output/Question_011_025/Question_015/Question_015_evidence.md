# Question 15

## Evidence Audit

Overall verdict: **FAIL** (score 70/100)
Verification status: **FAIL** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Situation

Verdict: **SUPPORTED** (score 95/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q15_situation_01

- Claim: A test suite prints about 10,000 mostly passing lines per run
- Claim type: fact
- Quotation:
  > A team's Claude Code sessions run a test suite that prints about 10,000 lines per run, mostly passing tests.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The quotation exactly supports the suite producing about 10,000 lines per run, mostly from passing tests.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q15_situation_02

- Claim: consuming much of the context window
- Claim type: fact
- Quotation:
  > Each run fills much of the context window
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The quotation directly states that each run fills much of the context window.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q15_situation_03

- Claim: causing frequent compaction in long Claude Code sessions
- Claim type: fact
- Quotation:
  > long sessions compact often.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: The quotation directly supports frequent compaction during long sessions; causation is reasonably implied by the preceding context-window statement.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 4/4 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q15_solution_01

- Claim: Set up a PreToolUse hook on Bash
- Claim type: fact
- Quotation:
  > A PreToolUse hook on Bash
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly specifies a PreToolUse hook on Bash.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q15_solution_02

- Claim: wraps test commands and filters their output to failures and errors before Claude sees it
- Claim type: fact
- Quotation:
  > wraps test commands so their output is filtered to failures and errors before Claude sees it
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer directly states that the hook wraps test commands and filters output to failures and errors before Claude sees it.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q15_solution_03

- Claim: without changing the test command
- Claim type: fact
- Quotation:
  > The test command stays the same
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly says the test command stays the same while the hook changes only what reaches the conversation.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q15_solution_04

- Claim: keeping context small
- Claim type: fact
- Quotation:
  > keeping context small
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly identifies keeping context small as the result of filtering test output.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: CS Concepts

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q15_cs_01

- Claim: test suite
- Claim type: fact
- Quotation:
  > test suite
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly states that the team's sessions run a test suite.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q15_cs_02

- Claim: context window
- Claim type: fact
- Quotation:
  > context window
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly says each test run fills much of the context window.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q15_cs_03

- Claim: filters test output
- Claim type: fact
- Quotation:
  > filters test output
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly describes a hook that filters test output to show only failures.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Agentic Engineering Concepts

Verdict: **UNSUPPORTED** (score 70/100)
Explanation: At least one claim is unsupported by its declared evidence.
Issues:
- “sessions compact” is grammatically incomplete and omits the material qualifier “far less often.”

### Claim q15_agentic_01

- Claim: PreToolUse hook on Bash
- Claim type: fact
- Quotation:
  > PreToolUse hook on Bash
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly specifies a PreToolUse hook on Bash as the recommended setup.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q15_agentic_02

- Claim: custom hooks
- Claim type: fact
- Quotation:
  > custom hooks
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: The explanation explicitly identifies custom hooks as the mechanism for preprocessing output before Claude sees it.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

### Claim q15_agentic_03

- Claim: sessions compact
- Claim type: fact
- Quotation:
  > sessions compact far less often
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **70/100**
- Relevance explanation: The explanation supports that sessions compact far less often, but the field value drops the essential frequency qualifier.
- Composite score: **70**/100
- Final verdict: **UNSUPPORTED**
- Final explanation: Exact text match alone is insufficient; semantic relevance 70/100 is below threshold.

## Field: Recommendations

Verdict: **SUPPORTED** (score 100/100)
Explanation: 1/1 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q15_recommendation_01

- Claim: Offload processing to hooks so data is preprocessed before Claude sees it.
- Claim type: recommendation
- Quotation:
  > Claude Code's cost guidance recommends offloading processing to hooks: custom hooks can preprocess data before Claude sees it.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends offloading processing to hooks so data is preprocessed before Claude sees it.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Links

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q15_link_01

- Claim: Claude Code documentation: Manage costs effectively – Offload processing to hooks and skills — https://code.claude.com/docs/en/costs#offload-processing-to-hooks-and-skills
- Claim type: fact
- Quotation:
  > Claude Code documentation: Manage costs effectively – Offload processing to hooks and skills
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The link title and URL exactly match the first supplied field entry and its cited references section.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q15_link_02

- Claim: Claude Code documentation: Manage costs effectively – Reduce token usage — https://code.claude.com/docs/en/costs#reduce-token-usage
- Claim type: fact
- Quotation:
  > Claude Code documentation: Manage costs effectively – Reduce token usage
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The link title and URL exactly match the second supplied field entry and its cited references section.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q15_link_03

- Claim: Claude Code documentation: Hooks reference – Hook events — https://code.claude.com/docs/en/hooks#hook-events
- Claim type: fact
- Quotation:
  > Claude Code documentation: Hooks reference – Hook events
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The link title and URL exactly match the third supplied field entry and its cited references section.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

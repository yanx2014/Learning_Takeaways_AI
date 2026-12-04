# Question 25

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 100/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Situation

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q25_situation_1

- Claim: A coding agent's relative file paths lead to edits in the wrong files after it changes directories
- Claim type: fact
- Quotation:
  > During long runs the agent changes directories to run tests, and later edits land in the wrong files.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question describes relative paths, directory changes during tests, and subsequent edits landing in the wrong files.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q25_situation_2

- Claim: despite detailed prompt instructions
- Claim type: fact
- Quotation:
  > The prompt already explains the directory rules in detail, yet the mistakes continue.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question states that detailed directory rules are already in the prompt but mistakes continue.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 1/1 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q25_solution_1

- Claim: Require absolute paths in file tools so the argument format prevents the mistake wherever the agent is working
- Claim type: inference
- Quotation:
  > Change the file tools to require absolute paths, so the argument format itself prevents the mistake wherever the agent is working
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The claim matches the supplied correct answer and explanation: requiring absolute paths prevents working-directory changes from misdirecting file operations.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: CS Concepts

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q25_cs_1

- Claim: relative file paths
- Claim type: fact
- Quotation:
  > The model made mistakes with relative file paths after the agent moved out of the root directory
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: Relative file paths are central to the described mistakes after the agent changes directories.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q25_cs_2

- Claim: absolute paths
- Claim type: fact
- Quotation:
  > changing the tool to always require absolute paths made the model use it flawlessly.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: Requiring absolute paths is the recommended change to prevent directory-dependent errors.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q25_cs_3

- Claim: current working directory
- Claim type: fact
- Quotation:
  > A coding agent's file tools accept paths relative to the current working directory.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The current working directory determines how the file tools resolve relative paths.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Agentic Engineering Concepts

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q25_agentic_1

- Claim: poka-yoke tools
- Claim type: fact
- Quotation:
  > One recommendation is to poka-yoke tools: change the arguments so that mistakes become harder to make.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends poka-yoking tool arguments to make mistakes harder.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q25_agentic_2

- Claim: tool definitions
- Claim type: fact
- Quotation:
  > Anthropic's guidance on building agents says tool definitions deserve as much prompt engineering attention as the main prompt.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly identifies tool definitions as deserving substantial prompt engineering attention.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q25_agentic_3

- Claim: prompt engineering
- Claim type: fact
- Quotation:
  > Anthropic's guidance on building agents says tool definitions deserve as much prompt engineering attention as the main prompt.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly connects prompt engineering to tool definitions and the main prompt.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q25_recommendation_1

- Claim: Give tool definitions as much prompt engineering attention as the main prompt.
- Claim type: recommendation
- Quotation:
  > Anthropic's guidance on building agents says tool definitions deserve as much prompt engineering attention as the main prompt.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly attributes equal prompt engineering attention for tool definitions and the main prompt to Anthropic’s guidance.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q25_recommendation_2

- Claim: Change tool arguments to make mistakes harder to make.
- Claim type: recommendation
- Quotation:
  > One recommendation is to poka-yoke tools: change the arguments so that mistakes become harder to make.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation recommends changing tool arguments to make mistakes harder, describing this as poka-yoke.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q25_recommendation_3

- Claim: Require absolute paths in file tools to prevent errors regardless of the current directory.
- Claim type: recommendation
- Quotation:
  > Change the file tools to require absolute paths, so the argument format itself prevents the mistake wherever the agent is working
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation recommends requiring absolute paths to prevent the relative-path mistake regardless of the current directory.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Links

Verdict: **SUPPORTED** (score 100/100)
Explanation: 1/1 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q25_link_1

- Claim: https://www.anthropic.com/engineering/building-effective-agents#appendix-2-prompt-engineering-your-tools
- Claim type: fact
- Quotation:
  > https://www.anthropic.com/engineering/building-effective-agents#appendix-2-prompt-engineering-your-tools
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The referenced appendix directly supports the question’s recommendation to require absolute paths in file tools.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

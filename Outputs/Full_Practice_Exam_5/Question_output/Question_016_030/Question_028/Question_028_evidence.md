# Question 28

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Situation

Verdict: **SUPPORTED** (score 100/100)
Explanation: 1/1 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q28_situation_1

- Claim: A CI job without an attached terminal needs a machine-readable repository summary for a later pipeline step and must exit without waiting for input.
- Claim type: fact
- Quotation:
  > A CI job must run Claude Code once against the checked-out repository, write a machine-readable result that a later pipeline step parses, and exit without waiting for input. The pipeline has no terminal attached
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly describes a terminal-free CI job requiring a machine-readable repository summary for a later step and an exit without input.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q28_solution_1

- Claim: Run `claude -p "Summarize the repository" --output-format json` non-interactively
- Claim type: fact
- Quotation:
  > claude -p "Summarize the repository" --output-format json
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question supplies this exact command, and the correct answer states that -p runs Claude Code non-interactively.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q28_solution_2

- Claim: print one JSON object containing the result and session metadata, then exit for parsing by a later pipeline step
- Claim type: fact
- Quotation:
  > prints one JSON object containing the result and session metadata, and exits, so that a later pipeline step can parse the output
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly states that the invocation prints one JSON object with the result and session metadata, then exits for later parsing.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: CS Concepts

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q28_cs_1

- Claim: structured JSON
- Claim type: fact
- Quotation:
  > the output is structured JSON
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: Structured JSON directly describes the machine-readable output required by the pipeline and specified in the explanation.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q28_cs_2

- Claim: session metadata
- Claim type: fact
- Quotation:
  > session metadata such as the session ID
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: Session metadata is explicitly included in the JSON output described by the correct answer and explanation.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Agentic Engineering Concepts

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 1 claim(s) assessed; material field issue(s): The field omits structured JSON output, session metadata, and the process-and-exit behavior used for pipeline automation.
Issues:
- The field omits structured JSON output, session metadata, and the process-and-exit behavior used for pipeline automation.

### Claim q28_agentic_1

- Claim: non-interactively
- Claim type: fact
- Quotation:
  > runs Claude Code non-interactively
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly states that the -p flag runs Claude Code non-interactively, directly addressing the CI job’s no-input requirement.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **SUPPORTED** (score 100/100)
Explanation: 1/1 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q28_recommendation_1

- Claim: If output must conform to a specific schema, add --json-schema to the same invocation.
- Claim type: recommendation
- Quotation:
  > If the team needed output that conforms to a specific schema, it could add --json-schema to the same invocation.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The recommendation accurately preserves the explanation’s conditional suggestion to add --json-schema when a specific output schema is needed.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Links

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q28_link_1

- Claim: https://code.claude.com/docs/en/headless#basic-usage
- Claim type: fact
- Quotation:
  > https://code.claude.com/docs/en/headless#basic-usage
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The supplied reference exactly matches the basic usage link relevant to non-interactive execution.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q28_link_2

- Claim: https://code.claude.com/docs/en/headless#get-structured-output
- Claim type: fact
- Quotation:
  > https://code.claude.com/docs/en/headless#get-structured-output
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The supplied reference exactly matches the structured output link relevant to machine-readable JSON.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

# Question 44

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Agentic Engineering Concepts

Verdict: **SUPPORTED** (score 90/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q44_agentic_engineering_concepts_1

- Claim: non-interactive mode
- Claim type: fact
- Quotation:
  > A CI pipeline runs Claude Code in non-interactive mode each night
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: Non-interactive mode describes how Claude Code operates without direct user interaction in the pipeline.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

### Claim q44_agentic_engineering_concepts_2

- Claim: Agent SDK's interrupt()
- Claim type: fact
- Quotation:
  > call the Agent SDK's interrupt(), before stopping the process, so Claude Code ends the turn in progress instead of abandoning it
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The Agent SDK's interrupt() ends the active agent turn cleanly before the process stops.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q44_agentic_engineering_concepts_3

- Claim: SessionEnd hooks
- Claim type: fact
- Quotation:
  > runs only SessionEnd hooks as it exits
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **90/100**
- Relevance explanation: SessionEnd hooks define agent session lifecycle behavior when Claude Code exits.
- Composite score: **90**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 90/100 meets the support threshold.

## Field: CS Concepts

Verdict: **SUPPORTED** (score 90/100)
Explanation: 4/4 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q44_cs_concepts_1

- Claim: SIGTERM
- Claim type: fact
- Quotation:
  > stops the job with SIGTERM
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: SIGTERM is the process termination signal that triggers the unfinished run.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q44_cs_concepts_2

- Claim: SIGINT
- Claim type: fact
- Quotation:
  > send SIGINT, or call the Agent SDK's interrupt(), before stopping the process
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: SIGINT is the process signal recommended to end the current turn cleanly.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q44_cs_concepts_3

- Claim: code 143
- Claim type: fact
- Quotation:
  > Claude Code exits with code 143
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: Code 143 is the reported process exit code after SIGTERM.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

### Claim q44_cs_concepts_4

- Claim: Bash process tree
- Claim type: fact
- Quotation:
  > Claude Code also kills any running Bash process tree
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **90/100**
- Relevance explanation: Bash process tree describes the subprocess hierarchy that Claude Code kills on SIGTERM.
- Composite score: **90**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 90/100 meets the support threshold.

## Field: Situation

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 2 claim(s) assessed; material field issue(s): The situation omits the engineers' goal of ending cancelled runs' turns cleanly.
Issues:
- The situation omits the engineers' goal of ending cancelled runs' turns cleanly.

### Claim q44_situation_1

- Claim: A CI pipeline stops an overrunning non-interactive Claude Code run with SIGTERM
- Claim type: fact
- Quotation:
  > A CI pipeline runs Claude Code in non-interactive mode each night and stops the job with SIGTERM when it overruns its slot.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly describes a CI pipeline sending SIGTERM to an overrunning non-interactive Claude Code job.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q44_situation_2

- Claim: leaving the last turn unfinished and without a recorded result
- Claim type: fact
- Quotation:
  > When a non-interactive run is stopped with SIGTERM, Claude Code exits with code 143 and leaves the turn in progress unfinished, recording no result for it.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation states that SIGTERM leaves the current turn unfinished and records no result for it.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q44_solution_1

- Claim: Send SIGINT or call the Agent SDK's interrupt() before stopping the process
- Claim type: fact
- Quotation:
  > Send SIGINT, or call the Agent SDK's interrupt(), before stopping the process
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly recommends sending SIGINT or calling the Agent SDK's interrupt() before stopping the process.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q44_solution_2

- Claim: Claude Code ends the turn in progress instead of abandoning it
- Claim type: fact
- Quotation:
  > Claude Code ends the turn in progress instead of abandoning it
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly states that this allows Claude Code to end the turn in progress instead of abandoning it.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **SUPPORTED** (score 100/100)
Explanation: 1/1 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q44_recommendations_1

- Claim: Send SIGINT, or call the Agent SDK's interrupt(), before stopping the process, so Claude Code ends the turn in progress instead of abandoning it
- Claim type: recommendation
- Quotation:
  > The documentation says that to end the turn instead, you send SIGINT, or call the Agent SDK's interrupt(), before stopping the process.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends either interrupt method before stopping the process to finish the current turn.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Source Links

Deterministic extraction; no semantic score.
Question character range: [86927, 88548)

- [Claude Code documentation: Run Claude Code programmatically – Stop a run with SIGTERM](https://code.claude.com/docs/en/headless#stop-a-run-with-sigterm)
- [Claude Code documentation: Run Claude Code programmatically – Basic usage](https://code.claude.com/docs/en/headless#basic-usage)
- [Claude Code documentation: Best practices for Claude Code – Run non-interactive mode](https://code.claude.com/docs/en/best-practices#run-non-interactive-mode)

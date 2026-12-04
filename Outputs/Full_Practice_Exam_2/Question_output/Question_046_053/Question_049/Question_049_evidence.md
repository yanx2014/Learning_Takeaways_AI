# Question 49

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Agentic Engineering Concepts

Verdict: **SUPPORTED** (score 100/100)
Explanation: 1/1 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q49_agentic_engineering_concepts_1

- Claim: continuation request
- Claim type: fact
- Quotation:
  > resume with a continuation request
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The answer explicitly recommends a continuation request to resume model generation after a stream error.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: CS Concepts

Verdict: **SUPPORTED** (score 90/100)
Explanation: 6/6 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q49_cs_concepts_1

- Claim: HTTP status codes
- Claim type: fact
- Quotation:
  > The service's error handling inspects only HTTP status codes
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: HTTP status codes are central to why the service misses errors after streaming begins.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q49_cs_concepts_2

- Claim: error events
- Claim type: fact
- Quotation:
  > Errors that occur afterward arrive as error events in the stream
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: Error events signal failures that occur after the stream has started.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q49_cs_concepts_3

- Claim: stream
- Claim type: fact
- Quotation:
  > Once a stream has started, the HTTP status is already 200.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The stream carries report text and subsequent error events after HTTP status 200.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q49_cs_concepts_4

- Claim: overloaded_error
- Claim type: fact
- Quotation:
  > an overloaded_error there corresponds to what would be an HTTP 529 in a non-streaming request.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The source identifies overloaded_error as the error event type emitted during overload.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q49_cs_concepts_5

- Claim: HTTP 529
- Claim type: fact
- Quotation:
  > an overloaded_error there corresponds to what would be an HTTP 529 in a non-streaming request.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: HTTP 529 is the corresponding overload status in a non-streaming request.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q49_cs_concepts_6

- Claim: non-streaming request
- Claim type: fact
- Quotation:
  > an overloaded_error there corresponds to what would be an HTTP 529 in a non-streaming request.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **90/100**
- Relevance explanation: The source contrasts error reporting in a non-streaming request with errors emitted inside a stream.
- Composite score: **90**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 90/100 meets the support threshold.

## Field: Situation

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q49_situation_1

- Claim: A TypeScript service stores incomplete Claude reports as complete
- Claim type: fact
- Quotation:
  > A TypeScript service streams long Claude reports. During a usage peak, some streams return HTTP 200, deliver several paragraphs, then emit an error event of type overloaded_error and stop. The service's error handling inspects only HTTP status codes, so those reports are stored as if they had completed.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question states that the TypeScript service stores interrupted Claude reports as though they had completed.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q49_situation_2

- Claim: because it checks only HTTP status codes and misses overloaded_error events after streaming begins
- Claim type: fact
- Quotation:
  > During a usage peak, some streams return HTTP 200, deliver several paragraphs, then emit an error event of type overloaded_error and stop. The service's error handling inspects only HTTP status codes
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question attributes the failure to checking only HTTP status codes while overloaded_error events occur after streaming starts.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 4/4 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q49_solution_1

- Claim: Handle error events inside the stream as failures
- Claim type: fact
- Quotation:
  > Handle error events inside the stream as failures
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly calls for treating error events inside the stream as failures.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q49_solution_2

- Claim: keep the text received so far
- Claim type: fact
- Quotation:
  > keep the text received so far
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly says to keep the text received so far.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q49_solution_3

- Claim: resume with a continuation request containing the partial response and an instruction to continue for Claude 4.6 and later models
- Claim type: fact
- Quotation:
  > For Claude 4.6 and later models, Anthropic's recovery approach is to capture the partial response and send a new request with a user message containing it and an instruction to continue.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation specifies sending the partial response and an instruction to continue in a new request for Claude 4.6 and later.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q49_solution_4

- Claim: before storing a complete report
- Claim type: fact
- Quotation:
  > before storing a complete report
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer places recovery before storing the complete report.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 2 claim(s) assessed; material field issue(s): The first recommendation omits the Claude 4.6 and later qualification attached to continuation recovery, though the second recommendation supplies it.
Issues:
- The first recommendation omits the Claude 4.6 and later qualification attached to continuation recovery, though the second recommendation supplies it.

### Claim q49_recommendations_1

- Claim: Handle error events inside the stream as failures, keep the text received so far, and resume with a continuation request before storing a complete report.
- Claim type: recommendation
- Quotation:
  > Handle error events inside the stream as failures, keep the text received so far, and resume with a continuation request, as recommended for Claude 4.6 and later models, before storing a complete report
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: The explanation supports handling stream errors, preserving partial text, and continuing before storage, with recovery guidance qualified for Claude 4.6 and later.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

### Claim q49_recommendations_2

- Claim: For Claude 4.6 and later models, capture the partial response and send a new request with a user message containing it and an instruction to continue.
- Claim type: recommendation
- Quotation:
  > For Claude 4.6 and later models, Anthropic's recovery approach is to capture the partial response and send a new request with a user message containing it and an instruction to continue.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly attributes this partial-response continuation method to Anthropic for Claude 4.6 and later models.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Source Links

Deterministic extraction; no semantic score.
Question character range: [95446, 97423)

- [Claude Platform documentation: Streaming messages – Error events](https://platform.claude.com/docs/en/build-with-claude/streaming#error-events)
- [Claude Platform documentation: Streaming messages – Claude 4.6 and later](https://platform.claude.com/docs/en/build-with-claude/streaming#claude-4-6-and-later)
- [Claude Platform documentation: Streaming messages – Error recovery best practices](https://platform.claude.com/docs/en/build-with-claude/streaming#error-recovery-best-practices)

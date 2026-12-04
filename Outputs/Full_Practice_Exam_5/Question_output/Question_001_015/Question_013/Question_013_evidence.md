# Question 13

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Situation

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 3 claim(s) assessed; material field issue(s): The situation omits that users need reports reliably without keeping a browser request open.
Issues:
- The situation omits that users need reports reliably without keeping a browser request open.

### Claim q13_situation_1

- Claim: Compliance report generation takes five to twelve minutes
- Claim type: fact
- Quotation:
  > Generation takes five to twelve minutes
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly states that report generation takes five to twelve minutes.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q13_situation_2

- Claim: causing HTTP client timeouts
- Claim type: fact
- Quotation:
  > clients time out waiting for the HTTP response
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question states that clients time out while waiting for the HTTP response.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q13_situation_3

- Claim: the proxy drops idle connections after five minutes
- Claim type: fact
- Quotation:
  > the company's proxy drops idle connections after five minutes
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly states that the company's proxy drops idle connections after five minutes.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q13_solution_1

- Claim: Return 202 Accepted with a job ID
- Claim type: fact
- Quotation:
  > Return 202 Accepted with a job ID
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly specifies returning 202 Accepted with a job ID.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q13_solution_2

- Claim: generate the report in a background worker using streaming
- Claim type: fact
- Quotation:
  > generate the report in a background worker using streaming
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly specifies generating the report in a background worker using streaming.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q13_solution_3

- Claim: let clients poll a status endpoint for the result
- Claim type: fact
- Quotation:
  > let clients poll a status endpoint for the result
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly specifies that clients poll a status endpoint for the result.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: CS Concepts

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 7 claim(s) assessed; material field issue(s): The field omits client polling, a central part of retrieving the job result.
Issues:
- The field omits client polling, a central part of retrieving the job result.

### Claim q13_cs_1

- Claim: HTTP request
- Claim type: fact
- Quotation:
  > Work that runs for minutes should not hold an HTTP request open.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly discusses avoiding an open HTTP request during long-running work.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q13_cs_2

- Claim: 202 Accepted
- Claim type: fact
- Quotation:
  > Returning 202 Accepted with a job ID
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends returning 202 Accepted.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q13_cs_3

- Claim: job ID
- Claim type: fact
- Quotation:
  > Returning 202 Accepted with a job ID
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends returning a job ID.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q13_cs_4

- Claim: background worker
- Claim type: fact
- Quotation:
  > running the generation in a background worker
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly places report generation in a background worker.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q13_cs_5

- Claim: status endpoint
- Claim type: fact
- Quotation:
  > exposing a status endpoint
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends exposing a status endpoint.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q13_cs_6

- Claim: streaming
- Claim type: fact
- Quotation:
  > generate the report in a background worker using streaming
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly calls for streaming in the background worker.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q13_cs_7

- Claim: timeout
- Claim type: fact
- Quotation:
  > a ten-minute timeout
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly discusses a ten-minute timeout for non-streaming requests.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Agentic Engineering Concepts

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 2 claim(s) assessed; material field issue(s): The field omits the central asynchronous job pattern: a background worker, 202 response with a job ID, and client polling.
Issues:
- The field omits the central asynchronous job pattern: a background worker, 202 response with a job ID, and client polling.

### Claim q13_agentic_1

- Claim: streaming Messages API
- Claim type: fact
- Quotation:
  > using the streaming Messages API
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends the streaming Messages API for long requests, and streaming is part of the correct redesign.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q13_agentic_2

- Claim: Message Batches API
- Claim type: fact
- Quotation:
  > or the Message Batches API
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **90/100**
- Relevance explanation: The explanation explicitly identifies the Message Batches API as an alternative for long requests.
- Composite score: **90**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 90/100 meets the support threshold.

## Field: Recommendations

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 4 claim(s) assessed; material field issue(s): The third recommendation omits attribution to Anthropic. The recommendations omit the explicit instruction for clients to poll the status endpoint for the result.
Issues:
- The third recommendation omits attribution to Anthropic.
- The recommendations omit the explicit instruction for clients to poll the status endpoint for the result.

### Claim q13_recommendation_1

- Claim: Work that runs for minutes should not hold an HTTP request open.
- Claim type: recommendation
- Quotation:
  > Work that runs for minutes should not hold an HTTP request open.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation states this guidance verbatim.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q13_recommendation_2

- Claim: Return 202 Accepted with a job ID, run generation in a background worker, and expose a status endpoint so clients can disconnect and retrieve the result.
- Claim type: recommendation
- Quotation:
  > Returning 202 Accepted with a job ID, running the generation in a background worker, and exposing a status endpoint lets clients disconnect and come back for the result.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends these steps and says clients can disconnect and return for the result.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q13_recommendation_3

- Claim: Use the streaming Messages API or the Message Batches API for long requests, especially those over ten minutes.
- Claim type: recommendation
- Quotation:
  > Anthropic also advises using the streaming Messages API, or the Message Batches API, for long requests, especially those over ten minutes, because networks can drop idle connections.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation attributes this long-request guidance to Anthropic and specifies the same APIs and timing.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q13_recommendation_4

- Claim: The worker should stream even though no user sees the stream.
- Claim type: recommendation
- Quotation:
  > so the worker should stream even though no user sees the stream.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends streaming in the worker even when users do not see the stream.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Links

Verdict: **SUPPORTED** (score 95/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q13_link_1

- Claim: Claude Platform documentation: Errors – Long requests: https://platform.claude.com/docs/en/api/errors#long-requests
- Claim type: fact
- Quotation:
  > https://platform.claude.com/docs/en/api/errors#long-requests
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: The referenced long-request error guidance is directly relevant to avoiding dropped connections during lengthy report generation.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

### Claim q13_link_2

- Claim: Claude Platform documentation: Python SDK – Long requests: https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/python#long-requests
- Claim type: fact
- Quotation:
  > https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/python#long-requests
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: The Python SDK long-request reference is directly relevant to streaming the Messages API call in the background worker.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

### Claim q13_link_3

- Claim: MDN Web Docs: 202 Accepted: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/202
- Claim type: fact
- Quotation:
  > https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/202
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: The 202 Accepted reference directly relates to acknowledging an asynchronous report job before processing completes.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

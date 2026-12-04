# Question 52

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 75/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Situation

Verdict: **NEEDS_HUMAN_REVIEW** (score 75/100)
Explanation: 3 claim(s) assessed; material field issue(s): The question says follow-up answers ignore earlier confirmed facts after a restart; it does not establish that the facts themselves are lost. The situation omits that the service expects the Messages API to remember earlier turns.
Issues:
- The question says follow-up answers ignore earlier confirmed facts after a restart; it does not establish that the facts themselves are lost.
- The situation omits that the service expects the Messages API to remember earlier turns.

### Claim q52_s1

- Claim: A case-management service sends only the latest user message
- Claim type: fact
- Quotation:
  > A case-management service sends only the latest user message
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly states that the service sends only the latest user message.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q52_s2

- Claim: loses earlier case facts after server restarts
- Claim type: fact
- Quotation:
  > After a deploy restarts its servers, follow-up answers ignore facts that caseworkers confirmed earlier.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **75/100**
- Relevance explanation: The question says answers ignore earlier confirmed facts after a restart, but does not establish that those facts were lost.
- Composite score: **75**/100
- Final verdict: **NEEDS_HUMAN_REVIEW**
- Final explanation: Exact quotation match; semantic relevance 75/100 requires human review.

### Claim q52_s3

- Claim: cases can run for weeks
- Claim type: fact
- Quotation:
  > Each case can run for weeks.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly states that each case can run for weeks.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q52_sol1

- Claim: Persist each case's turns in durable storage
- Claim type: inference
- Quotation:
  > Persist each case's turns in durable storage, rebuild the ordered user and assistant messages for each request, and keep separate cases in separate histories
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends durable storage of each case's turns so they survive server restarts.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q52_sol2

- Claim: rebuild the ordered user and assistant messages for each request
- Claim type: inference
- Quotation:
  > Persist each case's turns in durable storage, rebuild the ordered user and assistant messages for each request, and keep separate cases in separate histories
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends rebuilding ordered user and assistant messages for every request.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q52_sol3

- Claim: keep separate cases in separate histories
- Claim type: inference
- Quotation:
  > Persist each case's turns in durable storage, rebuild the ordered user and assistant messages for each request, and keep separate cases in separate histories
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends separate histories to prevent facts leaking between cases.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: CS Concepts

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 2 claim(s) assessed; material field issue(s): The field omits stateless APIs, ordered conversation history, isolation between cases, and context-window management, all material concepts in the explanation.
Issues:
- The field omits stateless APIs, ordered conversation history, isolation between cases, and context-window management, all material concepts in the explanation.

### Claim q52_c1

- Claim: durable storage
- Claim type: fact
- Quotation:
  > Persist each case's turns in durable storage
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends durable storage to preserve each case's conversation.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q52_c2

- Claim: server restart
- Claim type: fact
- Quotation:
  > a server restart does not lose them
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: The explanation directly identifies surviving server restarts as a reason to store case histories durably.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

## Field: Agentic Engineering Concepts

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 5 claim(s) assessed; material field issue(s): The field omits durable storage, reconstruction of ordered user and assistant messages, and separate histories for each case.
Issues:
- The field omits durable storage, reconstruction of ordered user and assistant messages, and separate histories for each case.

### Claim q52_a1

- Claim: Messages API
- Claim type: fact
- Quotation:
  > The Messages API is stateless
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly identifies the Messages API as the interface involved.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q52_a2

- Claim: stateless
- Claim type: fact
- Quotation:
  > The Messages API is stateless
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly states that the Messages API is stateless.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q52_a3

- Claim: conversation
- Claim type: fact
- Quotation:
  > each request contains the whole conversation Claude sees
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation directly discusses including the conversation in each request.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q52_a4

- Claim: context window
- Claim type: fact
- Quotation:
  > within the context window
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly identifies the context window as a limit on long histories.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q52_a5

- Claim: compaction
- Claim type: fact
- Quotation:
  > the application can later add compaction
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly suggests compaction for long-running case histories.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q52_r1

- Claim: Persist each case's turns in durable storage, rebuild the ordered user and assistant messages for each request, and keep separate cases in separate histories.
- Claim type: recommendation
- Quotation:
  > Persist each case's turns in durable storage, rebuild the ordered user and assistant messages for each request, and keep separate cases in separate histories
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation states this recommendation exactly and attributes the underlying practice to Claude Platform documentation.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q52_r2

- Claim: For cases that run for weeks, the application can later add compaction to keep long histories within the context window.
- Claim type: recommendation
- Quotation:
  > For cases that run for weeks, the application can later add compaction to keep long histories within the context window.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly presents later compaction as an optional measure for cases lasting weeks.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Links

Verdict: **NEEDS_HUMAN_REVIEW** (score 85/100)
Explanation: 3/4 claims supported; 1 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q52_l1

- Claim: Claude Platform documentation: Using the Messages API – Basic request and response: https://platform.claude.com/docs/en/build-with-claude/working-with-messages#basic-request-and-response
- Claim type: fact
- Quotation:
  > Claude Platform documentation: Using the Messages API – Basic request and response
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **85/100**
- Relevance explanation: The basic request and response documentation is relevant to the request structure and attribution in the explanation.
- Composite score: **85**/100
- Final verdict: **NEEDS_HUMAN_REVIEW**
- Final explanation: Exact quotation match; semantic relevance 85/100 requires human review.

### Claim q52_l2

- Claim: Claude Platform documentation: Using the Messages API – Multiple conversational turns: https://platform.claude.com/docs/en/build-with-claude/working-with-messages#multiple-conversational-turns
- Claim type: fact
- Quotation:
  > Claude Platform documentation: Using the Messages API – Multiple conversational turns
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: Multiple conversational turns directly relates to rebuilding ordered conversation history for each request.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q52_l3

- Claim: Claude Platform documentation: Context windows – How the context window works: https://platform.claude.com/docs/en/build-with-claude/context-windows#how-the-context-window-works
- Claim type: fact
- Quotation:
  > Claude Platform documentation: Context windows – How the context window works
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **90/100**
- Relevance explanation: Context-window mechanics are relevant to managing histories that grow over weeks.
- Composite score: **90**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 90/100 meets the support threshold.

### Claim q52_l4

- Claim: Claude Platform documentation: Compaction – Choose how to compact: https://platform.claude.com/docs/en/build-with-claude/compaction#choose-how-to-compact
- Claim type: fact
- Quotation:
  > Claude Platform documentation: Compaction – Choose how to compact
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **90/100**
- Relevance explanation: Compaction is relevant to the explanation's proposed handling of long case histories.
- Composite score: **90**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 90/100 meets the support threshold.

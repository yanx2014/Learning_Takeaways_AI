# Question 11

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 90/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Agentic Engineering Concepts

Verdict: **SUPPORTED** (score 95/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q11_agentic_engineering_concepts_1

- Claim: memory tool
- Claim type: fact
- Quotation:
  > The memory tool lets Claude store what it learns in files and read them back in later conversations.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The memory tool retains preferences across separate conversations, directly addressing the agent's persistent context.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q11_agentic_engineering_concepts_2

- Claim: client-side tool
- Claim type: fact
- Quotation:
  > Because it is a client-side tool, the application executes each memory operation against storage it controls.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: The client-side tool delegates memory operations to the application, defining how the agent interacts with controlled storage.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

## Field: CS Concepts

Verdict: **SUPPORTED** (score 90/100)
Explanation: 4/4 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q11_cs_concepts_1

- Claim: per-user storage
- Claim type: fact
- Quotation:
  > map its memory directory to per-user storage in the handler
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: Per-user storage isolates each user's saved preferences, a general data storage and access control concept.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q11_cs_concepts_2

- Claim: prefix
- Claim type: fact
- Quotation:
  > The memory path is a prefix that the handler maps onto real storage
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **90/100**
- Relevance explanation: The path prefix identifies a storage location mapped by the handler, a general file path concept.
- Composite score: **90**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 90/100 meets the support threshold.

### Claim q11_cs_concepts_3

- Claim: validate
- Claim type: fact
- Quotation:
  > The handler can also validate or strip sensitive data before anything is written.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: Validation checks data before storage and is a general computing technique.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

### Claim q11_cs_concepts_4

- Claim: strip sensitive data
- Claim type: fact
- Quotation:
  > The handler can also validate or strip sensitive data before anything is written.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: Stripping sensitive data before writing is a general data sanitization technique.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

## Field: Situation

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q11_situation_1

- Claim: A customer-service application must retain each user's approved preferences across conversations
- Claim type: fact
- Quotation:
  > A customer-service application on the Messages API must remember each user's approved preferences, such as language and contact channel, across separate conversations.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly requires retaining each user's approved preferences across separate conversations.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q11_situation_2

- Claim: without reloading full past conversations
- Claim type: fact
- Quotation:
  > It must not reload full past conversations into each request
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly prohibits reloading full past conversations into each request.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q11_situation_3

- Claim: exposing one user's data to another user's session
- Claim type: fact
- Quotation:
  > one user's stored data must never be visible in another user's session
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly prohibits one user's stored data from being visible in another user's session.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q11_solution_1

- Claim: Enable the memory tool and map its memory directory to per-user storage in the handler
- Claim type: fact
- Quotation:
  > Enable the memory tool and map its memory directory to per-user storage in the handler
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly recommends enabling the memory tool and mapping its directory to per-user storage in the handler.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q11_solution_2

- Claim: so Claude saves and reads only that user's concise approved preferences across conversations
- Claim type: fact
- Quotation:
  > Claude saves concise preferences rather than full transcripts, so later requests stay small while the preferences carry over.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question specifies approved preferences, and the explanation says concise preferences carry over across conversations.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q11_solution_3

- Claim: without reloading full past conversations or exposing them to other users' sessions
- Claim type: fact
- Quotation:
  > It must not reload full past conversations into each request, and one user's stored data must never be visible in another user's session.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question requires avoiding full conversation reloads and preventing one user's data from appearing in another user's session.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **SUPPORTED** (score 100/100)
Explanation: 1/1 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q11_recommendations_1

- Claim: Enable the memory tool and map its memory directory to per-user storage in the handler, so Claude saves and reads only that user's preferences.
- Claim type: recommendation
- Quotation:
  > Enable the memory tool and map its memory directory to per-user storage in the handler, so Claude saves and reads only that user's preferences
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends enabling the memory tool and mapping its directory to per-user storage to isolate saved preferences.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Source Links

Deterministic extraction; no semantic score.
Question character range: [19039, 20894)

- [Claude Platform documentation: Memory tool – How it works](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool#how-it-works)
- [Claude Platform documentation: Memory tool – Security considerations](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool#security-considerations)
- [Claude Platform documentation: Using the Messages API – Multiple conversational turns](https://platform.claude.com/docs/en/build-with-claude/working-with-messages#multiple-conversational-turns)

# Question 1

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 85/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Agentic Engineering Concepts

Verdict: **SUPPORTED** (score 95/100)
Explanation: 6/6 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q1_agentic_engineering_concepts_1

- Claim: context window
- Claim type: fact
- Quotation:
  > When the context window approaches its limit, the SDK compacts the conversation and emits a compact_boundary message.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The context window limit triggers compaction, explaining why the agent can lose earlier instructions.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q1_agentic_engineering_concepts_2

- Claim: Compaction
- Claim type: fact
- Quotation:
  > Compaction replaces older messages with a summary, so specific instructions from early in the conversation may not be preserved.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: Compaction summarizes older conversation content and can omit the agent's initial rule.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q1_agentic_engineering_concepts_3

- Claim: compact_boundary
- Claim type: fact
- Quotation:
  > When the context window approaches its limit, the SDK compacts the conversation and emits a compact_boundary message.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: The compact_boundary message signals compaction and links the observed lapses to context management.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

### Claim q1_agentic_engineering_concepts_4

- Claim: CLAUDE.md
- Claim type: fact
- Quotation:
  > The documentation says persistent rules belong in CLAUDE.md, loaded through settingSources, rather than in the initial prompt, because CLAUDE.md content is re-injected on every request.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: CLAUDE.md holds persistent agent instructions and provides guidance to the compactor.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q1_agentic_engineering_concepts_5

- Claim: settingSources
- Claim type: fact
- Quotation:
  > The documentation says persistent rules belong in CLAUDE.md, loaded through settingSources, rather than in the initial prompt, because CLAUDE.md content is re-injected on every request.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: settingSources loads CLAUDE.md so the agent receives the persistent rule.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q1_agentic_engineering_concepts_6

- Claim: summary instructions
- Claim type: fact
- Quotation:
  > Move the rule into the project's CLAUDE.md, loaded through settingSources, and add summary instructions there that tell the compactor what it must preserve
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: Summary instructions tell the compactor which rules and decisions to preserve.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: CS Concepts

Verdict: **SUPPORTED** (score 100/100)
Explanation: The verifier found no relevant entries or material omissions in this empty field.

No claim-level evidence records.


## Field: Situation

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q1_situation_1

- Claim: A long-running support-operations agent starts ignoring its initial rule against restarting production services without a ticket number
- Claim type: fact
- Quotation:
  > A support-operations agent built on the Claude Agent SDK runs for hours per incident. Its initial prompt includes a rule never to restart production services without a ticket number, and late in long runs the agent starts ignoring that rule.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly describes a long-running support agent ignoring its initial ticket-number rule for production service restarts.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q1_situation_2

- Claim: compact_boundary messages appearing shortly before each lapse
- Claim type: fact
- Quotation:
  > Logs show compact_boundary messages shortly before each lapse.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question states that logs show compact_boundary messages shortly before each lapse.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **NEEDS_HUMAN_REVIEW** (score 85/100)
Explanation: 2/3 claims supported; 1 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q1_solution_1

- Claim: Move the rule against restarting production services without a ticket number into the project's CLAUDE.md, loaded through settingSources
- Claim type: fact
- Quotation:
  > Its initial prompt includes a rule never to restart production services without a ticket number
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **85/100**
- Relevance explanation: The question identifies the ticket-number rule, while the correct answer supplies its destination and loading mechanism.
- Composite score: **85**/100
- Final verdict: **NEEDS_HUMAN_REVIEW**
- Final explanation: Exact quotation match; semantic relevance 85/100 requires human review.

### Claim q1_solution_2

- Claim: Move the rule against restarting production services without a ticket number into the project's CLAUDE.md, loaded through settingSources
- Claim type: fact
- Quotation:
  > Move the rule into the project's CLAUDE.md, loaded through settingSources
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly directs moving the rule into CLAUDE.md and loading it through settingSources.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q1_solution_3

- Claim: add summary instructions there telling the compactor what it must preserve
- Claim type: fact
- Quotation:
  > add summary instructions there that tell the compactor what it must preserve
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly calls for summary instructions telling the compactor what to preserve.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 2 claim(s) assessed; material field issue(s): The second recommendation duplicates the persistent-rule placement already covered by the first.
Issues:
- The second recommendation duplicates the persistent-rule placement already covered by the first.

### Claim q1_recommendations_1

- Claim: Move the rule into the project's CLAUDE.md, loaded through settingSources, and add summary instructions there that tell the compactor what it must preserve.
- Claim type: recommendation
- Quotation:
  > Move the rule into the project's CLAUDE.md, loaded through settingSources, and add summary instructions there that tell the compactor what it must preserve
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends moving the rule into CLAUDE.md via settingSources and adding instructions for the compactor.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q1_recommendations_2

- Claim: Place persistent rules in CLAUDE.md, loaded through settingSources, rather than in the initial prompt.
- Claim type: recommendation
- Quotation:
  > The documentation says persistent rules belong in CLAUDE.md, loaded through settingSources, rather than in the initial prompt
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation attributes this persistent-rule placement guidance to the documentation.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Source Links

Deterministic extraction; no semantic score.
Question character range: [0, 1853)

- [Claude Code documentation: How the agent loop works – Automatic compaction](https://code.claude.com/docs/en/agent-sdk/agent-loop#automatic-compaction)
- [Claude Code documentation: How the agent loop works – What consumes context](https://code.claude.com/docs/en/agent-sdk/agent-loop#what-consumes-context)
- [Claude Code documentation: How Claude remembers your project – When to add to CLAUDE.md](https://code.claude.com/docs/en/memory#when-to-add-to-claude-md)

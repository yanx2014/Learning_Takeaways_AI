# Question 12

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 85/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Situation

Verdict: **SUPPORTED** (score 100/100)
Explanation: 1/1 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q12_situation_1

- Claim: A new engineer treats prompt engineering and context engineering as interchangeable in a document review with many tool calls and findings carried between steps.
- Claim type: fact
- Quotation:
  > A new engineer joins a Claude document-review project in which one agent runs dozens of tool calls per review and carries findings forward between steps. The engineer treats prompt engineering and context engineering as interchangeable terms
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly describes the engineer's confusion, the document review, numerous tool calls, and findings carried between steps.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q12_solution_1

- Claim: Prompt engineering shapes task instructions and examples
- Claim type: fact
- Quotation:
  > prompt engineering shapes task instructions and examples
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The claim exactly matches the correct answer's description of prompt engineering.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q12_solution_2

- Claim: context engineering selects and manages relevant instructions, data, and state across the review's turns and tool interactions.
- Claim type: fact
- Quotation:
  > context engineering selects and manages relevant instructions, data, and state across the review's turns and tool interactions
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The claim exactly matches the correct answer's description of context engineering across turns and tool interactions.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: CS Concepts

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q12_concept_1

- Claim: inference
- Claim type: fact
- Quotation:
  > during inference
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly identifies inference as the period during which context is curated and maintained.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q12_concept_2

- Claim: tokens
- Claim type: fact
- Quotation:
  > the best set of tokens
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly describes context engineering as maintaining a useful set of tokens.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q12_concept_3

- Claim: task state
- Claim type: fact
- Quotation:
  > task state
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly includes task state among the elements managed through context engineering.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Agentic Engineering Concepts

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 5 claim(s) assessed; material field issue(s): The field omits task state and the selection, retention, summarization, and removal of context across review steps.
Issues:
- The field omits task state and the selection, retention, summarization, and removal of context across review steps.

### Claim q12_concept_4

- Claim: prompt engineering
- Claim type: fact
- Quotation:
  > prompt engineering
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: Prompt engineering is a central practice contrasted with context engineering in the question and explanation.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q12_concept_5

- Claim: context engineering
- Claim type: fact
- Quotation:
  > context engineering
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: Context engineering is the central practice for managing relevant information and state across review steps.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q12_concept_6

- Claim: tool calls
- Claim type: fact
- Quotation:
  > tool calls
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **90/100**
- Relevance explanation: The question explicitly describes repeated tool calls as part of the review workflow.
- Composite score: **90**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 90/100 meets the support threshold.

### Claim q12_concept_7

- Claim: tool results
- Claim type: fact
- Quotation:
  > tool results
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: The explanation identifies tool results as material managed through context engineering.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

### Claim q12_concept_8

- Claim: retrieved data
- Claim type: fact
- Quotation:
  > retrieved data
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: The explanation identifies retrieved data as material managed through context engineering.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

## Field: Recommendations

Verdict: **SUPPORTED** (score 100/100)
Explanation: 1/1 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q12_recommendation_1

- Claim: Choose what to retrieve, keep, summarize, or drop, aiming for the smallest set of high-signal tokens.
- Claim type: recommendation
- Quotation:
  > The system must also choose what to retrieve, keep, summarize, or drop, aiming for the smallest set of high-signal tokens.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends selecting what to retrieve, retain, summarize, or discard to keep a minimal, high-signal context.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Links

Verdict: **NEEDS_HUMAN_REVIEW** (score 85/100)
Explanation: 2/3 claims supported; 1 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q12_link_1

- Claim: Anthropic Engineering: Effective context engineering for AI agents – Context engineering vs. prompt engineering: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents#context-engineering-vs-prompt-engineering
- Claim type: fact
- Quotation:
  > https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents#context-engineering-vs-prompt-engineering
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The referenced section directly addresses the distinction between context engineering and prompt engineering central to the question.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q12_link_2

- Claim: Anthropic Engineering: Effective context engineering for AI agents – The anatomy of effective context: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents#the-anatomy-of-effective-context
- Claim type: fact
- Quotation:
  > https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents#the-anatomy-of-effective-context
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: The referenced section concerns effective context, directly relevant to selecting instructions, data, and state for an agent.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

### Claim q12_link_3

- Claim: Claude Platform documentation: Prompting best practices – Be clear and direct: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#be-clear-and-direct
- Claim type: fact
- Quotation:
  > https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#be-clear-and-direct
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **85/100**
- Relevance explanation: The referenced prompting guidance is relevant to writing clear task instructions, one side of the distinction.
- Composite score: **85**/100
- Final verdict: **NEEDS_HUMAN_REVIEW**
- Final explanation: Exact quotation match; semantic relevance 85/100 requires human review.

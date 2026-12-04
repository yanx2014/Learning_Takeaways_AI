# Question 47

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 100/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Situation

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q47_situation_1

- Claim: A long-running research agent on Claude Sonnet 5 makes many tool calls
- Claim type: fact
- Quotation:
  > A long-running research agent on Claude Sonnet 5 makes many tool calls.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The claim exactly matches the question’s opening sentence describing the model, agent duration, and many tool calls.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q47_situation_2

- Claim: a developer plans to count tokens after each call and insert remaining-token notes so Claude can pace its work before the context window fills
- Claim type: fact
- Quotation:
  > A developer plans to add a step that counts tokens after each call and inserts a note such as "120,000 tokens remain" into the conversation, so Claude can pace its work before the context window fills.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The claim accurately preserves the developer’s proposed token counting, remaining-capacity notes, and pacing rationale from the question.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q47_solution_1

- Claim: Sonnet 5 already receives its total budget in the system prompt of every request
- Claim type: fact
- Quotation:
  > The API gives Claude its total budget in the system prompt of every request
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly states that the API supplies Claude’s total budget in every request’s system prompt.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q47_solution_2

- Claim: a remaining-capacity update after each tool call from the API
- Claim type: fact
- Quotation:
  > after each tool call, an update on remaining capacity.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly states that the API provides a remaining-capacity update after each tool call.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q47_solution_3

- Claim: the custom note is unnecessary
- Claim type: fact
- Quotation:
  > Sonnet 5 already receives its total budget and a remaining-capacity update after each tool call from the API, so the custom note is unnecessary
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly concludes that the custom note is unnecessary because the API already supplies both context-awareness updates.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: CS Concepts

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q47_cs_1

- Claim: context window
- Claim type: fact
- Quotation:
  > they track their remaining context window throughout a conversation.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly says context-aware models track their remaining context window throughout a conversation.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q47_cs_2

- Claim: system prompt
- Claim type: fact
- Quotation:
  > The API gives Claude its total budget in the system prompt of every request
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly states that the API supplies Claude’s total budget through the system prompt.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q47_cs_3

- Claim: tokens
- Claim type: fact
- Quotation:
  > Removing the custom step also saves the tokens each note would add.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly identifies tokens as the resource added by each unnecessary custom note.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Agentic Engineering Concepts

Verdict: **SUPPORTED** (score 100/100)
Explanation: 4/4 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q47_agentic_1

- Claim: research agent
- Claim type: fact
- Quotation:
  > A long-running research agent on Claude Sonnet 5 makes many tool calls.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly describes a long-running research agent, providing exact support for this concept.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q47_agentic_2

- Claim: tool calls
- Claim type: fact
- Quotation:
  > A long-running research agent on Claude Sonnet 5 makes many tool calls.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly states that the research agent makes many tool calls.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q47_agentic_3

- Claim: context awareness
- Claim type: fact
- Quotation:
  > Claude Sonnet 5, Claude Sonnet 4.6, and some earlier models have context awareness: they track their remaining context window throughout a conversation.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly identifies context awareness and defines it as tracking the remaining context window.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q47_agentic_4

- Claim: task budgets
- Claim type: fact
- Quotation:
  > The documentation notes that some newer models do not receive these tags and can use task budgets instead.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly states that some newer models can use task budgets instead of context-awareness tags.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **SUPPORTED** (score 100/100)
Explanation: 1/1 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q47_recommendation_1

- Claim: Remove the custom counting step to save the tokens each note would add.
- Claim type: recommendation
- Quotation:
  > Removing the custom step also saves the tokens each note would add.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The recommendation precisely preserves the explanation’s guidance that removing custom counting saves the tokens consumed by each inserted note.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Links

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q47_link_1

- Claim: Claude Platform documentation: Context windows – Context awareness — https://platform.claude.com/docs/en/build-with-claude/context-windows#context-awareness
- Claim type: fact
- Quotation:
  > https://platform.claude.com/docs/en/build-with-claude/context-windows#context-awareness
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The quotation exactly matches the URL for the context-awareness documentation link in the audited field.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q47_link_2

- Claim: Claude Platform documentation: Context windows – How it works — https://platform.claude.com/docs/en/build-with-claude/context-windows#how-it-works
- Claim type: fact
- Quotation:
  > https://platform.claude.com/docs/en/build-with-claude/context-windows#how-it-works
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The quotation exactly matches the URL for the how-it-works documentation link in the audited field.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

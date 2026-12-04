# Question 14

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Agentic Engineering Concepts

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 3 claim(s) assessed; material field issue(s): The field omits “XML format indicators,” a documented prompting technique for reinforcing the target output format.
Issues:
- The field omits “XML format indicators,” a documented prompting technique for reinforcing the target output format.

### Claim q14_agentic_engineering_concepts_1

- Claim: system prompt
- Claim type: fact
- Quotation:
  > A product-guide assistant's system prompt is written as nested markdown bullet lists
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question identifies the assistant's system prompt as the source of the formatting issue.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q14_agentic_engineering_concepts_2

- Claim: positive instruction
- Claim type: fact
- Quotation:
  > A positive instruction describes the target output directly
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation identifies a positive instruction as a way to specify the desired output format.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q14_agentic_engineering_concepts_3

- Claim: formatting style of a prompt
- Claim type: fact
- Quotation:
  > the formatting style of a prompt tends to influence the style of the response
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer states that a prompt's formatting style can influence the response style.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: CS Concepts

Verdict: **SUPPORTED** (score 95/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q14_cs_concepts_1

- Claim: markdown
- Claim type: fact
- Quotation:
  > A product-guide assistant's system prompt is written as nested markdown bullet lists
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question identifies markdown as the prompt's formatting and the unwanted response format.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q14_cs_concepts_2

- Claim: XML
- Claim type: fact
- Quotation:
  > XML format indicators, such as asking for prose inside named tags, are another documented way to reinforce the same target.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: The explanation names XML as a format for indicators that reinforce the desired output.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

## Field: Situation

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q14_situation_1

- Claim: A product-guide assistant using a system prompt written as nested markdown bullet lists
- Claim type: fact
- Quotation:
  > A product-guide assistant's system prompt is written as nested markdown bullet lists
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly describes a product-guide assistant whose system prompt uses nested markdown bullet lists.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q14_situation_2

- Claim: still produces asterisks and bullet symbols in plain-text help replies despite an instruction not to use markdown
- Claim type: fact
- Quotation:
  > ends with "Do not use markdown in your answers." Users of the plain-text help widget still see asterisks and bullet symbols in many replies.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question reports asterisks and bullet symbols in plain-text replies despite an instruction against markdown.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q14_solution_1

- Claim: Rewrite the system prompt in plain prose paragraphs
- Claim type: fact
- Quotation:
  > Rewrite the system prompt itself in plain prose paragraphs, as the formatting style of a prompt tends to influence the style of the response
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The first correct answer explicitly recommends rewriting the system prompt in plain prose paragraphs.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q14_solution_2

- Claim: replace the markdown prohibition with a positive instruction requesting smoothly flowing prose paragraphs
- Claim type: fact
- Quotation:
  > Replace the prohibition with a positive instruction, such as asking for smoothly flowing prose paragraphs, so Claude knows what to produce
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The second correct answer explicitly recommends replacing the prohibition with a positive request for smoothly flowing prose paragraphs.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q14_solution_3

- Claim: without changing models
- Claim type: fact
- Quotation:
  > The team wants flowing prose without changing models.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question states that the team wants flowing prose without changing models.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q14_recommendations_1

- Claim: Replace prohibitions with positive instructions that describe the desired output, such as a request for smoothly flowing prose paragraphs.
- Claim type: recommendation
- Quotation:
  > Anthropic's prompting guidance recommends telling Claude what to do instead of what not to do. Its example replaces "Do not use markdown in your response" with a request for smoothly flowing prose paragraphs.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends replacing prohibitions with positive instructions and gives smoothly flowing prose paragraphs as an example.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q14_recommendations_2

- Claim: Rewrite the system prompt in plain prose paragraphs to match the desired response style.
- Claim type: recommendation
- Quotation:
  > Rewrite the system prompt itself in plain prose paragraphs, as the formatting style of a prompt tends to influence the style of the response
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation recommends rewriting the system prompt in plain prose because prompt formatting can influence response style.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q14_recommendations_3

- Claim: Use XML format indicators, such as named tags for prose, to reinforce the target format.
- Claim type: recommendation
- Quotation:
  > XML format indicators, such as asking for prose inside named tags, are another documented way to reinforce the same target.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation presents XML format indicators and named prose tags as another documented way to reinforce the target format.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Source Links

Deterministic extraction; no semantic score.
Question character range: [24431, 27098)

- [Claude Platform documentation: Prompting best practices – Control the format of responses](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#control-the-format-of-responses)
- [Claude Platform documentation: Prompting best practices – Migrating away from prefilled responses](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#migrating-away-from-prefilled-responses)
- [Claude Platform documentation: Prompting best practices – Communication style and verbosity](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#communication-style-and-verbosity)

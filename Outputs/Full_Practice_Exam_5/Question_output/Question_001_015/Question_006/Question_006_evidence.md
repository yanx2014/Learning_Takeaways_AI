# Question 6

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Situation

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 2 claim(s) assessed; material field issue(s): The field states a definite causal relationship, while the question reports the mixed prompt and observed problems without explicitly establishing causation.
Issues:
- The field states a definite causal relationship, while the question reports the mixed prompt and observed problems without explicitly establishing causation.

### Claim q6_situation_1

- Claim: A reply-drafting prompt mixes instructions, example tickets and the actual ticket in plain paragraphs
- Claim type: fact
- Quotation:
  > A reply-drafting prompt mixes instructions, three example tickets with sample replies, and the customer's actual ticket in plain paragraphs.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly describes instructions, example tickets with replies, and the actual ticket mixed in plain paragraphs.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q6_situation_2

- Claim: causing example details to leak into replies and making parsing difficult
- Claim type: fact
- Quotation:
  > Claude sometimes copies names and order numbers from the examples into its reply, and the application's parser struggles to separate the reply from the surrounding commentary.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: The question reports copied example names and order numbers and difficulty separating replies from commentary, though it does not explicitly establish causation.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 5/5 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q6_solution_1

- Claim: Wrap examples in example tags inside an examples tag
- Claim type: fact
- Quotation:
  > Wrap the examples in example tags inside an examples tag
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly calls for example tags nested inside an examples tag.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q6_solution_2

- Claim: place the actual ticket in an input tag
- Claim type: fact
- Quotation:
  > put the actual ticket in its own input tag
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly places the actual ticket in its own input tag.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q6_solution_3

- Claim: instructions in an instructions tag
- Claim type: fact
- Quotation:
  > keep the instructions in a separate instructions tag
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly calls for a separate instructions tag.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q6_solution_4

- Claim: ask Claude to put the reply in a named tag such as reply
- Claim type: fact
- Quotation:
  > Ask Claude to write the reply inside a named tag such as reply
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly asks Claude to put the reply inside a named tag such as reply.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q6_solution_5

- Claim: the parser extracts only that tag's content
- Claim type: fact
- Quotation:
  > have the parser extract only the content of that tag
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly directs the parser to extract only the named tag's content.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: CS Concepts

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q6_cs_1

- Claim: XML tags
- Claim type: fact
- Quotation:
  > Anthropic recommends XML tags when a prompt mixes instructions, context, examples, and variable inputs, because separate tags reduce misinterpretation.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: XML tags structure the prompt's instructions, examples, and input, and provide a named boundary for the reply.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q6_cs_2

- Claim: parser
- Claim type: fact
- Quotation:
  > Asking for the reply inside a tag gives the parser a reliable boundary.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The parser extracts the reply from a named tag, addressing its difficulty separating replies from commentary.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Agentic Engineering Concepts

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 5 claim(s) assessed; material field issue(s): The field omits separating the actual ticket in an input tag and extracting only the reply tag's content for parsing.
Issues:
- The field omits separating the actual ticket in an input tag and extracting only the reply tag's content for parsing.

### Claim q6_agentic_1

- Claim: instructions
- Claim type: fact
- Quotation:
  > Anthropic recommends XML tags when a prompt mixes instructions, context, examples, and variable inputs, because separate tags reduce misinterpretation.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly identifies instructions as a prompt component to separate with XML tags.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q6_agentic_2

- Claim: context
- Claim type: fact
- Quotation:
  > Anthropic recommends XML tags when a prompt mixes instructions, context, examples, and variable inputs, because separate tags reduce misinterpretation.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly identifies context as a prompt component that can be separated with XML tags.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q6_agentic_3

- Claim: examples
- Claim type: fact
- Quotation:
  > Examples should be wrapped in example tags, with several inside an examples tag, so Claude can tell them apart from instructions.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends wrapping examples in individual example tags inside an examples tag.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q6_agentic_4

- Claim: variable inputs
- Claim type: fact
- Quotation:
  > Anthropic recommends XML tags when a prompt mixes instructions, context, examples, and variable inputs, because separate tags reduce misinterpretation.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly identifies variable inputs as a prompt component to separate with XML tags.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q6_agentic_5

- Claim: XML format indicators
- Claim type: fact
- Quotation:
  > Anthropic also suggests XML format indicators to steer output, such as asking Claude to write a section inside a named tag.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends XML format indicators to guide output into a named tag.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **SUPPORTED** (score 100/100)
Explanation: 6/6 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q6_rec_1

- Claim: Use XML tags to separate instructions, context, examples, and variable inputs.
- Claim type: recommendation
- Quotation:
  > Anthropic recommends XML tags when a prompt mixes instructions, context, examples, and variable inputs, because separate tags reduce misinterpretation.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly attributes using separate XML tags for mixed prompt components to Anthropic.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q6_rec_2

- Claim: Wrap examples in example tags inside an examples tag.
- Claim type: recommendation
- Quotation:
  > Examples should be wrapped in example tags, with several inside an examples tag, so Claude can tell them apart from instructions.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends nesting example tags inside an examples tag.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q6_rec_3

- Claim: Put the actual ticket in its own input tag.
- Claim type: recommendation
- Quotation:
  > put the actual ticket in its own input tag
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends placing the actual ticket in its own input tag.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q6_rec_4

- Claim: Keep instructions in a separate instructions tag.
- Claim type: recommendation
- Quotation:
  > keep the instructions in a separate instructions tag
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends keeping instructions in a separate instructions tag.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q6_rec_5

- Claim: Ask Claude to write the reply inside a named tag such as reply.
- Claim type: recommendation
- Quotation:
  > Ask Claude to write the reply inside a named tag such as reply
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation recommends a named reply tag and attributes named output tags generally to Anthropic.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q6_rec_6

- Claim: Have the parser extract only the content of the reply tag.
- Claim type: recommendation
- Quotation:
  > have the parser extract only the content of that tag
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly says the application should extract only the reply tag's content.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Links

Verdict: **SUPPORTED** (score 95/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q6_link_1

- Claim: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#structure-prompts-with-xml-tags
- Claim type: fact
- Quotation:
  > https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#structure-prompts-with-xml-tags
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The supplied reference exactly matches the link and its XML-tag topic directly addresses separating instructions, examples, and input.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q6_link_2

- Claim: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#use-examples-effectively
- Claim type: fact
- Quotation:
  > https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#use-examples-effectively
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: The supplied reference exactly matches the link and its examples topic directly relates to organizing sample tickets and replies.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

### Claim q6_link_3

- Claim: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#control-the-format-of-responses
- Claim type: fact
- Quotation:
  > https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#control-the-format-of-responses
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The supplied reference exactly matches the link and its response-format topic directly relates to tagging output for parsing.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

# Question 10

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Agentic Engineering Concepts

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 3 claim(s) assessed; material field issue(s): The field omits distinct, action-oriented tool names and parameter descriptions, which the source identifies as ways to improve tool choice and required arguments. The field omits input examples for format-sensitive tool inputs.
Issues:
- The field omits distinct, action-oriented tool names and parameter descriptions, which the source identifies as ways to improve tool choice and required arguments.
- The field omits input examples for format-sensitive tool inputs.

### Claim q10_agentic_engineering_concepts_1

- Claim: tool selection
- Claim type: fact
- Quotation:
  > Which change most directly improves tool selection?
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly asks how to improve the assistant's tool selection.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q10_agentic_engineering_concepts_2

- Claim: tool descriptions
- Claim type: fact
- Quotation:
  > Anthropic calls detailed tool descriptions by far the most important factor in tool performance.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation identifies detailed tool descriptions as central to helping the model use tools effectively.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q10_agentic_engineering_concepts_3

- Claim: tool performance
- Claim type: fact
- Quotation:
  > Anthropic calls detailed tool descriptions by far the most important factor in tool performance.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **90/100**
- Relevance explanation: The explanation explicitly links tool performance to the quality of descriptions provided to the model.
- Composite score: **90**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 90/100 meets the support threshold.

## Field: CS Concepts

Verdict: **SUPPORTED** (score 100/100)
Explanation: The verifier found no relevant entries or material omissions in this empty field.

No claim-level evidence records.


## Field: Situation

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q10_situation_1

- Claim: A travel assistant with ambiguously named and described flight and booking tools
- Claim type: fact
- Quotation:
  > A travel assistant has two tools named lookup and lookup2, and both descriptions read "Finds information." One searches flights by route and date; the other retrieves a booking by confirmation code.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question describes two ambiguously named tools with identical vague descriptions for flight searches and booking retrieval.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q10_situation_2

- Claim: often calls the wrong tool or omits required arguments
- Claim type: fact
- Quotation:
  > Claude often calls the wrong tool or leaves out required arguments.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly states that Claude often chooses the wrong tool or omits required arguments.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q10_solution_1

- Claim: Rename the tools to search_flights and get_booking
- Claim type: fact
- Quotation:
  > Rename the tools to search_flights and get_booking
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly recommends renaming the tools search_flights and get_booking to distinguish their functions.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q10_solution_2

- Claim: write descriptions of several sentences stating what each returns, when to use it, and what each parameter means
- Claim type: fact
- Quotation:
  > write descriptions of several sentences stating what each returns, when to use it, and what each parameter means
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly recommends descriptions covering each tool's return value, appropriate use, and parameter meanings.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **SUPPORTED** (score 100/100)
Explanation: 4/4 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q10_recommendations_1

- Claim: Rename the tools to search_flights and get_booking, and write descriptions of several sentences stating what each returns, when to use it, and what each parameter means.
- Claim type: recommendation
- Quotation:
  > Rename the tools to search_flights and get_booking, and write descriptions of several sentences stating what each returns, when to use it, and what each parameter means
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation directly recommends these names and several-sentence descriptions covering returns, usage, and parameters.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q10_recommendations_2

- Claim: Describe when not to use each tool.
- Claim type: recommendation
- Quotation:
  > A good description says what the tool does, when to use it and when not to, and what each parameter means.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends stating when not to use a tool.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q10_recommendations_3

- Claim: Use distinct, action-oriented tool names.
- Claim type: recommendation
- Quotation:
  > Distinct, action-oriented names reinforce the same distinction at a glance, so search_flights and get_booking cannot be confused the way lookup and lookup2 are.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation identifies distinct, action-oriented names as reinforcing the distinction between tools.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q10_recommendations_4

- Claim: Provide input examples for tools with format-sensitive inputs such as dates.
- Claim type: recommendation
- Quotation:
  > For a tool with format-sensitive inputs such as dates, input examples can help further.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation suggests input examples for format-sensitive inputs such as dates.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Source Links

Deterministic extraction; no semantic score.
Question character range: [17106, 19039)

- [Claude Platform documentation: Define tools – Best practices for tool definitions](https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools#best-practices-for-tool-definitions)
- [Claude Platform documentation: Troubleshooting tool use – Claude calls the wrong tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/troubleshooting-tool-use#claude-calls-the-wrong-tool)
- [Claude Platform documentation: Claude API errors – Forced tool use not supported](https://platform.claude.com/docs/en/api/errors#forced-tool-use-not-supported)

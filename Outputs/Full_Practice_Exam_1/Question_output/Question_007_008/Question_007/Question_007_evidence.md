# Question 7

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 78/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Situation

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q7_situation_answers

- Claim: A contract-analysis service produces weaker-than-expected answers
- Claim type: fact
- Quotation:
  > Answers are weaker than expected
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The field directly restates the question’s statement that the service’s answers are weaker than expected.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q7_situation_references

- Claim: page references are often off by several pages for documents with roman-numeral front matter
- Claim type: fact
- Quotation:
  > page references are often off by several pages for documents with roman-numeral front matter
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The field exactly matches the question’s description of page references being off for documents with roman-numeral front matter.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q7_solution_order

- Claim: Place each PDF before the instructions and questions in the request content
- Claim type: fact
- Quotation:
  > Place each PDF before the instructions and questions in the request content, as Anthropic recommends putting documents ahead of the text
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly instructs placing each PDF before the instructions and questions, exactly supporting the claim.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q7_solution_pages

- Claim: refer to pages by their logical page numbers as a PDF viewer shows them, rather than by the numbers printed in each document's footer
- Claim type: fact
- Quotation:
  > Refer to pages by their logical page numbers as a PDF viewer shows them, rather than by the numbers printed in each document's footer
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer states this page-reference guidance verbatim, fully supporting the claim.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: CS Concepts

Verdict: **NEEDS_HUMAN_REVIEW** (score 85/100)
Explanation: 3 claim(s) assessed; material field issue(s): The field omits document-first prompt ordering, one of the question’s two correct changes and a central concept in the explanation. Prompt caching is supported by the explanation but is ancillary, not one of the two requested improvements.
Issues:
- The field omits document-first prompt ordering, one of the question’s two correct changes and a central concept in the explanation.
- Prompt caching is supported by the explanation but is ancillary, not one of the two requested improvements.

### Claim q7_cs_logical_pages

- Claim: logical page numbers
- Claim type: fact
- Quotation:
  > The same list says to use logical page numbers, as a PDF viewer shows them, in prompts.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends logical page numbers shown by the PDF viewer instead of printed footer numbers.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q7_cs_front_matter

- Claim: roman-numeral front matter
- Claim type: fact
- Quotation:
  > Printed footer numbers diverge from logical page numbers in documents with roman-numeral front matter, which explains references that are off by several pages.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly identifies roman-numeral front matter as causing divergence between footer and logical page numbers.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q7_cs_prompt_caching

- Claim: prompt caching
- Claim type: fact
- Quotation:
  > Prompt caching also helps when the same PDF is analyzed repeatedly.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **85/100**
- Relevance explanation: The explanation explicitly mentions prompt caching for repeated PDF analysis, though it is ancillary to the two requested changes.
- Composite score: **85**/100
- Final verdict: **NEEDS_HUMAN_REVIEW**
- Final explanation: Exact quotation match; semantic relevance 85/100 requires human review.

## Field: Agentic Engineering Concepts

Verdict: **NEEDS_HUMAN_REVIEW** (score 78/100)
Explanation: 2 claim(s) assessed; material field issue(s): The two field values substantially duplicate one concept: “long-context advice” is an abstract label for “documents first, then the request.” “long-context advice” is vague and omits the specific actionable ordering recommendation.
Issues:
- The two field values substantially duplicate one concept: “long-context advice” is an abstract label for “documents first, then the request.”
- “long-context advice” is vague and omits the specific actionable ordering recommendation.

### Claim q7_agentic_long_context

- Claim: long-context advice
- Claim type: fact
- Quotation:
  > Putting the document ahead of the long instruction block and questions follows the same pattern as Anthropic's long-context advice: documents first, then the request.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **78/100**
- Relevance explanation: The explanation explicitly attributes the document-first ordering pattern to Anthropic’s long-context advice, though the claim label is vague.
- Composite score: **78**/100
- Final verdict: **NEEDS_HUMAN_REVIEW**
- Final explanation: Exact quotation match; semantic relevance 78/100 requires human review.

### Claim q7_agentic_documents_first

- Claim: documents first, then the request
- Claim type: fact
- Quotation:
  > Putting the document ahead of the long instruction block and questions follows the same pattern as Anthropic's long-context advice: documents first, then the request.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation directly states “documents first, then the request” as the recommended ordering pattern.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q7_recommendation_order

- Claim: Place PDFs before text in your requests.
- Claim type: recommendation
- Quotation:
  > Anthropic's PDF guidance lists best practices for better results, and the first is to place PDFs before text in your requests.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends placing each PDF before the instruction and question text in the request.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q7_recommendation_pages

- Claim: Use logical page numbers, as a PDF viewer shows them, in prompts.
- Claim type: recommendation
- Quotation:
  > The same list says to use logical page numbers, as a PDF viewer shows them, in prompts.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends using logical page numbers shown by the PDF viewer instead of printed footer numbers.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Links

Verdict: **SUPPORTED** (score 100/100)
Explanation: 1/1 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q7_link_improve_performance

- Claim: Claude Platform documentation: PDF support – Improve performance — https://platform.claude.com/docs/en/build-with-claude/pdf-support#improve-performance
- Claim type: fact
- Quotation:
  > https://platform.claude.com/docs/en/build-with-claude/pdf-support#improve-performance
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The linked Improve performance section directly supports both recommended changes: placing PDFs before text and using logical PDF page numbers.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

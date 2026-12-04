# Question 15

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 85/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Situation

Verdict: **SUPPORTED** (score 100/100)
Explanation: 1/1 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q15_situation_1

- Claim: A travel company's support assistant drifts to English when customers paste English booking confirmations or switch languages mid-chat, despite the app knowing their chosen language.
- Claim type: fact
- Quotation:
  > Claude usually replies in the customer's language, but replies drift to English when customers paste English booking confirmations or switch languages mid-chat. The app already knows each customer's chosen language.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The claim accurately restates the question’s language drift triggers and the app’s knowledge of each customer’s chosen language.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 1/1 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q15_solution_1

- Claim: State the chosen language explicitly in the system prompt, interpolating the customer's selection instead of relying on Claude to infer it.
- Claim type: fact
- Quotation:
  > State the chosen language explicitly in the system prompt, interpolating the customer's selection, instead of relying on Claude to infer it
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The claim matches the supplied correct answer and directly addresses language drift by explicitly specifying the customer's selected language in the system prompt.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: CS Concepts

Verdict: **SUPPORTED** (score 95/100)
Explanation: 1/1 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q15_cs_1

- Claim: inference
- Claim type: fact
- Quotation:
  > rather than rely on inference from the user's message
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: Inference is central to the explanation: the assistant infers language from conversation, while the recommended solution explicitly supplies the selected language.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

## Field: Agentic Engineering Concepts

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 2 claim(s) assessed; material field issue(s): The field omits runtime interpolation of the customer's selected language into the system prompt.
Issues:
- The field omits runtime interpolation of the customer's selected language into the system prompt.

### Claim q15_agentic_1

- Claim: system prompt
- Claim type: fact
- Quotation:
  > The most reliable place is the system prompt
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation identifies the system prompt as the most reliable place to specify the chosen language.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q15_agentic_2

- Claim: response language
- Claim type: fact
- Quotation:
  > Claude infers the response language from the conversation
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation discusses response language and recommends explicitly specifying the customer's choice rather than relying on inference.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q15_recommendation_1

- Claim: State the target language explicitly in production applications.
- Claim type: recommendation
- Quotation:
  > Anthropic's multilingual guidance says production applications should state the target language explicitly.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly attributes this production guidance to Anthropic’s multilingual guidance.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q15_recommendation_2

- Claim: Interpolate the user's runtime language choice into the system prompt rather than relying on inference from the user's message.
- Claim type: recommendation
- Quotation:
  > When users choose a language at runtime, the guidance is to interpolate that choice into the system prompt rather than rely on inference from the user's message
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation directly recommends interpolating the runtime language choice into the system prompt instead of inferring it from the message.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Links

Verdict: **NEEDS_HUMAN_REVIEW** (score 85/100)
Explanation: 2 claim(s) assessed; material field issue(s): The field omits the multilingual support overview link included in the question extraction.
Issues:
- The field omits the multilingual support overview link included in the question extraction.

### Claim q15_link_1

- Claim: Claude Platform documentation: Multilingual support – Set the response language: https://platform.claude.com/docs/en/build-with-claude/multilingual-support#set-the-response-language
- Claim type: fact
- Quotation:
  > https://platform.claude.com/docs/en/build-with-claude/multilingual-support#set-the-response-language
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The referenced response-language section directly relates to explicitly setting the customer's selected language.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q15_link_2

- Claim: Claude Platform documentation: Multilingual support – Best practices: https://platform.claude.com/docs/en/build-with-claude/multilingual-support#best-practices
- Claim type: fact
- Quotation:
  > https://platform.claude.com/docs/en/build-with-claude/multilingual-support#best-practices
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **85/100**
- Relevance explanation: The referenced multilingual best-practices section is relevant to configuring consistent language behavior.
- Composite score: **85**/100
- Final verdict: **NEEDS_HUMAN_REVIEW**
- Final explanation: Exact quotation match; semantic relevance 85/100 requires human review.

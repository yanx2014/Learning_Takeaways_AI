# Question 36

## Evidence Audit

Overall verdict: **FAIL** (score 25/100)
Verification status: **FAIL** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Agentic Engineering Concepts

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 4 claim(s) assessed; material field issue(s): The field omits the separation of user-submitted case text from trusted instructions using labeled tags, which tells Claude to treat the content as data. The field omits routing cases that fail checks to a caseworker instead of triggering a payment.
Issues:
- The field omits the separation of user-submitted case text from trusted instructions using labeled tags, which tells Claude to treat the content as data.
- The field omits routing cases that fail checks to a caseworker instead of triggering a payment.

### Claim q36_agentic_engineering_concepts_1

- Claim: untrusted input
- Claim type: fact
- Quotation:
  > User-submitted text is untrusted input, even from authenticated users, because it can contain instructions meant to steer the model.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation identifies user-submitted text as untrusted input because it may contain instructions that steer the model.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q36_agentic_engineering_concepts_2

- Claim: trusted instructions
- Claim type: fact
- Quotation:
  > Validating fields and separating the case text from trusted instructions reduces that risk.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation identifies trusted instructions as requiring separation from user-submitted case text.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q36_agentic_engineering_concepts_3

- Claim: instructions meant to steer the model
- Claim type: fact
- Quotation:
  > User-submitted text is untrusted input, even from authenticated users, because it can contain instructions meant to steer the model.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation identifies instructions meant to steer the model as a risk in user-submitted text.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q36_agentic_engineering_concepts_4

- Claim: Deterministic validation between Claude and the workflow
- Claim type: fact
- Quotation:
  > Deterministic validation between Claude and the workflow means a manipulated or mistaken recommendation cannot start a payment on its own.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly places deterministic validation between Claude and the workflow to prevent unchecked recommendations from starting payments.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: CS Concepts

Verdict: **UNSUPPORTED** (score 25/100)
Explanation: At least one claim is unsupported by its declared evidence.
Issues:
- “labeled tags” describes separating user content from trusted instructions for Claude in this question, so it belongs with agentic engineering rather than CS concepts.

### Claim q36_cs_concepts_1

- Claim: structured recommendation
- Claim type: fact
- Quotation:
  > asks Claude for a structured recommendation
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **80/100**
- Relevance explanation: The structured recommendation is an output data structure checked before the payment workflow.
- Composite score: **80**/100
- Final verdict: **NEEDS_HUMAN_REVIEW**
- Final explanation: Exact quotation match; semantic relevance 80/100 requires human review.

### Claim q36_cs_concepts_2

- Claim: schema
- Claim type: fact
- Quotation:
  > Validate the structured recommendation against its schema
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: The schema defines the expected structure against which the recommendation is validated.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

### Claim q36_cs_concepts_3

- Claim: field validation
- Claim type: fact
- Quotation:
  > Basic field validation also catches malformed input before any tokens are spent.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: Field validation checks form input for malformed values before processing.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

### Claim q36_cs_concepts_4

- Claim: sanitize incoming form fields
- Claim type: fact
- Quotation:
  > Validate and sanitize incoming form fields
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: Sanitizing incoming form fields is a general input-handling technique explicitly prescribed by the answer.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

### Claim q36_cs_concepts_5

- Claim: labeled tags
- Claim type: fact
- Quotation:
  > for example inside labeled tags
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **25/100**
- Relevance explanation: The tags specifically signal to Claude that user content is data rather than trusted instructions.
- Composite score: **25**/100
- Final verdict: **UNSUPPORTED**
- Final explanation: Exact text match alone is insufficient; semantic relevance 25/100 is below threshold.

### Claim q36_cs_concepts_6

- Claim: Schema validation
- Claim type: fact
- Quotation:
  > Schema validation confirms the structure
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: Schema validation checks whether the recommendation has the required structure.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

### Claim q36_cs_concepts_7

- Claim: benefit-rule checks
- Claim type: fact
- Quotation:
  > benefit-rule checks confirm that the outcome is allowed
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **90/100**
- Relevance explanation: Benefit-rule checks validate whether the proposed outcome is allowed before payment.
- Composite score: **90**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 90/100 meets the support threshold.

## Field: Situation

Verdict: **SUPPORTED** (score 95/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q36_situation_1

- Claim: A benefits application sends user-entered case details to Claude for recommendations that can automatically trigger payments
- Claim type: fact
- Quotation:
  > A benefits application accepts case details that users type into a web form and asks Claude for a structured recommendation. Some recommendations automatically start a payment workflow.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question states that users enter case details for Claude recommendations, some of which automatically start a payment workflow.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q36_situation_2

- Claim: exposing both the model input and the payment workflow to risk
- Claim type: inference
- Quotation:
  > The developer must protect both the model input and the business process.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: The stated need to protect the model input and business process supports the inference that both face risk.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 95/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q36_solution_1

- Claim: Validate and sanitize incoming form fields
- Claim type: fact
- Quotation:
  > Validate and sanitize incoming form fields, and keep user-submitted case text clearly separated from trusted instructions, for example inside labeled tags
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly calls for validating and sanitizing incoming form fields.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q36_solution_2

- Claim: keep user-submitted case text separate from trusted instructions using labeled tags
- Claim type: fact
- Quotation:
  > Validate and sanitize incoming form fields, and keep user-submitted case text clearly separated from trusted instructions, for example inside labeled tags
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: The answer supports separating case text from trusted instructions and offers labeled tags as an example.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

### Claim q36_solution_3

- Claim: validate the structured recommendation against its schema and applicable benefit rules before it triggers the payment workflow
- Claim type: fact
- Quotation:
  > Validate the structured recommendation against its schema and the applicable benefit rules before anything triggers the payment workflow
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly requires schema and benefit-rule validation before the payment workflow is triggered.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **NEEDS_HUMAN_REVIEW** (score 85/100)
Explanation: 3 claim(s) assessed; material field issue(s): The third recommendation presents caseworker routing as mandatory, while the explanation describes it as an optional route for failed checks.
Issues:
- The third recommendation presents caseworker routing as mandatory, while the explanation describes it as an optional route for failed checks.

### Claim q36_recommendations_1

- Claim: Validate and sanitize incoming form fields, and keep user-submitted case text clearly separated from trusted instructions, for example inside labeled tags
- Claim type: recommendation
- Quotation:
  > Validate and sanitize incoming form fields, and keep user-submitted case text clearly separated from trusted instructions, for example inside labeled tags
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends validating and sanitizing fields and separating submitted text from trusted instructions using labeled tags.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q36_recommendations_2

- Claim: Validate the structured recommendation against its schema and the applicable benefit rules before anything triggers the payment workflow
- Claim type: recommendation
- Quotation:
  > Validate the structured recommendation against its schema and the applicable benefit rules before anything triggers the payment workflow
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly requires schema and benefit-rule validation before a recommendation triggers the payment workflow.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q36_recommendations_3

- Claim: Route cases that fail checks to a caseworker instead of triggering a payment.
- Claim type: recommendation
- Quotation:
  > Failed checks can route the case to a caseworker instead of triggering a payment.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **85/100**
- Relevance explanation: The explanation presents caseworker routing as a possible response to failed checks, rather than a required control.
- Composite score: **85**/100
- Final verdict: **NEEDS_HUMAN_REVIEW**
- Final explanation: Exact quotation match; semantic relevance 85/100 requires human review.

## Source Links

Deterministic extraction; no semantic score.
Question character range: [69927, 72343)

- [Claude Platform documentation: Mitigate jailbreaks and prompt injections – Jailbreaks and direct prompt injection](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks#jailbreaks-and-direct-prompt-injection)
- [Claude Platform documentation: Structured outputs – Invalid outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#invalid-outputs)
- [Claude Code documentation: Securely deploying AI agents – Least privilege](https://code.claude.com/docs/en/agent-sdk/secure-deployment#least-privilege)

# Question 17

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Agentic Engineering Concepts

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 3 claim(s) assessed; material field issue(s): The request's system field is omitted; it is the explicit mechanism for providing project instructions to the API.
Issues:
- The request's system field is omitted; it is the explicit mechanism for providing project instructions to the API.

### Claim q17_agentic_engineering_concepts_1

- Claim: project instructions
- Claim type: fact
- Quotation:
  > project instructions define tone, required sections, and refusal rules
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: Project instructions provide the workflow's tone, required sections, and refusal rules.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q17_agentic_engineering_concepts_2

- Claim: system prompt
- Claim type: fact
- Quotation:
  > The system prompt is the documented place for persistent, operator-level instructions such as tone and required sections.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The system prompt supplies operator guidance to the model in the API workflow.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q17_agentic_engineering_concepts_3

- Claim: persistent, operator-level instructions
- Claim type: fact
- Quotation:
  > The system prompt is the documented place for persistent, operator-level instructions such as tone and required sections.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: These instructions specify ongoing operator guidance for the model's behavior.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

## Field: CS Concepts

Verdict: **SUPPORTED** (score 95/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q17_cs_concepts_1

- Claim: test the API output against the same set of contract review cases used before
- Claim type: fact
- Quotation:
  > test the API output against the same set of contract review cases used before
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly calls for testing API output against the same contract review cases, a general software testing technique.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q17_cs_concepts_2

- Claim: Versioning the system prompt with the code
- Claim type: fact
- Quotation:
  > Versioning the system prompt with the code also keeps the two environments from drifting apart again.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: The explanation explicitly recommends versioning the system prompt with the code to prevent the two environments from drifting apart.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

## Field: Situation

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q17_situation_1

- Claim: After a contract-review workflow moved from a claude.ai project to a backend Messages API call
- Claim type: fact
- Quotation:
  > A team built a contract-review workflow in a claude.ai project, where project instructions define tone, required sections, and refusal rules. It then moved the same user prompt into a backend Messages API call
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly describes moving the contract-review workflow's user prompt from a claude.ai project into a backend Messages API call.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q17_situation_2

- Claim: the API output no longer followed the project's tone, required sections, and refusal rules
- Claim type: fact
- Quotation:
  > project instructions define tone, required sections, and refusal rules. It then moved the same user prompt into a backend Messages API call, and the API output no longer follows those rules.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question states that the API output no longer follows the project instructions governing tone, required sections, and refusal rules.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q17_solution_1

- Claim: Send the project's instructions in the request's system field
- Claim type: fact
- Quotation:
  > Send the project's instructions in the request's system field
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly directs the developer to send the project's instructions in the request's system field.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q17_solution_2

- Claim: test the API output against the same set of contract review cases used before
- Claim type: fact
- Quotation:
  > test the API output against the same set of contract review cases used before
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly calls for testing API output against the same contract review cases used before.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q17_recommendations_1

- Claim: Send the project's instructions in the request's system field, then test the API output against the same set of contract review cases used before
- Claim type: recommendation
- Quotation:
  > Send the project's instructions in the request's system field, then test the API output against the same set of contract review cases used before
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends sending the project instructions in the system field and testing against the same contract review cases.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q17_recommendations_2

- Claim: Version the system prompt with the code to keep the two environments from drifting apart.
- Claim type: recommendation
- Quotation:
  > Versioning the system prompt with the code also keeps the two environments from drifting apart again.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation recommends versioning the system prompt with the code to prevent the two environments from drifting apart.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Source Links

Deterministic extraction; no semantic score.
Question character range: [31178, 33106)

- [Claude Platform documentation: Using the Messages API – Basic request and response](https://platform.claude.com/docs/en/build-with-claude/working-with-messages#basic-request-and-response)
- [Claude Platform documentation: Prompting best practices – Give Claude a role](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#give-claude-a-role)
- [Claude Platform documentation: Prompting best practices – Be clear and direct](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#be-clear-and-direct)

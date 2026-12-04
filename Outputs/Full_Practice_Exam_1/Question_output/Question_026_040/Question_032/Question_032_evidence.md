# Question 32

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 85/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Situation

Verdict: **SUPPORTED** (score 98/100)
Explanation: 4/4 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q32_situation_1

- Claim: A support classifier maps customer messages to eight opaque internal label codes
- Claim type: fact
- Quotation:
  > A support classifier maps customer messages to eight internal labels such as L-ESC-2 and L-RTN-B.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **98/100**
- Relevance explanation: The quotation directly supports eight internal coded labels; describing examples like L-ESC-2 as opaque is faithful to the stated lack of meaning.
- Composite score: **98**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 98/100 meets the support threshold.

### Claim q32_situation_2

- Claim: common requests classify well
- Claim type: fact
- Quotation:
  > Common requests go well
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The quotation explicitly states that common requests go well, directly supporting the claim.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q32_situation_3

- Claim: rare categories are often confused
- Claim type: fact
- Quotation:
  > rare categories are often confused
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The quotation exactly states that rare categories are often confused.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q32_situation_4

- Claim: the codes do not convey what each label means
- Claim type: fact
- Quotation:
  > the codes give Claude no hint of what each label means.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The quotation explicitly says the codes provide no hint of each label's meaning, directly supporting the claim.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q32_solution_1

- Claim: Define each label in the prompt with what it covers
- Claim type: fact
- Quotation:
  > Define each label in the prompt with what it covers
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The quotation exactly matches the claim and directly states that each label should be defined by its coverage.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q32_solution_2

- Claim: how to tell it apart from similar labels
- Claim type: fact
- Quotation:
  > how to tell it apart from similar labels
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The quotation exactly matches the claim and directly requires distinguishing each label from similar labels.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q32_solution_3

- Claim: explain how the labels are used downstream
- Claim type: fact
- Quotation:
  > explain how the labels are used downstream
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The quotation exactly matches the claim and directly requires explaining the labels’ downstream use.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: CS Concepts

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q32_cs_1

- Claim: support classifier
- Claim type: fact
- Quotation:
  > A support classifier maps customer messages to eight internal labels
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly describes a support classifier that maps customer messages to internal labels.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q32_cs_2

- Claim: internal labels
- Claim type: fact
- Quotation:
  > eight internal labels such as L-ESC-2 and L-RTN-B
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly identifies eight internal labels and provides two example codes.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q32_cs_3

- Claim: rare categories
- Claim type: fact
- Quotation:
  > rare categories are often confused
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly states that rare categories are often confused.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Agentic Engineering Concepts

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q32_agentic_1

- Claim: prompt
- Claim type: fact
- Quotation:
  > The prompt lists only the codes and says to classify accurately.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly identifies the prompt’s inadequate label-code-only instructions as the source of classification confusion.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q32_agentic_2

- Claim: context
- Claim type: fact
- Quotation:
  > Anthropic advises treating Claude like a brilliant new employee who lacks context on the team's norms
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly emphasizes supplying task, label, distinction, and downstream-use context to improve classification.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q32_agentic_3

- Claim: examples
- Claim type: fact
- Quotation:
  > Examples can follow later if definitions alone do not resolve the confusion.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly states that examples may be added later if definitions do not resolve confusion.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **SUPPORTED** (score 100/100)
Explanation: 4/4 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q32_recommendation_1

- Claim: Explain the task as precisely as possible and provide context on the team's norms.
- Claim type: recommendation
- Quotation:
  > Anthropic advises treating Claude like a brilliant new employee who lacks context on the team's norms: the more precisely the task is explained, the better the result.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly attributes precise task description and team-norm context to Anthropic’s advice.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q32_recommendation_2

- Claim: Define each label, including how it differs from similar labels.
- Claim type: recommendation
- Quotation:
  > Defining each label, including how it differs from similar ones, gives Claude the information it is missing.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation directly recommends defining every label and distinguishing it from similar labels.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q32_recommendation_3

- Claim: Explain why the labels matter downstream.
- Claim type: recommendation
- Quotation:
  > Explaining why the labels matter downstream helps Claude generalize to unfamiliar phrasings.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation and correct answer explicitly recommend explaining the labels’ downstream use.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q32_recommendation_4

- Claim: Add examples later if definitions alone do not resolve the confusion.
- Claim type: recommendation
- Quotation:
  > Examples can follow later if definitions alone do not resolve the confusion.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly says examples can follow if definitions alone do not resolve confusion.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Links

Verdict: **NEEDS_HUMAN_REVIEW** (score 85/100)
Explanation: 2/3 claims supported; 1 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q32_link_1

- Claim: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#be-clear-and-direct
- Claim type: fact
- Quotation:
  > Claude Platform documentation: Prompting best practices – Be clear and direct
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The linked section on clear, direct prompting directly supports defining opaque label codes and distinguishing similar categories.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q32_link_2

- Claim: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#add-context-to-improve-performance
- Claim type: fact
- Quotation:
  > Claude Platform documentation: Prompting best practices – Add context to improve performance
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The linked context section directly supports explaining label meanings and downstream usage so Claude can classify unfamiliar requests.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q32_link_3

- Claim: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#use-examples-effectively
- Claim type: fact
- Quotation:
  > Claude Platform documentation: Prompting best practices – Use examples effectively
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **85/100**
- Relevance explanation: The examples section supports the stated follow-up strategy, though examples are secondary to the recommended first change of adding definitions and context.
- Composite score: **85**/100
- Final verdict: **NEEDS_HUMAN_REVIEW**
- Final explanation: Exact quotation match; semantic relevance 85/100 requires human review.

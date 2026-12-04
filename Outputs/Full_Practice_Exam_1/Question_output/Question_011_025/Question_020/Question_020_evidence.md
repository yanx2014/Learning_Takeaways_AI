# Question 20

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 96/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Situation

Verdict: **SUPPORTED** (score 96/100)
Explanation: 4/4 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q20_situation_1

- Claim: A support platform must reduce model spend
- Claim type: fact
- Quotation:
  > Finance wants lower model spend
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **98/100**
- Relevance explanation: The source explicitly states finance wants lower model spend, directly supporting the platform’s cost-reduction requirement.
- Composite score: **98**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 98/100 meets the support threshold.

### Claim q20_situation_2

- Claim: across 400,000 daily routine ticket classifications
- Claim type: fact
- Quotation:
  > about 400,000 routine ticket classifications a day
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The source directly states approximately 400,000 routine ticket classifications per day.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q20_situation_3

- Claim: while preserving careful multi-step reasoning for a few hundred policy appeals
- Claim type: fact
- Quotation:
  > a few hundred policy appeals that need careful multi-step reasoning
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The source directly states that a few hundred policy appeals require careful multi-step reasoning.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q20_situation_4

- Claim: ahead of a new model generation next quarter.
- Claim type: fact
- Quotation:
  > A new model generation is due next quarter.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **96/100**
- Relevance explanation: The source explicitly says a new model generation is due next quarter; “ahead of” reasonably frames the resulting timing constraint.
- Composite score: **96**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 96/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q20_solution_1

- Claim: Evaluate candidate tiers separately on representative ticket and appeal sets
- Claim type: fact
- Quotation:
  > Evaluate candidate tiers separately on representative ticket and appeal sets
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The claim exactly matches the first prescribed action in the correct answer and is reinforced by the explanation.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q20_solution_2

- Claim: route each family to the cheapest tier that meets its bar
- Claim type: fact
- Quotation:
  > route each family to the cheapest tier that meets its bar
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The claim exactly matches the correct answer’s cost-aware routing strategy while preserving each task family’s required performance bar.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q20_solution_3

- Claim: re-run both evaluations before a model change.
- Claim type: fact
- Quotation:
  > re-run both evaluations before a model change
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The claim exactly matches the correct answer’s requirement to repeat both evaluations before adopting a model change.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: CS Concepts

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q20_cs_1

- Claim: ticket classifications
- Claim type: fact
- Quotation:
  > routine ticket classifications
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly describes routine ticket classifications as one of the two task families.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q20_cs_2

- Claim: multi-step reasoning
- Claim type: fact
- Quotation:
  > multi-step reasoning
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly states that policy appeals require careful multi-step reasoning.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q20_cs_3

- Claim: behavior changes
- Claim type: fact
- Quotation:
  > behavior changes
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly identifies behavior changes as a risk that reevaluation before model adoption should catch.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Agentic Engineering Concepts

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q20_agentic_1

- Claim: candidate tiers
- Claim type: fact
- Quotation:
  > candidate tiers
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends evaluating candidate tiers separately for the two task families.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q20_agentic_2

- Claim: use-case-specific evaluation set
- Claim type: fact
- Quotation:
  > use-case-specific evaluation set
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly centers model choice on a use-case-specific evaluation set.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q20_agentic_3

- Claim: model-selection guidance
- Claim type: fact
- Quotation:
  > model-selection guidance
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly attributes this evaluation-centered approach to Anthropic's model-selection guidance.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **SUPPORTED** (score 96/100)
Explanation: 4/4 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q20_recommendation_1

- Claim: Measure the two task families separately.
- Claim type: recommendation
- Quotation:
  > The two task families have very different needs, so they should be measured separately.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly states that the two task families should be measured separately because their needs differ.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q20_recommendation_2

- Claim: Center model selection and changes on a use-case-specific evaluation set.
- Claim type: recommendation
- Quotation:
  > Anthropic's model-selection guidance puts a use-case-specific evaluation set at the center of choosing or changing models.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **96/100**
- Relevance explanation: The explanation explicitly attributes use-case-specific evaluation sets as central to model selection or changes, preserving the guidance without overstating it.
- Composite score: **96**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 96/100 meets the support threshold.

### Claim q20_recommendation_3

- Claim: Route each task family to the cheapest tier that meets its bar.
- Claim type: recommendation
- Quotation:
  > route each family to the cheapest tier that meets its bar
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The recommendation exactly preserves the explanation’s instruction to route each task family to the cheapest tier meeting its required bar.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q20_recommendation_4

- Claim: Re-run both evaluations before adopting the new model generation.
- Claim type: recommendation
- Quotation:
  > Re-running both evaluations before adopting the new generation catches behavior changes before they reach production
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends rerunning both evaluations before adopting the new model generation to detect behavior changes before production.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Links

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q20_link_1

- Claim: https://platform.claude.com/docs/en/about-claude/models/choosing-a-model#decide-whether-to-upgrade-or-change-models
- Claim type: fact
- Quotation:
  > https://platform.claude.com/docs/en/about-claude/models/choosing-a-model#decide-whether-to-upgrade-or-change-models
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The claimed URL exactly matches the references quotation and the corresponding link URL in the extracted answer.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q20_link_2

- Claim: https://platform.claude.com/docs/en/about-claude/models/choosing-a-model#combine-models
- Claim type: fact
- Quotation:
  > https://platform.claude.com/docs/en/about-claude/models/choosing-a-model#combine-models
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The claimed URL exactly matches the references quotation and the corresponding link URL in the extracted answer.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q20_link_3

- Claim: https://platform.claude.com/docs/en/about-claude/models/choosing-a-model#establish-key-criteria
- Claim type: fact
- Quotation:
  > https://platform.claude.com/docs/en/about-claude/models/choosing-a-model#establish-key-criteria
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The claimed URL exactly matches the references quotation and the corresponding link URL in the extracted answer.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

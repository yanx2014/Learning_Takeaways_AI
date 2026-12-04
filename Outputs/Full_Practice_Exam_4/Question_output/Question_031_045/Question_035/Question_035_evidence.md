# Question 35

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Situation

Verdict: **SUPPORTED** (score 100/100)
Explanation: 1/1 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q35_situation_1

- Claim: A coding agent migrating a large application across fresh context windows repeats work and can leave broken code for later sessions.
- Claim type: fact
- Quotation:
  > A coding agent migrates a large application across many sessions, each starting with a fresh context window. Each new session wastes time working out what was already done, sometimes redoes finished work, and occasionally leaves the code in a broken state that the next session must repair.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly describes repeated work and broken code across fresh-context sessions during a large application migration.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 1/1 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q35_solution_1

- Claim: Have the agent work on one feature at a time, commit to git with descriptive messages, and update a progress file that the next session reads first
- Claim type: fact
- Quotation:
  > Have the agent work on one feature at a time, commit to git with descriptive messages, and update a progress file that the next session reads first
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The claim exactly matches the supplied correct answer and directly addresses continuity and recovery across sessions.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: CS Concepts

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q35_concept_1

- Claim: git
- Claim type: fact
- Quotation:
  > commit to git with descriptive messages
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly recommends committing work to git with descriptive messages.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q35_concept_2

- Claim: context window
- Claim type: fact
- Quotation:
  > each starting with a fresh context window
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly identifies fresh context windows as the source of continuity problems across sessions.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Agentic Engineering Concepts

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 2 claim(s) assessed; material field issue(s): The field omits incremental feature-by-feature work, descriptive Git commits, and reviewing tests and Git logs when a new session starts.
Issues:
- The field omits incremental feature-by-feature work, descriptive Git commits, and reviewing tests and Git logs when a new session starts.

### Claim q35_concept_3

- Claim: long-running agents
- Claim type: fact
- Quotation:
  > Anthropic's work on long-running agents
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly identifies long-running agents as the context for managing work across fresh sessions.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q35_concept_4

- Claim: progress file
- Claim type: fact
- Quotation:
  > update a progress file that the next session reads first
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly calls for updating a progress file that the next session reads first.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 3 claim(s) assessed; material field issue(s): The recommendation to commit after each feature overlaps with the first recommendation's guidance to work on one feature at a time and commit changes.
Issues:
- The recommendation to commit after each feature overlaps with the first recommendation's guidance to work on one feature at a time and commit changes.

### Claim q35_recommendation_1

- Claim: Work on one feature at a time, commit to git with descriptive messages, and update a progress file that the next session reads first.
- Claim type: recommendation
- Quotation:
  > Have the agent work on one feature at a time, commit to git with descriptive messages, and update a progress file that the next session reads first
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation states this recommendation verbatim and attributes the approach to Anthropic's work on long-running agents.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q35_recommendation_2

- Claim: Review progress notes, tests, and git logs at the start of each fresh context window.
- Claim type: recommendation
- Quotation:
  > Anthropic's prompting guidance similarly suggests reviewing progress notes, tests, and git logs at the start of each fresh context window.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly attributes this fresh-context review guidance to Anthropic's prompting guidance.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q35_recommendation_3

- Claim: Commit after each feature.
- Claim type: recommendation
- Quotation:
  > Committing after each feature also keeps the code in a clean, working state.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends committing after each feature to maintain a clean, working state.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Links

Verdict: **SUPPORTED** (score 95/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q35_link_1

- Claim: https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents#incremental-progress
- Claim type: fact
- Quotation:
  > Anthropic Engineering: Effective harnesses for long-running agents – Incremental progress
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The referenced incremental progress section directly matches the question's emphasis on completing work in manageable steps across sessions.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q35_link_2

- Claim: https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents#getting-up-to-speed
- Claim type: fact
- Quotation:
  > Anthropic Engineering: Effective harnesses for long-running agents – Getting up to speed
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The referenced getting up to speed section directly relates to restoring a fresh session's understanding of prior work.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q35_link_3

- Claim: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#workflows-across-multiple-context-windows
- Claim type: fact
- Quotation:
  > Claude Platform documentation: Prompting best practices – Workflows across multiple context windows
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: The referenced guidance on workflows across context windows is directly relevant to preserving progress between agent sessions.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

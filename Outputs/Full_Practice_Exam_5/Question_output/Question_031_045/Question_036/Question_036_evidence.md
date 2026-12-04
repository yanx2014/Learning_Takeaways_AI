# Question 36

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 95/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Agentic Engineering Concepts

Verdict: **SUPPORTED** (score 95/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q36_agentic_engineering_concepts_1

- Claim: project skill
- Claim type: fact
- Quotation:
  > Committing the skill as a project skill under .claude/skills puts it in the repository itself, so each teammate gets it regardless of how they authenticate.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The project skill is the repository-shared agent capability central to the correct answer.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q36_agentic_engineering_concepts_2

- Claim: Skills synced from claude.ai
- Claim type: fact
- Quotation:
  > Skills synced from claude.ai load in Cowork and cloud sessions, and in terminal sessions signed in with a claude.ai account.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: Skills synced from claude.ai explain why the developer sees the skill but the API-key teammate does not.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

## Field: CS Concepts

Verdict: **SUPPORTED** (score 95/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q36_cs_concepts_1

- Claim: API key
- Claim type: fact
- Quotation:
  > A teammate who runs Claude Code with an API key never sees the skill
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: The API key is an authentication credential that explains why the teammate cannot access account-synced skills.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

### Claim q36_cs_concepts_2

- Claim: repository
- Claim type: fact
- Quotation:
  > the whole team needs it in this repository
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The repository stores the committed project skill so teammates can access it.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Situation

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q36_situation_1

- Claim: A release-notes skill created in claude.ai settings appears in Claude Code sessions signed in with claude.ai
- Claim type: fact
- Quotation:
  > A developer created a release-notes skill in claude.ai settings, and it appears automatically in their Claude Code terminal sessions signed in with claude.ai.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question states that the skill appears automatically in the developer’s Claude Code terminal sessions signed in with claude.ai.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q36_situation_2

- Claim: not for a teammate using an API key
- Claim type: fact
- Quotation:
  > A teammate who runs Claude Code with an API key never sees the skill
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question states that a teammate using an API key never sees the skill.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q36_situation_3

- Claim: the whole team needs it in the repository
- Claim type: fact
- Quotation:
  > the whole team needs it in this repository
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly says the whole team needs the skill in the repository.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q36_solution_1

- Claim: Add the skill to the repository as a project skill in .claude/skills and commit it
- Claim type: fact
- Quotation:
  > Add the skill to the repository as a project skill in .claude/skills and commit it, so it loads for each teammate however they sign in
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly directs committing the skill as a project skill under .claude/skills.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q36_solution_2

- Claim: so it loads for each teammate however they sign in
- Claim type: fact
- Quotation:
  > Committing the skill as a project skill under .claude/skills puts it in the repository itself, so each teammate gets it regardless of how they authenticate.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation states that the repository skill reaches teammates regardless of how they authenticate.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **SUPPORTED** (score 100/100)
Explanation: 1/1 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q36_recommendations_1

- Claim: Add the skill to the repository as a project skill in .claude/skills and commit it, so it loads for each teammate however they sign in
- Claim type: recommendation
- Quotation:
  > Add the skill to the repository as a project skill in .claude/skills and commit it, so it loads for each teammate however they sign in
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends committing the skill under .claude/skills so all teammates can load it regardless of authentication.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Source Links

Deterministic extraction; no semantic score.
Question character range: [71822, 73526)

- [Claude Code documentation: Extend Claude with skills – Where synced skills load](https://code.claude.com/docs/en/skills#where-synced-skills-load)
- [Claude Code documentation: Extend Claude with skills – Choose where skills load](https://code.claude.com/docs/en/skills#where-skills-live)
- [Claude Code documentation: Extend Claude Code – Compare similar features](https://code.claude.com/docs/en/features-overview#compare-similar-features)

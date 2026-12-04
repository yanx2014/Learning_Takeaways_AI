# Question 3

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 85/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Agentic Engineering Concepts

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 3 claim(s) assessed; material field issue(s): The field omits the distinction that rules without a paths field load unconditionally, allowing shared conventions to remain global.
Issues:
- The field omits the distinction that rules without a paths field load unconditionally, allowing shared conventions to remain global.

### Claim q3_agentic_engineering_concepts_1

- Claim: CLAUDE.md
- Claim type: fact
- Quotation:
  > Keeping CLAUDE.md short follows Anthropic's guidance, since its full content loads at the start of every session.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: CLAUDE.md supplies project instructions loaded at the start of each Claude Code session.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q3_agentic_engineering_concepts_2

- Claim: .claude/rules
- Claim type: fact
- Quotation:
  > Rules in .claude/rules can be scoped with a paths field in YAML frontmatter.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: .claude/rules holds project instructions that can be scoped to relevant files.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q3_agentic_engineering_concepts_3

- Claim: path-scoped rule
- Claim type: fact
- Quotation:
  > A path-scoped rule loads only when Claude reads or edits a matching file, so backend rules stay out of frontend work.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: A path-scoped rule controls which instructions Claude loads when working with matching files.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: CS Concepts

Verdict: **NEEDS_HUMAN_REVIEW** (score 85/100)
Explanation: 1/2 claims supported; 1 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q3_cs_concepts_1

- Claim: monorepo
- Claim type: fact
- Quotation:
  > A monorepo has a 600-line CLAUDE.md mixing frontend, backend, and database conventions.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **85/100**
- Relevance explanation: The question explicitly describes a monorepo as the repository structure in which the conventions are organized.
- Composite score: **85**/100
- Final verdict: **NEEDS_HUMAN_REVIEW**
- Final explanation: Exact quotation match; semantic relevance 85/100 requires human review.

### Claim q3_cs_concepts_2

- Claim: YAML frontmatter
- Claim type: fact
- Quotation:
  > Rules in .claude/rules can be scoped with a paths field in YAML frontmatter.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly identifies YAML frontmatter as the format containing the paths field used to scope rules.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Situation

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q3_situation_1

- Claim: A monorepo's 600-line CLAUDE.md loads all frontend, backend, and database conventions in every Claude Code session
- Claim type: fact
- Quotation:
  > A monorepo has a 600-line CLAUDE.md mixing frontend, backend, and database conventions. Claude Code sessions load all of it even for small frontend changes
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question states that the 600-line monorepo file mixes all three areas and is loaded in Claude Code sessions.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q3_situation_2

- Claim: backend rules get applied to React files
- Claim type: fact
- Quotation:
  > contributors complain that backend rules get applied to React files
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question states that contributors complain about backend rules being applied to React files.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 4/4 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q3_solution_1

- Claim: Move each area's conventions into .claude/rules files with paths fields in YAML frontmatter
- Claim type: fact
- Quotation:
  > Rules in .claude/rules can be scoped with a paths field in YAML frontmatter.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation supports moving area-specific conventions into rules files scoped by paths in YAML frontmatter.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q3_solution_2

- Claim: frontend, backend, and database rules load only when Claude reads or edits matching files
- Claim type: fact
- Quotation:
  > A path-scoped rule loads only when Claude reads or edits a matching file, so backend rules stay out of frontend work.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation states that path-scoped rules load when Claude reads or edits matching files.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q3_solution_3

- Claim: leave shared conventions without paths fields so they load unconditionally
- Claim type: fact
- Quotation:
  > Rules without a paths field load unconditionally, so shared conventions can stay global while area-specific ones are scoped.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly says rules without paths load unconditionally, allowing shared conventions to remain global.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q3_solution_4

- Claim: keep CLAUDE.md short
- Claim type: fact
- Quotation:
  > Move each area's conventions into .claude/rules files with paths frontmatter, so frontend, backend, and database rules load only for matching files, and keep CLAUDE.md short
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly recommends keeping CLAUDE.md short.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q3_recommendations_1

- Claim: Move each area's conventions into .claude/rules files with paths frontmatter so frontend, backend, and database rules load only for matching files.
- Claim type: recommendation
- Quotation:
  > Move each area's conventions into .claude/rules files with paths frontmatter, so frontend, backend, and database rules load only for matching files, and keep CLAUDE.md short
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation directly recommends area-specific rules with paths frontmatter so they load for matching files.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q3_recommendations_2

- Claim: Leave shared conventions in rules without a paths field so they load unconditionally.
- Claim type: recommendation
- Quotation:
  > Rules without a paths field load unconditionally, so shared conventions can stay global while area-specific ones are scoped.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation says rules without a paths field load unconditionally, allowing shared conventions to remain global.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q3_recommendations_3

- Claim: Keep CLAUDE.md short.
- Claim type: recommendation
- Quotation:
  > Keeping CLAUDE.md short follows Anthropic's guidance, since its full content loads at the start of every session.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation recommends keeping CLAUDE.md short and attributes that guidance to Anthropic.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Source Links

Deterministic extraction; no semantic score.
Question character range: [3667, 5462)

- [Claude Code documentation: How Claude remembers your project – Path-specific rules](https://code.claude.com/docs/en/memory#path-specific-rules)
- [Claude Code documentation: How Claude remembers your project – Organize rules with .claude/rules/](https://code.claude.com/docs/en/memory#organize-rules-with-claude/rules/)
- [Claude Code documentation: How Claude remembers your project – Import additional files](https://code.claude.com/docs/en/memory#import-additional-files)

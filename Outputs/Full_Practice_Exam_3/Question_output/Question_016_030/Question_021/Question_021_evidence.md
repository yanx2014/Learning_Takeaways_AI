# Question 21

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 85/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Situation

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 2 claim(s) assessed; material field issue(s): The situation omits the team's goal of maintaining guidance centrally while loading file-type rules only for matching files.
Issues:
- The situation omits the team's goal of maintaining guidance centrally while loading file-type rules only for matching files.

### Claim q21_situation_1

- Claim: A 650-line root CLAUDE.md loads all conventions into every session
- Claim type: fact
- Quotation:
  > Its 650-line root CLAUDE.md loads all conventions into each session, even for small edits.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly states that the 650-line root CLAUDE.md loads all conventions into each session.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q21_situation_2

- Claim: SQL migrations, Python data jobs, and YAML deployment files being interleaved across six service directories
- Claim type: fact
- Quotation:
  > A repository contains SQL migrations, Python data jobs, and YAML deployment files interleaved across six service directories.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly identifies these three file types as interleaved across six service directories.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q21_solution_1

- Claim: Keep universal project guidance in the root CLAUDE.md
- Claim type: inference
- Quotation:
  > Universal project guidance stays in the root CLAUDE.md.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly says universal project guidance stays in the root CLAUDE.md.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q21_solution_2

- Claim: create centrally maintained .claude/rules/ files with YAML paths frontmatter and extension-based patterns
- Claim type: inference
- Quotation:
  > Create .claude/rules/ files with YAML paths frontmatter so Claude loads each convention only for matching file types
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation recommends centrally maintained rules using YAML paths frontmatter and extension-based patterns across directories.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q21_solution_3

- Claim: each convention loads only when Claude reads, writes, or edits a matching file
- Claim type: fact
- Quotation:
  > A path-scoped rule loads only when Claude reads, writes, or edits a matching file, while rules without paths load unconditionally.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly states that a path-scoped rule loads when Claude reads, writes, or edits a matching file.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: CS Concepts

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 5 claim(s) assessed; material field issue(s): The field omits path-based rule scoping and YAML frontmatter, which are central to the solution.
Issues:
- The field omits path-based rule scoping and YAML frontmatter, which are central to the solution.

### Claim q21_cs_1

- Claim: SQL
- Claim type: fact
- Quotation:
  > A repository contains SQL migrations, Python data jobs, and YAML deployment files interleaved across six service directories.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly identifies SQL migrations as one of the repository's file types.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q21_cs_2

- Claim: Python
- Claim type: fact
- Quotation:
  > A repository contains SQL migrations, Python data jobs, and YAML deployment files interleaved across six service directories.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly identifies Python data jobs as one of the repository's file types.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q21_cs_3

- Claim: YAML
- Claim type: fact
- Quotation:
  > A repository contains SQL migrations, Python data jobs, and YAML deployment files interleaved across six service directories.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly identifies YAML deployment files as one of the repository's file types.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q21_cs_4

- Claim: file types
- Claim type: fact
- Quotation:
  > Because the three file types are spread across all six directories, extension-based patterns let one centrally maintained rule apply wherever a matching file appears.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly discusses three file types distributed across the service directories.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q21_cs_5

- Claim: extension-based patterns
- Claim type: fact
- Quotation:
  > Because the three file types are spread across all six directories, extension-based patterns let one centrally maintained rule apply wherever a matching file appears.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly identifies extension-based patterns as a way to apply centrally maintained rules to matching files.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Agentic Engineering Concepts

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 5 claim(s) assessed; material field issue(s): The field omits extension-based patterns, which allow centrally maintained rules to apply across all six service directories.
Issues:
- The field omits extension-based patterns, which allow centrally maintained rules to apply across all six service directories.

### Claim q21_agentic_1

- Claim: CLAUDE.md
- Claim type: fact
- Quotation:
  > Universal project guidance stays in the root CLAUDE.md.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation identifies the root CLAUDE.md as the location for universal project guidance.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q21_agentic_2

- Claim: .claude/rules/
- Claim type: fact
- Quotation:
  > Rules in .claude/rules/ can be scoped with a paths field in YAML frontmatter, using patterns such as
  > */
  > .sql.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation specifies .claude/rules/ as the directory for path-scoped rules.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q21_agentic_3

- Claim: YAML paths frontmatter
- Claim type: fact
- Quotation:
  > Create .claude/rules/ files with YAML paths frontmatter so Claude loads each convention only for matching file types
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly calls for YAML paths frontmatter to scope conventions to matching file types.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q21_agentic_4

- Claim: path-scoped rule
- Claim type: fact
- Quotation:
  > A path-scoped rule loads only when Claude reads, writes, or edits a matching file, while rules without paths load unconditionally.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation describes path-scoped rules and when they load.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q21_agentic_5

- Claim: context
- Claim type: fact
- Quotation:
  > This cuts the unnecessary context while keeping one place to maintain each convention.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **90/100**
- Relevance explanation: The explanation identifies reducing unnecessary context as a benefit of the proposed reorganization.
- Composite score: **90**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 90/100 meets the support threshold.

## Field: Recommendations

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q21_recommendation_1

- Claim: Create .claude/rules/ files with YAML paths frontmatter so Claude loads each convention only for matching file types.
- Claim type: recommendation
- Quotation:
  > Create .claude/rules/ files with YAML paths frontmatter so Claude loads each convention only for matching file types
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation directly recommends path-scoped rules with YAML frontmatter for matching file types.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q21_recommendation_2

- Claim: Use extension-based patterns so one centrally maintained rule applies wherever a matching file appears.
- Claim type: recommendation
- Quotation:
  > Because the three file types are spread across all six directories, extension-based patterns let one centrally maintained rule apply wherever a matching file appears.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends extension-based patterns to maintain one rule across the service directories.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q21_recommendation_3

- Claim: Keep universal project guidance in the root CLAUDE.md.
- Claim type: recommendation
- Quotation:
  > Universal project guidance stays in the root CLAUDE.md.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly says universal project guidance stays in the root CLAUDE.md.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Links

Verdict: **NEEDS_HUMAN_REVIEW** (score 85/100)
Explanation: 2 claim(s) assessed; material field issue(s): The question extraction includes an “Import additional files” reference that is omitted from the field.
Issues:
- The question extraction includes an “Import additional files” reference that is omitted from the field.

### Claim q21_link_1

- Claim: Claude Code documentation: How Claude remembers your project – Path-specific rules: https://code.claude.com/docs/en/memory#path-specific-rules
- Claim type: fact
- Quotation:
  > https://code.claude.com/docs/en/memory#path-specific-rules
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The path-specific rules reference directly addresses the proposed file-type-scoped guidance.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q21_link_2

- Claim: Claude Code documentation: How Claude remembers your project – Choose where to put CLAUDE.md files: https://code.claude.com/docs/en/memory#choose-where-to-put-claude-md-files
- Claim type: fact
- Quotation:
  > https://code.claude.com/docs/en/memory#choose-where-to-put-claude-md-files
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **85/100**
- Relevance explanation: The CLAUDE.md placement reference is relevant to retaining universal project guidance in the root file.
- Composite score: **85**/100
- Final verdict: **NEEDS_HUMAN_REVIEW**
- Final explanation: Exact quotation match; semantic relevance 85/100 requires human review.

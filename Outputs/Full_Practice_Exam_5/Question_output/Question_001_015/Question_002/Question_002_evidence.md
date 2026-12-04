# Question 2

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 80/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Situation

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 1 claim(s) assessed; material field issue(s): Omits that the drift causes Claude Code to follow different rules across services and that the team wants one maintained source.
Issues:
- Omits that the drift causes Claude Code to follow different rules across services and that the team wants one maintained source.

### Claim q2_situation_1

- Claim: Five service folders in a monorepo have drifted copies of shared API and testing conventions in their CLAUDE.md files.
- Claim type: fact
- Quotation:
  > A monorepo has five service folders, each with its own CLAUDE.md. All five copy the same forty lines of API and testing conventions, and the copies have drifted apart
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly describes five service folders with drifted copies of shared API and testing conventions in their CLAUDE.md files.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q2_solution_1

- Claim: Move the shared conventions into one file and import it with @path syntax from each service's CLAUDE.md
- Claim type: fact
- Quotation:
  > Move the shared conventions into one file and import it with @path syntax from each service's CLAUDE.md, keeping service-specific rules local
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly recommends a shared conventions file imported from each service's CLAUDE.md using @path syntax.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q2_solution_2

- Claim: keeping service-specific rules local.
- Claim type: fact
- Quotation:
  > keeping service-specific rules local
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly says to keep service-specific rules local.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: CS Concepts

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q2_cs_1

- Claim: monorepo
- Claim type: fact
- Quotation:
  > A monorepo has five service folders
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly describes a monorepo containing five service folders.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q2_cs_2

- Claim: Relative import paths
- Claim type: fact
- Quotation:
  > Relative import paths resolve from the file containing the import
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly describes how relative import paths resolve from the importing file.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Agentic Engineering Concepts

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q2_agentic_1

- Claim: CLAUDE.md
- Claim type: fact
- Quotation:
  > each with its own CLAUDE.md
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question identifies CLAUDE.md files as the service-specific instruction files whose shared conventions have drifted.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q2_agentic_2

- Claim: @path syntax
- Claim type: fact
- Quotation:
  > CLAUDE.md files can import other files with @path syntax.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly identifies @path syntax as the mechanism for importing shared files into CLAUDE.md.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **SUPPORTED** (score 100/100)
Explanation: 1/1 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q2_recommendation_1

- Claim: Move the shared conventions into one file and import it with @path syntax from each service's CLAUDE.md, keeping service-specific rules local
- Claim type: recommendation
- Quotation:
  > Move the shared conventions into one file and import it with @path syntax from each service's CLAUDE.md, keeping service-specific rules local
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The recommendation exactly matches the explanation and preserves its shared-file, import, and service-specific rule guidance.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Links

Verdict: **NEEDS_HUMAN_REVIEW** (score 80/100)
Explanation: 1/3 claims supported; 2 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q2_link_1

- Claim: Claude Code documentation: How Claude remembers your project – Import additional files: https://code.claude.com/docs/en/memory#import-additional-files
- Claim type: fact
- Quotation:
  > Claude Code documentation: How Claude remembers your project – Import additional files
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The referenced import section directly concerns the @path mechanism used to share conventions across service files.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q2_link_2

- Claim: Claude Code documentation: How Claude remembers your project – How CLAUDE.md files load: https://code.claude.com/docs/en/memory#how-claude-md-files-load
- Claim type: fact
- Quotation:
  > Claude Code documentation: How Claude remembers your project – How CLAUDE.md files load
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **85/100**
- Relevance explanation: The loading section is relevant to understanding when service instructions and shared conventions enter context.
- Composite score: **85**/100
- Final verdict: **NEEDS_HUMAN_REVIEW**
- Final explanation: Exact quotation match; semantic relevance 85/100 requires human review.

### Claim q2_link_3

- Claim: Claude Code documentation: How Claude remembers your project – Choose where to put CLAUDE.md files: https://code.claude.com/docs/en/memory#choose-where-to-put-claude-md-files
- Claim type: fact
- Quotation:
  > Claude Code documentation: How Claude remembers your project – Choose where to put CLAUDE.md files
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **80/100**
- Relevance explanation: The placement section is relevant to organizing shared and service-specific project instructions.
- Composite score: **80**/100
- Final verdict: **NEEDS_HUMAN_REVIEW**
- Final explanation: Exact quotation match; semantic relevance 80/100 requires human review.

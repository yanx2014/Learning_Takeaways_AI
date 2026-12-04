# Question 47

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 0/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Situation

Verdict: **SUPPORTED** (score 100/100)
Explanation: 1/1 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q47_situation_1

- Claim: After starting Claude Code at the monorepo root, a developer sees only the root CLAUDE.md under /context Memory files and concludes the packages/billing CLAUDE.md is broken.
- Claim type: fact
- Quotation:
  > After starting Claude Code at the repository root, they run /context, see only the root CLAUDE.md under Memory files, and conclude the new file is broken.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly describes the root launch, /context listing, and conclusion that the billing package’s new CLAUDE.md is broken.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q47_solution_1

- Claim: Ask Claude to read a file in packages/billing and look for the Loaded line with its path
- Claim type: fact
- Quotation:
  > When Claude reads a file in that subdirectory, the CLAUDE.md loads and a Loaded line with its path appears in the terminal.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation directly supports reading a file in the subdirectory and checking the terminal for a Loaded line with its path.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q47_solution_2

- Claim: subdirectory CLAUDE.md files load on demand rather than at launch
- Claim type: fact
- Quotation:
  > A CLAUDE.md in a subdirectory of the working directory does not appear there, because it loads on demand rather than at launch.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly states that a CLAUDE.md in a subdirectory of the working directory loads on demand rather than at launch.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: CS Concepts

Verdict: **NEEDS_HUMAN_REVIEW** (score 0/100)
Explanation: The verifier reported a field-level issue despite there being no claim records.
Issues:
- The field omits the on-demand loading concept: subdirectory CLAUDE.md files load when Claude reads files in that directory, not at launch.

No claim-level evidence records.


## Field: Agentic Engineering Concepts

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 3 claim(s) assessed; material field issue(s): The field omits on-demand loading of subdirectory CLAUDE.md files and the terminal’s Loaded line, which are central to the troubleshooting procedure.
Issues:
- The field omits on-demand loading of subdirectory CLAUDE.md files and the terminal’s Loaded line, which are central to the troubleshooting procedure.

### Claim q47_concept_1

- Claim: CLAUDE.md
- Claim type: fact
- Quotation:
  > A developer adds a CLAUDE.md in a monorepo's packages/billing folder with rules for that package.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: CLAUDE.md is the package-specific instruction file whose loading behavior the question tests.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q47_concept_2

- Claim: Memory files
- Claim type: fact
- Quotation:
  > The /context command lists, under Memory files, the CLAUDE.md files that load at launch.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: Memory files is the /context section listing CLAUDE.md files loaded at launch.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

### Claim q47_concept_3

- Claim: /context
- Claim type: fact
- Quotation:
  > The /context command lists, under Memory files, the CLAUDE.md files that load at launch.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: /context is the command whose launch-time listing prompts the developer’s mistaken conclusion.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **SUPPORTED** (score 100/100)
Explanation: 1/1 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q47_recommendation_1

- Claim: Create the CLAUDE.md file from the shell, then ask Claude to read a file in that subdirectory and look for the Loaded line.
- Claim type: recommendation
- Quotation:
  > The troubleshooting guidance suggests testing exactly that way: create the file from the shell, then ask Claude to read a file in that subdirectory.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation recommends creating the file from the shell, reading a file in the subdirectory, and checking for its Loaded line.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Links

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 2 claim(s) assessed; material field issue(s): The question extraction includes a third reference, “Choose where to put CLAUDE.md files,” which is omitted from the field.
Issues:
- The question extraction includes a third reference, “Choose where to put CLAUDE.md files,” which is omitted from the field.

### Claim q47_link_1

- Claim: Claude Code documentation: How Claude remembers your project – Troubleshoot memory issues: https://code.claude.com/docs/en/memory#troubleshoot-memory-issues
- Claim type: fact
- Quotation:
  > https://code.claude.com/docs/en/memory#troubleshoot-memory-issues
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The supplied reference URL exactly matches the troubleshooting link and directly relates to checking why a subdirectory memory file is absent.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q47_link_2

- Claim: Claude Code documentation: How Claude remembers your project – How CLAUDE.md files load: https://code.claude.com/docs/en/memory#how-claude-md-files-load
- Claim type: fact
- Quotation:
  > https://code.claude.com/docs/en/memory#how-claude-md-files-load
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The supplied reference URL exactly matches the loading link and directly relates to when subdirectory CLAUDE.md files load.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

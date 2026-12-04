# Question 42

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 75/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Agentic Engineering Concepts

Verdict: **SUPPORTED** (score 100/100)
Explanation: The verifier found no relevant entries or material omissions in this empty field.

No claim-level evidence records.


## Field: CS Concepts

Verdict: **NEEDS_HUMAN_REVIEW** (score 75/100)
Explanation: 1/2 claims supported; 1 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q42_cs_concepts_1

- Claim: Auto-update
- Claim type: fact
- Quotation:
  > Auto-update is off by default for third-party marketplaces
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: Auto-update is the software maintenance mechanism that explains why marketplace plugins receive fixes automatically or remain outdated.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q42_cs_concepts_2

- Claim: false-negative bug
- Claim type: fact
- Quotation:
  > ships a fix for a false-negative bug
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **75/100**
- Relevance explanation: The false-negative bug is a general software accuracy issue motivating the update, though it does not determine the update behavior.
- Composite score: **75**/100
- Final verdict: **NEEDS_HUMAN_REVIEW**
- Final explanation: Exact quotation match; semantic relevance 75/100 requires human review.

## Field: Situation

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q42_situation_1

- Claim: Most developers still run an old security-review plugin with a false-negative bug despite a published fix
- Claim type: fact
- Quotation:
  > A platform team publishes a security-review plugin through its own Git-hosted marketplace and ships a fix for a false-negative bug. Weeks later, most developers still run the old version
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question states that a fix was shipped, yet most developers still run the old plugin version weeks later.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q42_situation_2

- Claim: official marketplace plugins update automatically on the same machines
- Claim type: fact
- Quotation:
  > plugins from the official Anthropic marketplace on the same machines update without anyone acting
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question states that official Anthropic marketplace plugins update without anyone acting on the same machines.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q42_solution_1

- Claim: Auto-update is off by default for third-party marketplaces
- Claim type: fact
- Quotation:
  > Auto-update is off by default for third-party marketplaces
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly states that auto-update is off by default for third-party marketplaces.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q42_solution_2

- Claim: enable it for this marketplace in the /plugin Marketplaces tab to receive future fixes
- Claim type: fact
- Quotation:
  > Developers can enable auto-update for the marketplace from the Marketplaces tab in /plugin.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation identifies the Marketplaces tab in /plugin and says enabling auto-update delivers future fixes without manual steps.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q42_solution_3

- Claim: update the plugin immediately with claude plugin update <plugin>@<marketplace> or Update now in /plugin
- Claim type: fact
- Quotation:
  > To get the fix immediately, claude plugin update <plugin>@<marketplace> or Update now in /plugin updates the plugin.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation gives both the specified command and Update now in /plugin as ways to obtain the fix immediately.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q42_recommendations_1

- Claim: Enable auto-update for the marketplace from the Marketplaces tab in /plugin to receive future fixes without manual steps.
- Claim type: recommendation
- Quotation:
  > Developers can enable auto-update for the marketplace from the Marketplaces tab in /plugin.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation recommends enabling marketplace auto-update in /plugin and says it delivers future fixes without manual steps.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q42_recommendations_2

- Claim: To get the fix immediately, run claude plugin update <plugin>@<marketplace> or select Update now in /plugin.
- Claim type: recommendation
- Quotation:
  > To get the fix immediately, claude plugin update <plugin>@<marketplace> or Update now in /plugin updates the plugin.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly gives both the plugin update command and Update now in /plugin for an immediate update.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Source Links

Deterministic extraction; no semantic score.
Question character range: [83201, 85097)

- [Claude Code documentation: Install and manage plugins – Keep plugins updated](https://code.claude.com/docs/en/discover-plugins#keep-plugins-updated)
- [Claude Code documentation: Install and manage plugins – Turn auto-update on or off for a marketplace](https://code.claude.com/docs/en/discover-plugins#turn-auto-update-on-or-off-for-a-marketplace)
- [Claude Code documentation: Install and manage plugins – Update plugins now](https://code.claude.com/docs/en/discover-plugins#update-plugins-now)

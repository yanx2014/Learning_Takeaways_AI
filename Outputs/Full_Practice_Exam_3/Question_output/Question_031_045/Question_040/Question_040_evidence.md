# Question 40

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Situation

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q40_situation_1

- Claim: Claude Code sessions in a repository have become slower to start and use more context
- Claim type: fact
- Quotation:
  > Developers report that Claude Code sessions in a repository start more slowly and use more context than they did a month ago.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The quotation directly states that repository sessions start more slowly and use more context than a month earlier.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q40_situation_2

- Claim: after several plugins were installed
- Claim type: fact
- Quotation:
  > The team has installed several plugins since then
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The quotation directly states that the team installed several plugins during the intervening period.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q40_situation_3

- Claim: the team does not know which plugins are still used
- Claim type: fact
- Quotation:
  > nobody is sure which ones are still used
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The quotation directly states that nobody is sure which installed plugins are still used.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q40_solution_1

- Claim: Run claude plugin details for each plugin to measure its per-session token cost
- Claim type: fact
- Quotation:
  > Run claude plugin details for each plugin to see the tokens it adds to each session
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly recommends checking each plugin's token contribution to every session with claude plugin details.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q40_solution_2

- Claim: use the Not used recently list in /plugin to turn off unused plugins
- Claim type: fact
- Quotation:
  > use the Not used recently list in /plugin to turn off unused plugins
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly recommends using the Not used recently list in /plugin to turn off unused plugins.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: CS Concepts

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q40_cs_1

- Claim: tokens
- Claim type: fact
- Quotation:
  > see the tokens it adds to each session
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: Tokens are explicitly identified as the measure of each plugin’s session cost.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q40_cs_2

- Claim: context
- Claim type: fact
- Quotation:
  > use more context than they did a month ago
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: Context use is the central resource concern in the question and explanation.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Agentic Engineering Concepts

Verdict: **SUPPORTED** (score 100/100)
Explanation: 4/4 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q40_agentic_1

- Claim: plugins
- Claim type: fact
- Quotation:
  > The team has installed several plugins since then
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly identifies installed plugins as central to the reported startup and context costs.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q40_agentic_2

- Claim: skills
- Claim type: fact
- Quotation:
  > some of which add skills, agents, and MCP servers
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly identifies skills as components added by some plugins.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q40_agentic_3

- Claim: agents
- Claim type: fact
- Quotation:
  > some of which add skills, agents, and MCP servers
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly identifies agents as components added by some plugins.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q40_agentic_4

- Claim: MCP servers
- Claim type: fact
- Quotation:
  > some of which add skills, agents, and MCP servers
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly identifies MCP servers as components added by some plugins.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q40_recommendation_1

- Claim: Run claude plugin details for each plugin to see the tokens it adds to each session.
- Claim type: recommendation
- Quotation:
  > Run claude plugin details for each plugin to see the tokens it adds to each session
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends running claude plugin details for each plugin to measure its per-session token cost.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q40_recommendation_2

- Claim: Use the Not used recently list in /plugin to turn off unused plugins.
- Claim type: recommendation
- Quotation:
  > use the Not used recently list in /plugin to turn off unused plugins
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends using the Not used recently list in /plugin to turn off unused plugins.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q40_recommendation_3

- Claim: Repeat the checks periodically to keep plugin cost under control as new plugins are added.
- Claim type: recommendation
- Quotation:
  > The same checks can become a periodic habit, so plugin cost stays under control as new ones are added.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation proposes repeating these checks periodically to control plugin costs as new plugins are added.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Links

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 2 claim(s) assessed; material field issue(s): The field omits the supplied reference to the Claude Code documentation section on how features load.
Issues:
- The field omits the supplied reference to the Claude Code documentation section on how features load.

### Claim q40_link_1

- Claim: https://code.claude.com/docs/en/discover-plugins#see-what-an-installed-plugin-adds-to-your-sessions
- Claim type: fact
- Quotation:
  > https://code.claude.com/docs/en/discover-plugins#see-what-an-installed-plugin-adds-to-your-sessions
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The referenced section directly relates to measuring what installed plugins add to sessions.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q40_link_2

- Claim: https://code.claude.com/docs/en/discover-plugins#find-plugins-you-no-longer-use
- Claim type: fact
- Quotation:
  > https://code.claude.com/docs/en/discover-plugins#find-plugins-you-no-longer-use
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The referenced section directly relates to identifying plugins that are no longer used.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

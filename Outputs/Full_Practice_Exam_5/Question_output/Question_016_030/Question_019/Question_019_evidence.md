# Question 19

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Situation

Verdict: **SUPPORTED** (score 100/100)
Explanation: 1/1 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q19_situation_1

- Claim: A shared Claude API key prevents the team from attributing a usage spike or revoking access without stopping all three systems
- Claim type: fact
- Quotation:
  > When usage spiked unexpectedly last week, the team could not tell which system caused it, and revoking the key would have stopped all three at once.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question directly states that the shared key obscured the spike’s source and that revoking it would stop all three systems.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q19_solution_1

- Claim: Issue a separate key for each system and environment
- Claim type: fact
- Quotation:
  > Issue a separate key for each system and environment, place the keys in workspaces with their own spend and rate limits, and track usage per workspace and per key
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly calls for a separate key for each system and environment.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q19_solution_2

- Claim: place the keys in workspaces with their own spend and rate limits
- Claim type: fact
- Quotation:
  > Issue a separate key for each system and environment, place the keys in workspaces with their own spend and rate limits, and track usage per workspace and per key
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly places keys in workspaces with their own spend and rate limits.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q19_solution_3

- Claim: track usage per workspace and per key
- Claim type: fact
- Quotation:
  > Issue a separate key for each system and environment, place the keys in workspaces with their own spend and rate limits, and track usage per workspace and per key
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly calls for tracking usage per workspace and per key.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: CS Concepts

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 2 claim(s) assessed; material field issue(s): The field omits workspaces and usage tracking by workspace and API key, which are central to the control design.
Issues:
- The field omits workspaces and usage tracking by workspace and API key, which are central to the control design.

### Claim q19_cs_1

- Claim: API keys
- Claim type: fact
- Quotation:
  > Anthropic recommends separate API keys for different purposes and environments.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends separate API keys for different purposes and environments.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q19_cs_2

- Claim: spend and rate limits
- Claim type: fact
- Quotation:
  > Workspaces add their own spend and rate limits, so a runaway analytics job or a test loop is capped at its workspace instead of consuming the whole organization's budget or rate limits.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly identifies workspace spend and rate limits as controls for containing excessive usage.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Agentic Engineering Concepts

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 2 claim(s) assessed; material field issue(s): The field omits separate keys for each system and environment and workspace-specific spending and rate limits.
Issues:
- The field omits separate keys for each system and environment and workspace-specific spending and rate limits.

### Claim q19_agentic_1

- Claim: workspaces
- Claim type: fact
- Quotation:
  > Issue a separate key for each system and environment, place the keys in workspaces with their own spend and rate limits, and track usage per workspace and per key
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly calls for placing keys in workspaces with their own limits.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q19_agentic_2

- Claim: usage per workspace and per key
- Claim type: fact
- Quotation:
  > Issue a separate key for each system and environment, place the keys in workspaces with their own spend and rate limits, and track usage per workspace and per key
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly calls for tracking usage per workspace and per key.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q19_recommendation_1

- Claim: Use separate API keys for different purposes and environments.
- Claim type: recommendation
- Quotation:
  > Anthropic recommends separate API keys for different purposes and environments.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly attributes separate keys for different purposes and environments to Anthropic.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q19_recommendation_2

- Claim: Place the keys in workspaces with their own spend and rate limits.
- Claim type: recommendation
- Quotation:
  > Issue a separate key for each system and environment, place the keys in workspaces with their own spend and rate limits, and track usage per workspace and per key
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends placing keys in workspaces with their own spend and rate limits.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q19_recommendation_3

- Claim: Track usage per workspace and per key.
- Claim type: recommendation
- Quotation:
  > Issue a separate key for each system and environment, place the keys in workspaces with their own spend and rate limits, and track usage per workspace and per key
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends tracking usage per workspace and per key.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Links

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 3 claim(s) assessed; material field issue(s): The supplied evidence contains URLs only, so the linked pages' contents and section titles cannot be checked against the question.
Issues:
- The supplied evidence contains URLs only, so the linked pages' contents and section titles cannot be checked against the question.

### Claim q19_link_1

- Claim: Claude Help Center: API Key Best Practices – Use separate keys for different purposes: https://support.claude.com/en/articles/9767949-api-key-best-practices-keeping-your-keys-safe-and-secure#h_84bf246403
- Claim type: fact
- Quotation:
  > https://support.claude.com/en/articles/9767949-api-key-best-practices-keeping-your-keys-safe-and-secure#h_84bf246403
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The supplied reference URL exactly matches the link, and its title directly addresses separating keys by purpose.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q19_link_2

- Claim: Claude Platform documentation: Workspaces – Set workspace limits: https://platform.claude.com/docs/en/manage-claude/workspaces#set-workspace-limits
- Claim type: fact
- Quotation:
  > https://platform.claude.com/docs/en/manage-claude/workspaces#set-workspace-limits
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The supplied reference URL exactly matches the link, and its title directly addresses workspace limits.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q19_link_3

- Claim: Claude Platform documentation: Workspaces – Usage and cost tracking: https://platform.claude.com/docs/en/manage-claude/workspaces#usage-and-cost-tracking
- Claim type: fact
- Quotation:
  > https://platform.claude.com/docs/en/manage-claude/workspaces#usage-and-cost-tracking
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The supplied reference URL exactly matches the link, and its title directly addresses usage and cost tracking.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

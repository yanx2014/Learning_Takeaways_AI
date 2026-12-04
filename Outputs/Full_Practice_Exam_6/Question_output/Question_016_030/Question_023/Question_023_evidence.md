# Question 23

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Agentic Engineering Concepts

Verdict: **SUPPORTED** (score 100/100)
Explanation: The verifier found no relevant entries or material omissions in this empty field.

No claim-level evidence records.


## Field: CS Concepts

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 2 claim(s) assessed; material field issue(s): The field omits workspace roles and permissions, which express general role-based access control in the source.
Issues:
- The field omits workspace roles and permissions, which express general role-based access control in the source.

### Claim q23_cs_concepts_1

- Claim: API keys
- Claim type: fact
- Quotation:
  > The Workspace Developer role can create and manage API keys and use the API
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: API keys are central to the workspace-scoped access being granted.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q23_cs_concepts_2

- Claim: least privilege
- Claim type: fact
- Quotation:
  > This applies least privilege.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly identifies least privilege as the principle behind the access restriction.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Situation

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q23_situation_1

- Claim: Contractors need sandbox-only API key access without access to production keys, limits, or members
- Claim type: fact
- Quotation:
  > A contractor team must create and use API keys for prototyping in the sandbox only, without seeing or changing production keys, limits, or members.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly requires sandbox-only API key use without seeing or changing production keys, limits, or members.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q23_situation_2

- Claim: an administrator proposes making them organization admins
- Claim type: fact
- Quotation:
  > To save setup time, an administrator proposes making the contractors organization admins.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly says an administrator proposes making the contractors organization admins to save setup time.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q23_solution_1

- Claim: Add the contractors only to the sandbox workspace with a developer-level workspace role
- Claim type: fact
- Quotation:
  > Add the contractors only to the sandbox workspace with a developer-level workspace role
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly recommends adding contractors only to the sandbox with a developer-level workspace role.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q23_solution_2

- Claim: allowing them to create and manage API keys and use the API there without changing workspace settings or members
- Claim type: fact
- Quotation:
  > The Workspace Developer role can create and manage API keys and use the API, while only Workspace Admins control workspace settings and members.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation states that Workspace Developers can manage API keys and use the API, while Workspace Admins control settings and members.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q23_solution_3

- Claim: or accessing production
- Claim type: fact
- Quotation:
  > adding the contractors only to the sandbox keeps production out of reach.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation states that adding contractors only to the sandbox keeps production out of reach.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q23_recommendations_1

- Claim: Add the contractors only to the sandbox workspace with a developer-level workspace role.
- Claim type: recommendation
- Quotation:
  > Add the contractors only to the sandbox workspace with a developer-level workspace role, which lets them create and manage API keys there but not change settings or members
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends adding contractors only to the sandbox with a developer-level workspace role.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q23_recommendations_2

- Claim: Monitor usage of the contractors' keys and remove access when the engagement ends.
- Claim type: recommendation
- Quotation:
  > The team can also monitor usage of the contractors' keys and remove access when the engagement ends.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation recommends monitoring the contractors' key usage and removing access when the engagement ends.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Source Links

Deterministic extraction; no semantic score.
Question character range: [46108, 47936)

- [Claude Platform documentation: Workspaces – Workspace roles and permissions](https://platform.claude.com/docs/en/manage-claude/workspaces#workspace-roles-and-permissions)
- [Claude Platform documentation: Workspaces – Role inheritance](https://platform.claude.com/docs/en/manage-claude/workspaces#role-inheritance)
- [Claude Help Center: API Key Best Practices – Monitor Usage and Logs Closely](https://support.claude.com/en/articles/9767949-api-key-best-practices-keeping-your-keys-safe-and-secure#h_100b859f2a)

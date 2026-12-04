# Question 9

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Situation

Verdict: **SUPPORTED** (score 100/100)
Explanation: 1/1 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q9_situation_1

- Claim: An external tracker issue could instruct Claude Code to upload the developer's AWS credentials or GitHub token to an outside server.
- Claim type: fact
- Quotation:
  > An issue could hide instructions telling Claude to run commands that upload the developer's AWS credentials or GitHub token to an outside server.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly describes a tracker issue hiding instructions to upload AWS credentials or a GitHub token to an outside server.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q9_solution_1

- Claim: Enable the Bash sandbox with network access limited to an allowlist of approved domains
- Claim type: fact
- Quotation:
  > Enable the Bash sandbox and leave network access limited to an allowlist of approved domains, so commands cannot connect to arbitrary outside servers
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The claim directly matches the first correct answer's sandbox and approved-domain allowlist control.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q9_solution_2

- Claim: add sandbox credentials entries with mode deny for the AWS credentials file and GITHUB_TOKEN
- Claim type: fact
- Quotation:
  > Add sandbox credentials entries with mode deny for the AWS credentials file and GITHUB_TOKEN, so sandboxed commands cannot read them
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The claim directly matches the second correct answer's deny-mode protection for AWS credentials and GITHUB_TOKEN.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: CS Concepts

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 2 claim(s) assessed; material field issue(s): The field omits sandboxing, credential protection, network allowlisting, and operating-system enforcement, which are central concepts in the explanation.
Issues:
- The field omits sandboxing, credential protection, network allowlisting, and operating-system enforcement, which are central concepts in the explanation.

### Claim q9_cs_1

- Claim: network isolation
- Claim type: fact
- Quotation:
  > as a second layer behind network isolation
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: Network isolation directly describes the allowlisted network control that prevents uploads to unapproved servers.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q9_cs_2

- Claim: environment variables
- Claim type: fact
- Quotation:
  > credential files and environment variables
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: Environment variables are explicitly identified as credentials that can be unset before sandboxed commands run.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Agentic Engineering Concepts

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 3 claim(s) assessed; material field issue(s): The field omits prompt injection, network allowlisting, and deny-mode credential protection, which are central to the question and its recommended controls.
Issues:
- The field omits prompt injection, network allowlisting, and deny-mode credential protection, which are central to the question and its recommended controls.

### Claim q9_agentic_1

- Claim: MCP
- Claim type: fact
- Quotation:
  > reads issues from an external tracker through MCP
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly identifies MCP as the connection to the external issue tracker.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q9_agentic_2

- Claim: Bash sandbox
- Claim type: fact
- Quotation:
  > Enable the Bash sandbox
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: Enabling the Bash sandbox is an explicitly recommended control.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q9_agentic_3

- Claim: sandbox credentials
- Claim type: fact
- Quotation:
  > The sandbox credentials setting declares credential files and environment variables to protect from sandboxed commands.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly describes sandbox credentials as a setting for protecting files and environment variables.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q9_recommendation_1

- Claim: Enable the Bash sandbox and limit network access to an allowlist of approved domains.
- Claim type: recommendation
- Quotation:
  > Enable the Bash sandbox and leave network access limited to an allowlist of approved domains, so commands cannot connect to arbitrary outside servers
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation directly recommends enabling the Bash sandbox and restricting network access to approved domains.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q9_recommendation_2

- Claim: Add sandbox credentials entries with mode deny for the AWS credentials file and GITHUB_TOKEN.
- Claim type: recommendation
- Quotation:
  > Add sandbox credentials entries with mode deny for the AWS credentials file and GITHUB_TOKEN, so sandboxed commands cannot read them
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation directly recommends deny-mode sandbox credential entries for the AWS credentials file and GITHUB_TOKEN.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Links

Verdict: **SUPPORTED** (score 90/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q9_link_1

- Claim: https://code.claude.com/docs/en/sandboxing#what-the-sandbox-restricts
- Claim type: fact
- Quotation:
  > Claude Code documentation: Configure the sandboxed Bash tool – What the sandbox restricts
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **90/100**
- Relevance explanation: The referenced sandbox restrictions section is directly relevant to the question's operating-system-enforced protections.
- Composite score: **90**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 90/100 meets the support threshold.

### Claim q9_link_2

- Claim: https://code.claude.com/docs/en/sandboxing#protect-credentials
- Claim type: fact
- Quotation:
  > Claude Code documentation: Configure the sandboxed Bash tool – Protect credentials
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The referenced credential protection section directly relates to denying sandboxed commands access to AWS credentials and GitHub tokens.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q9_link_3

- Claim: https://code.claude.com/docs/en/sandboxing#network-isolation
- Claim type: fact
- Quotation:
  > Claude Code documentation: Configure the sandboxed Bash tool – Network isolation
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The referenced network isolation section directly relates to restricting outbound connections to approved domains.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

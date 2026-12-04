# Question 28

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Situation

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q28_situation_1

- Claim: A Claude travel assistant requires several partner booking API keys and its own Anthropic API key at runtime
- Claim type: fact
- Quotation:
  > A Claude travel assistant calls several partner booking APIs that each require an API key, alongside its own Anthropic API key.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The field accurately restates that the assistant needs several partner booking API keys plus its Anthropic API key at runtime.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q28_situation_2

- Claim: its repository is shared with contractors
- Claim type: fact
- Quotation:
  > The repository is shared with contractors, and an audit found an old key in its history.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The field exactly preserves the stated fact that contractors share access to the repository.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q28_situation_3

- Claim: an audit found an old key in its history
- Claim type: fact
- Quotation:
  > The repository is shared with contractors, and an audit found an old key in its history.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The field exactly reflects the audit finding that an old key remains in the repository history.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 1/1 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q28_solution_1

- Claim: Keep partner keys in a secrets manager or uncommitted environment-specific configuration outside source control and load the required credentials at runtime.
- Claim type: fact
- Quotation:
  > Keep partner keys in a secrets manager or uncommitted environment-specific configuration outside source control and load the required credentials at runtime
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The claim exactly matches the correct answer and directly addresses secure runtime credential storage outside source control.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: CS Concepts

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 7 claim(s) assessed; material field issue(s): Material concepts omitted from the field include runtime credential loading, credential revocation and replacement, and least-privilege access control.
Issues:
- Material concepts omitted from the field include runtime credential loading, credential revocation and replacement, and least-privilege access control.

### Claim q28_cs_concept_1

- Claim: API key
- Claim type: fact
- Quotation:
  > API key
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly states that every booking API and Anthropic require an API key.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q28_cs_concept_2

- Claim: secrets manager
- Claim type: fact
- Quotation:
  > secrets manager
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer and explanation explicitly recommend storing partner keys in a secrets manager.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q28_cs_concept_3

- Claim: environment variables
- Claim type: fact
- Quotation:
  > environment variables
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly identifies environment variables as a recommended mechanism for loading keys.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q28_cs_concept_4

- Claim: source control
- Claim type: fact
- Quotation:
  > source control
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly requires keeping credential configuration outside source control.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q28_cs_concept_5

- Claim: key management system
- Claim type: fact
- Quotation:
  > key management system
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends using a key management system where possible.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q28_cs_concept_6

- Claim: scan repositories for secrets
- Claim type: fact
- Quotation:
  > scan repositories for secrets
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly directs teams to scan repositories for secrets.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q28_cs_concept_7

- Claim: versioned code
- Claim type: fact
- Quotation:
  > versioned code
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly contrasts secure credential delivery with versioned code.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Agentic Engineering Concepts

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 3 claim(s) assessed; material field issue(s): The field lists scenario components rather than the central engineering concepts: runtime secret injection, secrets management, credential rotation, and least-privilege access. It omits revoking and replacing the exposed historical key and keeping credentials outside source control.
Issues:
- The field lists scenario components rather than the central engineering concepts: runtime secret injection, secrets management, credential rotation, and least-privilege access.
- It omits revoking and replacing the exposed historical key and keeping credentials outside source control.

### Claim q28_agentic_concept_1

- Claim: Claude travel assistant
- Claim type: fact
- Quotation:
  > Claude travel assistant
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly identifies the application as a Claude travel assistant.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q28_agentic_concept_2

- Claim: partner booking APIs
- Claim type: fact
- Quotation:
  > partner booking APIs
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly states that the assistant calls several partner booking APIs.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q28_agentic_concept_3

- Claim: Anthropic API key
- Claim type: fact
- Quotation:
  > Anthropic API key
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly distinguishes the assistant’s Anthropic API key from partner credentials.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **SUPPORTED** (score 100/100)
Explanation: 6/6 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q28_recommendation_1

- Claim: Load keys from environment variables or a secrets manager.
- Claim type: recommendation
- Quotation:
  > Anthropic's key guidance is to load keys from environment variables or a secrets manager
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly attributes loading keys from environment variables or a secrets manager to Anthropic’s guidance.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q28_recommendation_2

- Claim: Use a key management system where possible.
- Claim type: recommendation
- Quotation:
  > use a key management system where possible
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The recommendation exactly preserves the explanation’s Anthropic-attributed guidance to use a key management system where possible.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q28_recommendation_3

- Claim: Never share keys or commit them.
- Claim type: recommendation
- Quotation:
  > never share keys or commit them
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The recommendation exactly matches the explanation’s Anthropic-attributed prohibition against sharing or committing keys.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q28_recommendation_4

- Claim: Scan repositories for secrets.
- Claim type: recommendation
- Quotation:
  > scan repositories for secrets
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The recommendation exactly matches the explanation’s Anthropic-attributed instruction to scan repositories for secrets.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q28_recommendation_5

- Claim: Revoke and replace the key found in history.
- Claim type: recommendation
- Quotation:
  > The key found in history should be revoked and replaced
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends revoking and replacing the historical key, fully supporting this practical guidance.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q28_recommendation_6

- Claim: Limit access to the workloads that need each key.
- Claim type: recommendation
- Quotation:
  > Access should be limited to the workloads that need each key.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly states that access should be limited to workloads needing each key, fully supporting this practical guidance.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Links

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q28_link_1

- Claim: Claude Help Center: API Key Best Practices – Securely Handling API Keys with environment Variables and Secrets — https://support.claude.com/en/articles/9767949-api-key-best-practices-keeping-your-keys-safe-and-secure#h_83ebfce234
- Claim type: fact
- Quotation:
  > https://support.claude.com/en/articles/9767949-api-key-best-practices-keeping-your-keys-safe-and-secure#h_83ebfce234
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The supplied reference exactly matches the claimed Claude Help Center URL and its environment-variables-and-secrets section anchor.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q28_link_2

- Claim: Claude Help Center: API Key Best Practices – Scan Repositories for Secrets — https://support.claude.com/en/articles/9767949-api-key-best-practices-keeping-your-keys-safe-and-secure#h_144cbc482a
- Claim type: fact
- Quotation:
  > https://support.claude.com/en/articles/9767949-api-key-best-practices-keeping-your-keys-safe-and-secure#h_144cbc482a
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The supplied reference exactly matches the claimed Claude Help Center URL and its repository-secret-scanning section anchor.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q28_link_3

- Claim: Claude Help Center: API Key Best Practices – Use a Secure Key Management System (KMS) — https://support.claude.com/en/articles/9767949-api-key-best-practices-keeping-your-keys-safe-and-secure#h_cb258390eb
- Claim type: fact
- Quotation:
  > https://support.claude.com/en/articles/9767949-api-key-best-practices-keeping-your-keys-safe-and-secure#h_cb258390eb
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The supplied reference exactly matches the claimed Claude Help Center URL and its secure key-management-system section anchor.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

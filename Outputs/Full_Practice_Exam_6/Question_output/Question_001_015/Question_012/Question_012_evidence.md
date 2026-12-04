# Question 12

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 95/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Agentic Engineering Concepts

Verdict: **SUPPORTED** (score 100/100)
Explanation: The verifier found no relevant entries or material omissions in this empty field.

No claim-level evidence records.


## Field: CS Concepts

Verdict: **SUPPORTED** (score 95/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q12_cs_concepts_1

- Claim: API key
- Claim type: fact
- Quotation:
  > A developer finds that a production Claude API key was committed to a public GitHub repository three days ago
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The exposed API key is the central credential whose compromise prompts the response.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q12_cs_concepts_2

- Claim: secrets manager
- Claim type: fact
- Quotation:
  > store that new key in a secrets manager for both services
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer specifies a secrets manager for securely storing the replacement key.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q12_cs_concepts_3

- Claim: version control
- Claim type: fact
- Quotation:
  > out of version control
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: The explanation identifies version control as a place where the replacement key should not be stored.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

## Field: Situation

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q12_situation_1

- Claim: A production Claude API key used by two customer-order services
- Claim type: fact
- Quotation:
  > The same key is used by two production services that handle customer orders.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question states that the production Claude API key is used by two services handling customer orders.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q12_situation_2

- Claim: was exposed in a public GitHub repository for three days
- Claim type: fact
- Quotation:
  > a production Claude API key was committed to a public GitHub repository three days ago
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question states that the key was committed to a public GitHub repository three days ago.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q12_situation_3

- Claim: shows usage from unfamiliar regions
- Claim type: fact
- Quotation:
  > the Console now shows usage from regions where the company runs no services
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The Console shows usage from regions where the company runs no services.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 4/4 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q12_solution_1

- Claim: Immediately revoke the exposed key in the Console
- Claim type: fact
- Quotation:
  > Revoke the exposed key in the Console immediately
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly calls for immediately revoking the exposed key in the Console.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q12_solution_2

- Claim: create a replacement key
- Claim type: fact
- Quotation:
  > create a replacement key
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly calls for creating a replacement key.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q12_solution_3

- Claim: store it in a secrets manager outside version control for both services
- Claim type: fact
- Quotation:
  > store that new key in a secrets manager for both services
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer specifies a secrets manager for both services, and the explanation specifies keeping the new key out of version control.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q12_solution_4

- Claim: outside version control
- Claim type: fact
- Quotation:
  > keep it in secure storage such as a secrets management system, out of version control
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly says to keep the new key out of version control.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q12_recommendations_1

- Claim: Immediately revoke a suspected compromised key in the Console, generate a new key, and keep it in secure storage such as a secrets management system, out of version control.
- Claim type: recommendation
- Quotation:
  > Anthropic's guidance for a suspected compromised key is to revoke it immediately in the Console, then generate a new key and keep it in secure storage such as a secrets management system, out of version control.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation attributes immediate revocation, key replacement, secure storage, and exclusion from version control to Anthropic's guidance.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q12_recommendations_2

- Claim: Move both services to the new key.
- Claim type: recommendation
- Quotation:
  > The two services then move to the new key.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly says both services should move to the new key after revocation.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q12_recommendations_3

- Claim: Afterward, investigate the activity and contact support if suspicious usage continues.
- Claim type: recommendation
- Quotation:
  > Afterward, the team can investigate the activity and contact support if suspicious usage continues.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation recommends investigating afterward and contacting support if suspicious usage continues.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Source Links

Deterministic extraction; no semantic score.
Question character range: [22954, 24947)

- [Claude Help Center: What should I do if I suspect my API key has been compromised?](https://support.claude.com/en/articles/8384961-what-should-i-do-if-i-suspect-my-api-key-has-been-compromised)
- [Claude Help Center: API Key Best Practices – Anthropic's Partnership with GitHub for API Key Protection](https://support.claude.com/en/articles/9767949-api-key-best-practices-keeping-your-keys-safe-and-secure#h_9689e97cd8)
- [Claude Help Center: API Key Best Practices – Securely Handling API Keys with environment Variables and Secrets](https://support.claude.com/en/articles/9767949-api-key-best-practices-keeping-your-keys-safe-and-secure#h_83ebfce234)

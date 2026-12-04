# Question 27

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Situation

Verdict: **SUPPORTED** (score 100/100)
Explanation: 1/1 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q27_situation_1

- Claim: A production API key bundled in a mobile application can be extracted and used to send requests from anywhere
- Claim type: fact
- Quotation:
  > A mobile application calls the Claude API directly from the device, with the production API key bundled inside the distributed app. A security researcher shows that the key can be extracted from the app package and used to send requests from anywhere.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly states that the bundled production API key was extracted and used to send requests from anywhere.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 3 claim(s) assessed; material field issue(s): The solution omits the explanation's backend rate limits and checks that restrict forwarded requests.
Issues:
- The solution omits the explanation's backend rate limits and checks that restrict forwarded requests.

### Claim q27_solution_1

- Claim: Revoke the exposed key
- Claim type: inference
- Quotation:
  > Revoke the exposed key, move Claude calls to a backend that authenticates users and holds a new key in managed secrets, and have the app call that backend
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly instructs the team to revoke the exposed key immediately.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q27_solution_2

- Claim: move Claude calls to a backend that authenticates users and holds a new key in managed secrets
- Claim type: inference
- Quotation:
  > move Claude calls to a backend that authenticates users and holds a new key in managed secrets
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends an authenticated backend that calls Claude and stores the new key in managed secrets.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q27_solution_3

- Claim: have the app call that backend
- Claim type: inference
- Quotation:
  > have the app call that backend
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly states that the app should call the team's backend.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: CS Concepts

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 5 claim(s) assessed; material field issue(s): The concepts omit revocation of the exposed key and the extractability of secrets bundled in client applications.
Issues:
- The concepts omit revocation of the exposed key and the extractability of secrets bundled in client applications.

### Claim q27_concept_1

- Claim: API key
- Claim type: fact
- Quotation:
  > the production API key bundled inside the distributed app
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question identifies the exposed production API key as the central security concern.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q27_concept_2

- Claim: backend
- Claim type: fact
- Quotation:
  > move Claude calls to a backend
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer directs the team to move Claude calls to a backend.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q27_concept_3

- Claim: authenticates users
- Claim type: fact
- Quotation:
  > a backend that authenticates users
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer specifies that the backend authenticates users.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q27_concept_4

- Claim: managed secrets
- Claim type: fact
- Quotation:
  > holds a new key in managed secrets
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer specifies holding the new key in managed secrets.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q27_concept_5

- Claim: rate limits
- Claim type: fact
- Quotation:
  > applies its own rate limits and checks
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation states that the backend applies its own rate limits.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Agentic Engineering Concepts

Verdict: **SUPPORTED** (score 100/100)
Explanation: The verifier found no relevant entries or material omissions in this empty field.

No claim-level evidence records.


## Field: Recommendations

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 3 claim(s) assessed; material field issue(s): The recommendations omit the explanation’s guidance that the backend apply its own rate limits and checks and forward only permitted requests.
Issues:
- The recommendations omit the explanation’s guidance that the backend apply its own rate limits and checks and forward only permitted requests.

### Claim q27_recommendation_1

- Claim: Do not distribute an API key to user devices.
- Claim type: recommendation
- Quotation:
  > an API key should not be distributed to user devices
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly says API keys should not be distributed to user devices.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q27_recommendation_2

- Claim: Revoke the exposed key right away.
- Claim type: recommendation
- Quotation:
  > The exposed key must also be revoked right away
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly calls for revoking the exposed key right away.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q27_recommendation_3

- Claim: Move Claude calls to a backend that authenticates users and holds a new key in managed secrets, and have the app call that backend.
- Claim type: recommendation
- Quotation:
  > move Claude calls to a backend that authenticates users and holds a new key in managed secrets, and have the app call that backend
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation directly recommends the same authenticated backend, managed secret storage, new key, and app-to-backend architecture.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Links

Verdict: **SUPPORTED** (score 95/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q27_link_1

- Claim: https://support.claude.com/en/articles/9767949-api-key-best-practices-keeping-your-keys-safe-and-secure#h_0a553c3465
- Claim type: fact
- Quotation:
  > Claude Help Center: API Key Best Practices – Never share your API key
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: The referenced section on never sharing API keys directly relates to preventing exposure of the production key in a distributed app.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

### Claim q27_link_2

- Claim: https://support.claude.com/en/articles/9767949-api-key-best-practices-keeping-your-keys-safe-and-secure#h_83ebfce234
- Claim type: fact
- Quotation:
  > Claude Help Center: API Key Best Practices – Securely Handling API Keys with environment Variables and Secrets
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: The referenced section on environment variables and secrets is directly relevant to storing the replacement key securely on the backend.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

### Claim q27_link_3

- Claim: https://support.claude.com/en/articles/8384961-what-should-i-do-if-i-suspect-my-api-key-has-been-compromised
- Claim type: fact
- Quotation:
  > Claude Help Center: What should I do if I suspect my API key has been compromised?
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The referenced article on suspected key compromise directly relates to responding to the extracted production key.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

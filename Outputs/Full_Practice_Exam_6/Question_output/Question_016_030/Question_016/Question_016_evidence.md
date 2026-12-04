# Question 16

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 90/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Agentic Engineering Concepts

Verdict: **SUPPORTED** (score 90/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q16_agentic_engineering_concepts_1

- Claim: hand off to an agent on request
- Claim type: fact
- Quotation:
  > hand off to an agent on request
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: The assistant transfers callers to a human agent upon request, an interaction between an AI system and people.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

### Claim q16_agentic_engineering_concepts_2

- Claim: conversation tests
- Claim type: fact
- Quotation:
  > evaluate behavior with conversation tests
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **90/100**
- Relevance explanation: The explanation uses conversation tests to evaluate the voice assistant's behavior, making them relevant to agent evaluation.
- Composite score: **90**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 90/100 meets the support threshold.

## Field: CS Concepts

Verdict: **SUPPORTED** (score 95/100)
Explanation: 10/10 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q16_cs_concepts_1

- Claim: functional requirements
- Claim type: fact
- Quotation:
  > functional requirements, which define what the assistant does
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The source identifies functional requirements as defining what the assistant does.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q16_cs_concepts_2

- Claim: infrastructure requirements
- Claim type: fact
- Quotation:
  > The architect must separate functional from infrastructure requirements.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly asks the architect to distinguish infrastructure requirements from functional requirements.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q16_cs_concepts_3

- Claim: Concurrency
- Claim type: fact
- Quotation:
  > Concurrency describes the load the system must sustain
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: Concurrency describes the system load that infrastructure must sustain.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q16_cs_concepts_4

- Claim: rate-limit tier
- Claim type: fact
- Quotation:
  > the rate-limit tier, capacity planning, and load testing before launch
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The source identifies the rate-limit tier as an infrastructure decision driven by concurrent calls.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q16_cs_concepts_5

- Claim: capacity planning
- Claim type: fact
- Quotation:
  > the rate-limit tier, capacity planning, and load testing before launch
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The source identifies capacity planning as necessary for handling concurrent calls.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q16_cs_concepts_6

- Claim: load testing
- Claim type: fact
- Quotation:
  > the rate-limit tier, capacity planning, and load testing before launch
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The source calls for load testing before launch to assess infrastructure capacity.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q16_cs_concepts_7

- Claim: request and token throughput
- Claim type: fact
- Quotation:
  > the rate-limit tier, request and token throughput, and capacity testing
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation identifies request and token throughput as capacity figures affected by concurrent calls.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q16_cs_concepts_8

- Claim: latency
- Claim type: fact
- Quotation:
  > handle capacity and latency in the platform design
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The source explicitly places latency in platform design and specifies a first-audio timing requirement.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q16_cs_concepts_9

- Claim: test cases
- Claim type: fact
- Quotation:
  > Each becomes a set of test cases
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: The explanation says functional requirements become test cases used to verify behavior.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

### Claim q16_cs_concepts_10

- Claim: monitoring
- Claim type: fact
- Quotation:
  > clear targets for monitoring once calls go live
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: The explanation calls for monitoring live calls against clear operational targets.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

## Field: Situation

Verdict: **SUPPORTED** (score 100/100)
Explanation: 1/1 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q16_situation_1

- Claim: A bank's phone-based voice assistant specification mixes functional and infrastructure requirements
- Claim type: fact
- Quotation:
  > A bank is specifying a phone-based voice assistant built on Claude. Stakeholder notes mix items such as "answer balance questions," "hand off to an agent on request," "first audio within 800 ms," and "handle 300 concurrent calls." The architect must separate functional from infrastructure requirements.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly describes a bank's phone-based voice assistant and stakeholder notes combining functional and infrastructure requirements.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q16_solution_1

- Claim: Classify answering balance questions and handing off on request as functional requirements
- Claim type: fact
- Quotation:
  > Answering balance questions and handing off on request are functional requirements, which define what the assistant does
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly classifies answering balance questions and handing off on request as functional requirements.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q16_solution_2

- Claim: handling 300 concurrent calls as an infrastructure requirement that drives the rate-limit tier, capacity planning, and load testing before launch
- Claim type: fact
- Quotation:
  > Handling 300 concurrent calls is an infrastructure requirement, which drives the rate-limit tier, capacity planning, and load testing before launch
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly classifies 300 concurrent calls as an infrastructure requirement driving the rate-limit tier, capacity planning, and prelaunch load testing.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **SUPPORTED** (score 100/100)
Explanation: 5/5 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q16_recommendations_1

- Claim: Translate 300 concurrent calls into requests and tokens per minute before launch.
- Claim type: recommendation
- Quotation:
  > Anthropic's rate limits are measured in requests and tokens per minute, so 300 concurrent calls must be translated into those figures before launch.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends translating 300 concurrent calls into requests and tokens per minute before launch.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q16_recommendations_2

- Claim: Plan and load test concurrency as an infrastructure requirement, and give the operations team clear monitoring targets.
- Claim type: recommendation
- Quotation:
  > Classifying it as infrastructure ensures it is planned and load tested rather than treated as a prompt or feature question. It also gives the operations team clear targets for monitoring once calls go live.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation connects infrastructure classification with planning, load testing, and operational monitoring targets.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q16_recommendations_3

- Claim: Turn the functional requirements into test cases for the correct account balance and a transfer whenever a caller asks for a person.
- Claim type: recommendation
- Quotation:
  > Each becomes a set of test cases: the right balance for the right account, and a transfer whenever a caller asks for a person.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation specifies test cases for the correct account balance and transfer when a caller requests a person.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q16_recommendations_4

- Claim: Keep functional requirements separate from infrastructure items, evaluate behavior with conversation tests, and address capacity and latency in the platform design.
- Claim type: recommendation
- Quotation:
  > Keeping them separate from infrastructure items lets the team evaluate behavior with conversation tests and handle capacity and latency in the platform design.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation recommends separating functional and infrastructure items, using conversation tests, and addressing capacity and latency in platform design.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q16_recommendations_5

- Claim: Give each requirement an owner and a way to verify it before launch.
- Claim type: recommendation
- Quotation:
  > Each requirement then has an owner and a way to verify it before launch.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation says each requirement should have an owner and a way to verify it before launch.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Source Links

Deterministic extraction; no semantic score.
Question character range: [31397, 34036)

- [Claude Platform documentation: Define success criteria and build evaluations – Common success criteria](https://platform.claude.com/docs/en/test-and-evaluate/define-success#common-success-criteria)
- [Claude Platform documentation: Rate limits – About rate limits](https://platform.claude.com/docs/en/api/rate-limits#about-rate-limits)
- [Claude Platform documentation: Reduce latency – How to measure latency](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-latency#how-to-measure-latency)

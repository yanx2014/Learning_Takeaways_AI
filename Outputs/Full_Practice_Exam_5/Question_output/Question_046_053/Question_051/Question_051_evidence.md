# Question 51

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Agentic Engineering Concepts

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 4 claim(s) assessed; material field issue(s): The field omits the agent-hosting model: one subprocess per session in its own container, with operations staff owning the runtime.
Issues:
- The field omits the agent-hosting model: one subprocess per session in its own container, with operations staff owning the runtime.

### Claim q51_agentic_engineering_concepts_1

- Claim: Claude Agent SDK
- Claim type: fact
- Quotation:
  > The Agent SDK runs inside a process the company operates
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The Claude Agent SDK is the agent runtime hosted in the company's cluster.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q51_agentic_engineering_concepts_2

- Claim: transcripts
- Claim type: fact
- Quotation:
  > mirror transcripts to durable storage with a SessionStore adapter
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: Transcripts preserve session context for interrupted migrations to resume.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q51_agentic_engineering_concepts_3

- Claim: SessionStore adapter
- Claim type: fact
- Quotation:
  > mirror transcripts to durable storage with a SessionStore adapter
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The SessionStore adapter mirrors agent session transcripts to durable storage for later resumption.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q51_agentic_engineering_concepts_4

- Claim: resumed by session ID
- Claim type: fact
- Quotation:
  > a migration can be resumed by session ID the next day, even on a different pod
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: Resuming by session ID restores an interrupted migration across time and potentially across pods.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: CS Concepts

Verdict: **SUPPORTED** (score 95/100)
Explanation: 9/9 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q51_cs_concepts_1

- Claim: Kubernetes cluster
- Claim type: fact
- Quotation:
  > an existing Kubernetes cluster
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The existing Kubernetes cluster provides the deployment environment for the agent runtime.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q51_cs_concepts_2

- Claim: private package mirrors
- Claim type: fact
- Quotation:
  > private package mirrors
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: Private package mirrors are cluster infrastructure available to the hosted runtime.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

### Claim q51_cs_concepts_3

- Claim: custom observability sidecars
- Claim type: fact
- Quotation:
  > custom observability sidecars
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: Custom observability sidecars are general container infrastructure provided by the cluster.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

### Claim q51_cs_concepts_4

- Claim: internal identity controls
- Claim type: fact
- Quotation:
  > internal identity controls
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: Internal identity controls are general access-control infrastructure provided by the cluster.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

### Claim q51_cs_concepts_5

- Claim: subprocess
- Claim type: fact
- Quotation:
  > Each session runs as a subprocess
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: A subprocess is the general operating-system mechanism used to run each session.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q51_cs_concepts_6

- Claim: container
- Claim type: fact
- Quotation:
  > one subprocess per session in its own container
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: A container isolates the subprocess for each session.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q51_cs_concepts_7

- Claim: local disk
- Claim type: fact
- Quotation:
  > its transcript on local disk
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: Local disk stores each session transcript but may be lost when its container restarts or is rescheduled.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q51_cs_concepts_8

- Claim: durable storage
- Claim type: fact
- Quotation:
  > mirror transcripts to durable storage
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: Durable storage preserves mirrored transcripts beyond the lifetime of a container.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q51_cs_concepts_9

- Claim: restart or rescheduling
- Claim type: fact
- Quotation:
  > that disk is lost on restart or rescheduling
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: Restart or rescheduling describes lifecycle events that can cause loss of container-local disk.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

## Field: Situation

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 3 claim(s) assessed; material field issue(s): The situation omits that the existing cluster provides private package mirrors, custom observability sidecars, and internal identity controls, which motivate hosting the agent there.
Issues:
- The situation omits that the existing cluster provides private package mirrors, custom observability sidecars, and internal identity controls, which motivate hosting the agent there.

### Claim q51_situation_1

- Claim: An engineering company must run its code-migration agent in its existing Kubernetes cluster
- Claim type: fact
- Quotation:
  > An engineering company must run its code-migration agent inside an existing Kubernetes cluster
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly requires running the company's code-migration agent inside its existing Kubernetes cluster.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q51_situation_2

- Claim: operations owning the runtime
- Claim type: fact
- Quotation:
  > Operations staff must own the runtime
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly states that operations staff must own the runtime.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q51_situation_3

- Claim: users need to resume interrupted migrations the next day
- Claim type: fact
- Quotation:
  > users expect to resume interrupted migrations the next day
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question states that users expect to resume interrupted migrations the next day.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 5/5 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q51_solution_1

- Claim: Host the Claude Agent SDK in the company's Kubernetes cluster
- Claim type: fact
- Quotation:
  > Host the Claude Agent SDK in the company's cluster
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer specifies hosting the Claude Agent SDK in the company's cluster, identified as Kubernetes in the question.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q51_solution_2

- Claim: operations owning the runtime
- Claim type: fact
- Quotation:
  > operations owns the runtime
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly states that operations owns the runtime.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q51_solution_3

- Claim: one subprocess per session in its own container
- Claim type: fact
- Quotation:
  > one subprocess per session in its own container
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly specifies one subprocess per session in its own container.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q51_solution_4

- Claim: mirror transcripts to durable storage with a SessionStore adapter
- Claim type: fact
- Quotation:
  > mirror transcripts to durable storage with a SessionStore adapter
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly calls for mirroring transcripts to durable storage with a SessionStore adapter.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q51_solution_5

- Claim: migrations can be resumed by session ID the next day, even on a different pod
- Claim type: fact
- Quotation:
  > a migration can be resumed by session ID the next day, even on a different pod.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation states that a migration can resume by session ID the next day, even on a different pod.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q51_recommendations_1

- Claim: Host the Claude Agent SDK in the company's cluster, one subprocess per session in its own container.
- Claim type: recommendation
- Quotation:
  > Host the Claude Agent SDK in the company's cluster, one subprocess per session in its own container, and mirror transcripts to durable storage with a SessionStore adapter for resume
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends hosting the SDK in the company's cluster with one subprocess per session in its own container.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q51_recommendations_2

- Claim: Mirror transcripts to durable storage with a SessionStore adapter for resume.
- Claim type: recommendation
- Quotation:
  > the hosting guidance is to mirror transcripts to durable storage with a SessionStore adapter.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation recommends mirroring transcripts to durable storage with a SessionStore adapter so interrupted migrations can resume.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Source Links

Deterministic extraction; no semantic score.
Question character range: [101831, 103679)

- [Claude Code documentation: Hosting the Agent SDK – The subprocess model](https://code.claude.com/docs/en/agent-sdk/hosting#the-subprocess-model)
- [Claude Code documentation: Hosting the Agent SDK – Session and state persistence](https://code.claude.com/docs/en/agent-sdk/hosting#session-and-state-persistence)
- [Claude Code documentation: Persist sessions to external storage – Resume from the store](https://code.claude.com/docs/en/agent-sdk/session-storage#resume-from-the-store)

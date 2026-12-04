# Question 45

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Situation

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 2 claim(s) assessed; material field issue(s): The situation omits that an approved Claude API endpoint already meets the company's inference-location requirements, which frames the remaining hosting decision.
Issues:
- The situation omits that an approved Claude API endpoint already meets the company's inference-location requirements, which frames the remaining hosting decision.

### Claim q45_situation_policy

- Claim: Company policy requires the agent runtime, its shell, and its working files to stay inside the company's Azure subscription
- Claim type: fact
- Quotation:
  > Company policy also requires the agent runtime, its shell, and its working files to stay inside the company's Azure subscription.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The quotation exactly states the company's Azure requirements for the runtime, shell, and working files.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q45_situation_preference

- Claim: engineers prefer an Anthropic-hosted runtime
- Claim type: fact
- Quotation:
  > Engineers would prefer an Anthropic-hosted runtime to launch quickly without managing infrastructure.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The quotation explicitly states that engineers prefer an Anthropic-hosted runtime.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q45_solution_host

- Claim: Self-host the agent runtime and working files in the company's Azure subscription
- Claim type: fact
- Quotation:
  > Self-host the agent runtime and working files in the company's Azure subscription, automate provisioning and routine maintenance to reduce overhead, and use the approved Claude endpoint for inference
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly requires hosting the agent runtime and working files in the company's Azure subscription.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q45_solution_automation

- Claim: automate provisioning and routine maintenance to reduce overhead
- Claim type: fact
- Quotation:
  > Self-host the agent runtime and working files in the company's Azure subscription, automate provisioning and routine maintenance to reduce overhead, and use the approved Claude endpoint for inference
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly recommends automating provisioning and routine maintenance to reduce overhead.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q45_solution_inference

- Claim: use the approved Claude endpoint for inference
- Claim type: fact
- Quotation:
  > Self-host the agent runtime and working files in the company's Azure subscription, automate provisioning and routine maintenance to reduce overhead, and use the approved Claude endpoint for inference
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly directs inference calls to the approved Claude endpoint.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: CS Concepts

Verdict: **SUPPORTED** (score 100/100)
Explanation: 6/6 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q45_cs_subprocess

- Claim: subprocess
- Claim type: fact
- Quotation:
  > With the Agent SDK, the agent runs as a subprocess that owns the shell, the working directory, and the session transcripts on local disk.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly says the agent runs as a subprocess.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q45_cs_shell

- Claim: shell
- Claim type: fact
- Quotation:
  > With the Agent SDK, the agent runs as a subprocess that owns the shell, the working directory, and the session transcripts on local disk.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly identifies the shell as owned by the agent subprocess.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q45_cs_directory

- Claim: working directory
- Claim type: fact
- Quotation:
  > With the Agent SDK, the agent runs as a subprocess that owns the shell, the working directory, and the session transcripts on local disk.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly identifies the working directory as owned by the agent subprocess.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q45_cs_disk

- Claim: local disk
- Claim type: fact
- Quotation:
  > With the Agent SDK, the agent runs as a subprocess that owns the shell, the working directory, and the session transcripts on local disk.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly places session transcripts on local disk.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q45_cs_container

- Claim: container
- Claim type: fact
- Quotation:
  > Hosting that container in Azure keeps execution and files in place, while model calls still go to the approved endpoint.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly discusses hosting the container in Azure.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q45_cs_inference

- Claim: inference
- Claim type: fact
- Quotation:
  > Self-host the agent runtime and working files in the company's Azure subscription, automate provisioning and routine maintenance to reduce overhead, and use the approved Claude endpoint for inference
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly specifies using the approved Claude endpoint for inference.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Agentic Engineering Concepts

Verdict: **SUPPORTED** (score 100/100)
Explanation: 4/4 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q45_agent_runtime

- Claim: agent runtime
- Claim type: fact
- Quotation:
  > Self-host the agent runtime and working files in the company's Azure subscription, automate provisioning and routine maintenance to reduce overhead, and use the approved Claude endpoint for inference
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly identifies the agent runtime as the component to self-host in the company's Azure subscription.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q45_agent_sdk

- Claim: Agent SDK
- Claim type: fact
- Quotation:
  > With the Agent SDK, the agent runs as a subprocess that owns the shell, the working directory, and the session transcripts on local disk.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly names the Agent SDK and describes its subprocess execution model.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q45_agent_transcripts

- Claim: session transcripts
- Claim type: fact
- Quotation:
  > With the Agent SDK, the agent runs as a subprocess that owns the shell, the working directory, and the session transcripts on local disk.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly identifies session transcripts as local files owned by the agent subprocess.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q45_agent_harness

- Claim: agent harness
- Claim type: fact
- Quotation:
  > This does not mean hosting Claude's model in Azure; only the agent harness runs there.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly identifies the agent harness as running in Azure, distinct from hosting the model.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **SUPPORTED** (score 100/100)
Explanation: 1/1 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q45_recommendation

- Claim: Self-host the agent runtime and working files in the company's Azure subscription, automate provisioning and routine maintenance to reduce overhead, and use the approved Claude endpoint for inference
- Claim type: recommendation
- Quotation:
  > Self-host the agent runtime and working files in the company's Azure subscription, automate provisioning and routine maintenance to reduce overhead, and use the approved Claude endpoint for inference
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The recommendation exactly matches the explanation and correctly identifies self-hosting in Azure, automated maintenance, and the approved inference endpoint.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Links

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 2 claim(s) assessed; material field issue(s): The field omits the Auth and secrets link included in the question extraction.
Issues:
- The field omits the Auth and secrets link included in the question extraction.

### Claim q45_link_subprocess

- Claim: https://code.claude.com/docs/en/agent-sdk/hosting#the-subprocess-model
- Claim type: fact
- Quotation:
  > https://code.claude.com/docs/en/agent-sdk/hosting#the-subprocess-model
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The supplied URL exactly matches the subprocess-model reference in the question extraction.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q45_link_provision

- Claim: https://code.claude.com/docs/en/agent-sdk/hosting#provision-the-container
- Claim type: fact
- Quotation:
  > https://code.claude.com/docs/en/agent-sdk/hosting#provision-the-container
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The supplied URL exactly matches the container-provisioning reference in the question extraction.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

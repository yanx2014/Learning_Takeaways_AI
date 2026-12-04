# Question 28

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 95/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Agentic Engineering Concepts

Verdict: **SUPPORTED** (score 95/100)
Explanation: 6/6 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q28_agentic_engineering_concepts_1

- Claim: MCP server
- Claim type: fact
- Quotation:
  > A document platform is building an MCP server.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly concerns designing an MCP server for model-accessible documents and updates.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q28_agentic_engineering_concepts_2

- Claim: resources
- Claim type: fact
- Quotation:
  > Resources are passive data sources that give read-only context, and the host application decides how to include them.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: Resources provide documents as context that the host application can include for Claude.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q28_agentic_engineering_concepts_3

- Claim: read-only context
- Claim type: fact
- Quotation:
  > Resources are passive data sources that give read-only context, and the host application decides how to include them.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: Read-only context describes how catalog documents are supplied to Claude without exposing updates through resources.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q28_agentic_engineering_concepts_4

- Claim: tool
- Claim type: fact
- Quotation:
  > Updating a document is an action, which makes it a tool: a function the model can call with parameters defined by an input schema.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The document update is exposed as a tool that the model can call.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q28_agentic_engineering_concepts_5

- Claim: human in the loop
- Claim type: fact
- Quotation:
  > The MCP specification says there should always be a human in the loop with the ability to deny tool invocations, which is how each update gets confirmed before it runs.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: A person can deny each tool invocation, providing the required confirmation before updates run.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q28_agentic_engineering_concepts_6

- Claim: resource subscriptions
- Claim type: fact
- Quotation:
  > Expose each catalog document as a resource with a URI that clients can list and read, and support resource subscriptions so that clients learn when documents change during the day
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: Resource subscriptions notify clients of changes to documents available as model context.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

## Field: CS Concepts

Verdict: **SUPPORTED** (score 95/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q28_cs_concepts_1

- Claim: URI
- Claim type: fact
- Quotation:
  > a resource with a URI that clients can list and read
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The source identifies a URI as the address clients use to list and read each document resource.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q28_cs_concepts_2

- Claim: input schema
- Claim type: fact
- Quotation:
  > parameters defined by an input schema
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The source explicitly uses an input schema to define parameters for document update calls.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q28_cs_concepts_3

- Claim: polling
- Claim type: fact
- Quotation:
  > instead of polling for updates during the day
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: The explanation names polling as an alternative to receiving change notifications.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

## Field: Situation

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q28_situation_1

- Claim: A document platform needs a browsable, changing read-only catalog for Claude’s context
- Claim type: fact
- Quotation:
  > Users must browse a read-only catalog of documents that Claude can read as context and that changes during the day.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly describes a browsable, changing read-only document catalog that Claude can read as context.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q28_situation_2

- Claim: document updates confirmed individually by a person
- Claim type: fact
- Quotation:
  > Claude must also be able to update a selected document, but only after a person confirms each update.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question requires a person to confirm each update Claude makes to a selected document.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 5/5 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q28_solution_1

- Claim: Expose each catalog document as a resource with a URI that clients can list and read
- Claim type: fact
- Quotation:
  > Expose each catalog document as a resource with a URI that clients can list and read
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly specifies a resource with a URI for each catalog document that clients can list and read.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q28_solution_2

- Claim: support resource subscriptions so clients learn when documents change during the day
- Claim type: fact
- Quotation:
  > support resource subscriptions so that clients learn when documents change during the day
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly recommends resource subscriptions to notify clients when documents change during the day.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q28_solution_3

- Claim: expose document updates as a tool with a clear input schema
- Claim type: fact
- Quotation:
  > Expose document updates as a tool with a clear input schema
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly recommends exposing document updates as a tool with a clear input schema.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q28_solution_4

- Claim: relying on the host to show each update call to a person who can deny it before it runs
- Claim type: fact
- Quotation:
  > rely on the host to show each update call to a person who can deny it
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer relies on the host showing each update call to a person who can deny it.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q28_solution_5

- Claim: before it runs
- Claim type: fact
- Quotation:
  > each update gets confirmed before it runs
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation states that each update is confirmed before it runs.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q28_recommendations_1

- Claim: Expose each catalog document as a resource with a URI that clients can list and read, and support resource subscriptions so that clients learn when documents change during the day.
- Claim type: recommendation
- Quotation:
  > Expose each catalog document as a resource with a URI that clients can list and read, and support resource subscriptions so that clients learn when documents change during the day
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends browsable URI-addressed resources and subscriptions to notify clients of document changes.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q28_recommendations_2

- Claim: Expose document updates as a tool with a clear input schema, and rely on the host to show each update call to a person who can deny it.
- Claim type: recommendation
- Quotation:
  > Expose document updates as a tool with a clear input schema, and rely on the host to show each update call to a person who can deny it
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends an update tool with an input schema and host-mediated human review that permits denial.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Source Links

Deterministic extraction; no semantic score.
Question character range: [53207, 55497)

- [Model Context Protocol: Understanding MCP servers – Core server features](https://modelcontextprotocol.io/docs/learn/server-concepts#core-server-features)
- [Model Context Protocol: Resources – Subscriptions](https://modelcontextprotocol.io/specification/2025-11-25/server/resources#subscriptions)
- [Model Context Protocol: Tools – User interaction model](https://modelcontextprotocol.io/specification/2025-11-25/server/tools#user-interaction-model)

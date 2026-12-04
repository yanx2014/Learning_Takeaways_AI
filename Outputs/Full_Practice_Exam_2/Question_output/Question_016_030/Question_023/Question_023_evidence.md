# Question 23

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 75/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Agentic Engineering Concepts

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 6 claim(s) assessed; material field issue(s): The tool() helper in TypeScript is an omitted source term for defining custom tools. The full tool naming pattern, mcp__ followed by the server key and tool name, is omitted.
Issues:
- The tool() helper in TypeScript is an omitted source term for defining custom tools.
- The full tool naming pattern, mcp__ followed by the server key and tool name, is omitted.

### Claim q23_agentic_engineering_concepts_1

- Claim: custom tools
- Claim type: fact
- Quotation:
  > The Agent SDK supports custom tools that run in-process.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: Custom tools let the agent call the agency's existing functions in-process.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q23_agentic_engineering_concepts_2

- Claim: @tool decorator
- Claim type: fact
- Quotation:
  > Each tool is defined with the @tool decorator in Python
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The Python @tool decorator defines each function as an agent tool.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q23_agentic_engineering_concepts_3

- Claim: create_sdk_mcp_server
- Claim type: fact
- Quotation:
  > The tools are wrapped in an SDK MCP server with create_sdk_mcp_server and passed through the mcp_servers option.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: create_sdk_mcp_server wraps the tools in an SDK MCP server for the agent.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q23_agentic_engineering_concepts_4

- Claim: mcp_servers
- Claim type: fact
- Quotation:
  > The tools are wrapped in an SDK MCP server with create_sdk_mcp_server and passed through the mcp_servers option.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The mcp_servers option passes the tool server to the agent.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q23_agentic_engineering_concepts_5

- Claim: allowed tools
- Claim type: fact
- Quotation:
  > Listing those names in allowed tools lets approved calls run without a permission prompt.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: Listing tool names in allowed tools permits approved calls without a permission prompt.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q23_agentic_engineering_concepts_6

- Claim: permission prompt
- Claim type: fact
- Quotation:
  > Listing those names in allowed tools lets approved calls run without a permission prompt.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The permission prompt is the approval interaction that allowed tool calls bypass.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: CS Concepts

Verdict: **SUPPORTED** (score 90/100)
Explanation: 5/5 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q23_cs_concepts_1

- Claim: in-process
- Claim type: fact
- Quotation:
  > The Agent SDK supports custom tools that run in-process.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: In-process describes the general computing concept of functions running within the same process, an explicit implementation requirement.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

### Claim q23_cs_concepts_2

- Claim: input schema
- Claim type: fact
- Quotation:
  > Each tool is defined with the @tool decorator in Python, or the tool() helper in TypeScript, with a name, a description, an input schema, and an async handler.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: The input schema specifies the structure of tool inputs, a general data validation concept.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

### Claim q23_cs_concepts_3

- Claim: async handler
- Claim type: fact
- Quotation:
  > Each tool is defined with the @tool decorator in Python, or the tool() helper in TypeScript, with a name, a description, an input schema, and an async handler.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: The async handler is a general asynchronous programming mechanism used to implement each tool.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

### Claim q23_cs_concepts_4

- Claim: validated arguments
- Claim type: fact
- Quotation:
  > The handler receives validated arguments, so the agency's functions get correctly typed input.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: Validated arguments describe input validation performed before the handler receives its arguments.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

### Claim q23_cs_concepts_5

- Claim: correctly typed input
- Claim type: fact
- Quotation:
  > The handler receives validated arguments, so the agency's functions get correctly typed input.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **90/100**
- Relevance explanation: Correctly typed input describes a general type-related property of the arguments passed to agency functions.
- Composite score: **90**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 90/100 meets the support threshold.

## Field: Situation

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q23_situation_1

- Claim: A public-sector assistant must look up permit status and tax balances using existing Python services
- Claim type: fact
- Quotation:
  > A public-sector assistant built on the Python Claude Agent SDK must look up permit status and tax balances by calling functions in the agency's existing Python services.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly requires a public-sector assistant to retrieve permit status and tax balances using existing Python services.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q23_situation_2

- Claim: in the same process
- Claim type: fact
- Quotation:
  > The functions should run in the same process as the agent
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly states that the functions should run in the same process as the agent.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q23_situation_3

- Claim: without permission prompts for approved calls
- Claim type: fact
- Quotation:
  > approved calls should run without permission prompts
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly states that approved calls should run without permission prompts.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **NEEDS_HUMAN_REVIEW** (score 75/100)
Explanation: 4/5 claims supported; 1 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q23_solution_1

- Claim: Define each Python function with the @tool decorator, including a name, description, input schema, and async handler
- Claim type: fact
- Quotation:
  > Each tool is defined with the @tool decorator in Python, or the tool() helper in TypeScript, with a name, a description, an input schema, and an async handler.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation specifies the Python decorator and all four tool definition elements.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q23_solution_2

- Claim: wrap the tools in create_sdk_mcp_server, pass the server through mcp_servers
- Claim type: fact
- Quotation:
  > The tools are wrapped in an SDK MCP server with create_sdk_mcp_server and passed through the mcp_servers option.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly specifies wrapping the tools and passing the server through the named option.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q23_solution_3

- Claim: list their full names, following mcp__ plus the server key and tool name, in allowed tools
- Claim type: fact
- Quotation:
  > Each tool's full name follows the pattern mcp__ followed by the server key and tool name.
  > 
  > Listing those names in allowed tools lets approved calls run without a permission prompt.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation specifies the full naming pattern and listing the names in allowed tools.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q23_solution_4

- Claim: approved in-process calls run without a permission prompt
- Claim type: fact
- Quotation:
  > The Agent SDK supports custom tools that run in-process.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **75/100**
- Relevance explanation: This quotation supports in-process custom tools, while the separate permission-prompt claim is supported elsewhere in the explanation.
- Composite score: **75**/100
- Final verdict: **NEEDS_HUMAN_REVIEW**
- Final explanation: Exact quotation match; semantic relevance 75/100 requires human review.

### Claim q23_solution_5

- Claim: approved in-process calls run without a permission prompt
- Claim type: fact
- Quotation:
  > Listing those names in allowed tools lets approved calls run without a permission prompt.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **90/100**
- Relevance explanation: This quotation supports prompt-free approved calls; the explanation separately establishes that the custom tools run in-process.
- Composite score: **90**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 90/100 meets the support threshold.

## Field: Recommendations

Verdict: **SUPPORTED** (score 100/100)
Explanation: 1/1 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q23_recommendations_1

- Claim: Define each function with the @tool decorator, wrap them in create_sdk_mcp_server, pass that server through mcp_servers, and list the tool names in allowed tools
- Claim type: recommendation
- Quotation:
  > Define each function with the @tool decorator, wrap them in create_sdk_mcp_server, pass that server through mcp_servers, and list the tool names in allowed tools
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends this Python tool registration and permission configuration for the stated in-process assistant.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Source Links

Deterministic extraction; no semantic score.
Question character range: [43478, 45314)

- [Claude Code documentation: Give Claude custom tools – Create a custom tool](https://code.claude.com/docs/en/agent-sdk/custom-tools#create-a-custom-tool)
- [Claude Code documentation: Give Claude custom tools – Call a custom tool](https://code.claude.com/docs/en/agent-sdk/custom-tools#call-a-custom-tool)
- [Claude Code documentation: Give Claude custom tools – Quick reference](https://code.claude.com/docs/en/agent-sdk/custom-tools#quick-reference)

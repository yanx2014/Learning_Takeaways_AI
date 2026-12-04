# Question 15

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 85/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Situation

Verdict: **SUPPORTED** (score 100/100)
Explanation: 1/1 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q15_situation_1

- Claim: A Messages API backend needs Claude to access only two read-only tools on a remote MCP server running over Streamable HTTP behind OAuth, without the team implementing an MCP client.
- Claim type: fact
- Quotation:
  > A backend service built on the Messages API must let Claude call tools from the company's remote MCP server, which runs over Streamable HTTP behind OAuth. The team does not want to implement an MCP client, and Claude should see only the two read-only tools the service needs.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The claim accurately restates the question’s backend, server transport, OAuth, tool restriction, and no-client-implementation requirements.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q15_solution_1

- Claim: Add the server to the request's mcp_servers with its HTTPS URL and an OAuth token the service obtains and refreshes
- Claim type: fact
- Quotation:
  > Add the server to the request's mcp_servers with its HTTPS URL and an OAuth token the service obtains and refreshes, and use an mcp_toolset that enables only the two tools
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly specifies the HTTPS server entry and an OAuth token obtained and refreshed by the service.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q15_solution_2

- Claim: use an mcp_toolset that defaults to disabled and enables only the two tools
- Claim type: fact
- Quotation:
  > An mcp_toolset that sets the default to disabled and enables only specific tools acts as an allowlist, so Claude sees only the two read-only tools.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly describes disabling tools by default and enabling only the two required read-only tools.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: CS Concepts

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 4 claim(s) assessed; material field issue(s): The field omits the Model Context Protocol (MCP), the central protocol underlying the remote server and connector.
Issues:
- The field omits the Model Context Protocol (MCP), the central protocol underlying the remote server and connector.

### Claim q15_cs_1

- Claim: HTTPS
- Claim type: fact
- Quotation:
  > Each entry in mcp_servers has a URL that must use HTTPS, a name, and an optional authorization_token.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly requires HTTPS for the MCP server URL.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q15_cs_2

- Claim: OAuth
- Claim type: fact
- Quotation:
  > API consumers handle the OAuth flow and refresh the token themselves.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly describes the consumer's responsibility for the OAuth flow and token refresh.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q15_cs_3

- Claim: allowlist
- Claim type: fact
- Quotation:
  > An mcp_toolset that sets the default to disabled and enables only specific tools acts as an allowlist, so Claude sees only the two read-only tools.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly identifies selective tool enablement as an allowlist.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q15_cs_4

- Claim: Streamable HTTP
- Claim type: fact
- Quotation:
  > A backend service built on the Messages API must let Claude call tools from the company's remote MCP server, which runs over Streamable HTTP behind OAuth.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly states that the remote MCP server uses Streamable HTTP.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Agentic Engineering Concepts

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 6 claim(s) assessed; material field issue(s): The field omits OAuth token acquisition and refresh, Streamable HTTP, and the tool allowlist configuration central to the solution.
Issues:
- The field omits OAuth token acquisition and refresh, Streamable HTTP, and the tool allowlist configuration central to the solution.

### Claim q15_agent_1

- Claim: Messages API
- Claim type: fact
- Quotation:
  > The MCP connector lets the Messages API connect to remote MCP servers without implementing an MCP client.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation identifies the Messages API as the interface using the MCP connector.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q15_agent_2

- Claim: MCP connector
- Claim type: fact
- Quotation:
  > The MCP connector lets the Messages API connect to remote MCP servers without implementing an MCP client.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly identifies the MCP connector as the mechanism for connecting remote servers.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q15_agent_3

- Claim: MCP client
- Claim type: fact
- Quotation:
  > The MCP connector lets the Messages API connect to remote MCP servers without implementing an MCP client.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation states that the connector avoids the need to implement an MCP client.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q15_agent_4

- Claim: mcp_servers
- Claim type: fact
- Quotation:
  > Each entry in mcp_servers has a URL that must use HTTPS, a name, and an optional authorization_token.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation identifies mcp_servers as the request configuration containing server entries.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q15_agent_5

- Claim: authorization_token
- Claim type: fact
- Quotation:
  > Each entry in mcp_servers has a URL that must use HTTPS, a name, and an optional authorization_token.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation identifies authorization_token as an optional field in each server entry.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q15_agent_6

- Claim: mcp_toolset
- Claim type: fact
- Quotation:
  > An mcp_toolset that sets the default to disabled and enables only specific tools acts as an allowlist, so Claude sees only the two read-only tools.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation identifies mcp_toolset as the mechanism for enabling only the selected tools.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q15_rec_1

- Claim: Add the server to the request's mcp_servers with its HTTPS URL and an OAuth token the service obtains and refreshes.
- Claim type: recommendation
- Quotation:
  > Add the server to the request's mcp_servers with its HTTPS URL and an OAuth token the service obtains and refreshes, and use an mcp_toolset that enables only the two tools
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation directly recommends the HTTPS server configuration and says API consumers obtain and refresh the OAuth token.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q15_rec_2

- Claim: Use an mcp_toolset that sets the default to disabled and enables only the two read-only tools.
- Claim type: recommendation
- Quotation:
  > An mcp_toolset that sets the default to disabled and enables only specific tools acts as an allowlist, so Claude sees only the two read-only tools.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation directly recommends disabling tools by default and enabling only the two required read-only tools.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Links

Verdict: **NEEDS_HUMAN_REVIEW** (score 85/100)
Explanation: 2/3 claims supported; 1 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q15_link_1

- Claim: Claude Platform documentation: MCP connector – MCP server configuration: https://platform.claude.com/docs/en/agents-and-tools/mcp-connector#mcp-server-configuration
- Claim type: fact
- Quotation:
  > https://platform.claude.com/docs/en/agents-and-tools/mcp-connector#mcp-server-configuration
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The referenced server configuration section directly relates to adding the remote MCP server and its authorization token.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q15_link_2

- Claim: Claude Platform documentation: MCP connector – Allowlist: enable only specific tools: https://platform.claude.com/docs/en/agents-and-tools/mcp-connector#allowlist-enable-only-specific-tools
- Claim type: fact
- Quotation:
  > https://platform.claude.com/docs/en/agents-and-tools/mcp-connector#allowlist-enable-only-specific-tools
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The referenced allowlist section directly relates to enabling only the two required tools.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q15_link_3

- Claim: Claude Platform documentation: MCP connector – Limitations: https://platform.claude.com/docs/en/agents-and-tools/mcp-connector#limitations
- Claim type: fact
- Quotation:
  > https://platform.claude.com/docs/en/agents-and-tools/mcp-connector#limitations
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **85/100**
- Relevance explanation: The referenced limitations section is relevant to assessing whether the connector fits the described service and transport.
- Composite score: **85**/100
- Final verdict: **NEEDS_HUMAN_REVIEW**
- Final explanation: Exact quotation match; semantic relevance 85/100 requires human review.

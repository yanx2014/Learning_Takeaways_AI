# Full complete takeaways — Full_Practice_Exam_1

# Question 1

## Situation

After roughly 28 calls, a Claude engineering agent’s responses lose focus and overlook repair constraints set early in the task as raw search and test output piles up.

Verification: **SUPPORTED** (100/100)

## Solution

Apply tool-output pruning or compaction that preserves the current objective, repair constraints, and unresolved findings, including their supporting evidence, while reducing older material that no longer supports the investigation.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- current objective
- repair constraints
- unresolved findings
- structured note-taking
- subagents
- tool-output pruning
- compaction
- context windows
- tool result clearing

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Apply tool-output pruning or compaction while preserving the current objective, repair constraints, unresolved findings, and their supporting evidence, and reduce older material that no longer supports the investigation. | `PRACTICAL_GUIDANCE` |
| Use compaction, structured note-taking, and subagents. | `ANTHROPIC_RECOMMENDATION` |
| Ensure the summary explicitly keeps the repair constraints. | `ANTHROPIC_RECOMMENDATION` |
| Test the policy on traces where an early constraint matters late. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Compaction – Choose how to compact](https://platform.claude.com/docs/en/build-with-claude/compaction#choose-how-to-compact) (source: references)
- [Anthropic Engineering: Effective context engineering for AI agents – Context engineering for long-horizon tasks](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents#context-engineering-for-long-horizon-tasks) (source: references)
- [Claude Platform documentation: Context editing – Combining strategies](https://platform.claude.com/docs/en/build-with-claude/context-editing#combining-strategies) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_001_evidence.json](Question_output/Question_001_002/Question_001/Question_001_evidence.json)
- [Question_001_takeaways.md](Question_output/Question_001_002/Question_001/Question_001_takeaways.md)
- [Question_001_evidence.md](Question_output/Question_001_002/Question_001/Question_001_evidence.md)

# Question 2

## Situation

A customer-service agent runs long sessions with many CRM searches and recently quoted a customer's superseded account status from an old search result still in context even though a newer result showed the current status.

Verification: **SUPPORTED** (100/100)

## Solution

Run account-status lookups in a subagent with its own context window and return only the verified current status and its source to the main agent's conversation; clear older CRM tool results with context editing once the context passes a set token threshold, but only after the agent has saved the verified current facts it still needs to a memory file.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- token threshold
- placeholders

Historical verification of previous classification: Verification: **SUPPORTED** (96/100)

## Agentic Engineering Concepts

- context editing
- subagent
- memory file
- context window

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Write the verified current facts to a memory file before clearing older tool results. | `PRACTICAL_GUIDANCE` |
| Use subagents with clean context and return condensed results so the main agent never sees superseded statuses. | `ANTHROPIC_RECOMMENDATION` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Context editing – Tool result clearing](https://platform.claude.com/docs/en/build-with-claude/context-editing#tool-result-clearing) (source: references)
- [Anthropic Engineering: Effective context engineering for AI agents – Context engineering for long-horizon tasks](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents#context-engineering-for-long-horizon-tasks) (source: references)
- [Claude Platform documentation: Context editing – Using with the memory tool](https://platform.claude.com/docs/en/build-with-claude/context-editing#using-with-the-memory-tool) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_002_evidence.json](Question_output/Question_001_002/Question_002/Question_002_evidence.json)
- [Question_002_takeaways.md](Question_output/Question_001_002/Question_002/Question_002_takeaways.md)
- [Question_002_evidence.md](Question_output/Question_001_002/Question_002/Question_002_evidence.md)

# Question 3

## Situation

An Agent SDK agent calls an MCP tool that returns full audit logs as plain text, but the result is replaced by a message naming a file path, raising concern about data loss while the agent needs each roughly 40,000-token log in full.

Verification: **SUPPORTED** (100/100)

## Solution

Nothing is lost because a successful text result over the token limit is saved to a file the agent can read; a 40,000-token log far exceeds the 50,000-character inline threshold, but the server can keep it inline by declaring anthropic/maxResultSizeChars in the tool's metadata up to 500,000 characters, which applies to text content independently of MAX_MCP_OUTPUT_TOKENS.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- plain text
- file path

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- Agent SDK
- MCP tool
- MCP output limits
- anthropic/maxResultSizeChars
- MAX_MCP_OUTPUT_TOKENS

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| No recommendations identified. | N/A |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: MCP in the SDK – Tool output exceeds maximum allowed tokens](https://code.claude.com/docs/en/agent-sdk/mcp#tool-output-exceeds-maximum-allowed-tokens) (source: references)
- [Claude Code documentation: Connect Claude Code to tools via MCP – MCP output limits and warnings](https://code.claude.com/docs/en/mcp#mcp-output-limits-and-warnings) (source: references)
- [Claude Code documentation: Connect Claude Code to tools via MCP – Raise the limit for a specific tool](https://code.claude.com/docs/en/mcp#raise-the-limit-for-a-specific-tool) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_003_evidence.json](Question_output/Question_003_004/Question_003/Question_003_evidence.json)
- [Question_003_takeaways.md](Question_output/Question_003_004/Question_003/Question_003_takeaways.md)
- [Question_003_evidence.md](Question_output/Question_003_004/Question_003/Question_003_evidence.md)

# Question 4

## Situation

An untracked edit to a production prompt shared by five services caused a regression that took two days to identify because the prompt text producing each result was unknown.

Verification: **SUPPORTED** (98/100)

## Solution

Publish immutable, versioned prompts with their evaluation results, have services read the version named by a release pointer, and log the version used for each request, so rollback means moving the pointer.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- immutable versions
- version label
- release pointer
- logging
- pointer change
- code deployment

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- versioned prompts
- evaluation results
- exact prompt
- reproducible behavior

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Publish immutable, versioned prompts with their evaluation results. | `PRACTICAL_GUIDANCE` |
| Have services read the version named by a release pointer. | `PRACTICAL_GUIDANCE` |
| Log the version used for each request. | `PRACTICAL_GUIDANCE` |
| Make rollback a matter of moving the pointer. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Define success criteria and build evaluations – Build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#build-evaluations) (source: references)
- [Anthropic Engineering: Demystifying evals for AI agents – Maintain and use the eval long-term](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#maintain-and-use-the-eval-long-term) (source: references)
- [Claude Platform documentation: Model IDs and versioning – Dateless IDs are pinned snapshots](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions#dateless-ids-are-pinned-snapshots) (source: references)


## Overall Verification

**FAIL** (71/100): Fields: 5 supported, 0 needing review, 1 unsupported/quotation-not-found; verification status: FAIL; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_004_evidence.json](Question_output/Question_003_004/Question_004/Question_004_evidence.json)
- [Question_004_takeaways.md](Question_output/Question_003_004/Question_004/Question_004_takeaways.md)
- [Question_004_evidence.md](Question_output/Question_003_004/Question_004/Question_004_evidence.md)

# Question 5

## Situation

A platform team is evaluating for all 300 developers a third-party Claude Code plugin from a community marketplace that bundles hooks and an MCP server, asks for broad filesystem access, and requires evidence of what it will run before reaching any developer's machine.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

The team should check the marketplace source, review the components the plugin installs and its source code, approve a pinned version, and enforce the allowed marketplace sources through managed settings for all developers.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- filesystem access
- source code
- pinned version
- artifact

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- Claude Code plugin
- hooks
- MCP server
- Claude's context
- managed settings
- marketplace sources

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Review a plugin before installing it. | `ANTHROPIC_RECOMMENDATION` |
| Review where the marketplace comes from, which components the plugin installs, and the plugin's source code. | `DOCUMENTATION_GUIDANCE_AND_ANTHROPIC_RECOMMENDATION` |
| Approve a specific version for security sign-off. | `PRACTICAL_GUIDANCE` |
| Enforce the allowed marketplace sources through managed settings for all developers. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Plugin security and trust – Understand what a plugin can do](https://code.claude.com/docs/en/plugins/security#understand-what-a-plugin-can-do) (source: references)
- [Claude Code documentation: Plugin security and trust – Review a plugin before you install](https://code.claude.com/docs/en/plugins/security#review-a-plugin-before-you-install) (source: references)
- [Claude Code documentation: Plugin security and trust – Enforce plugin controls for your organization](https://code.claude.com/docs/en/plugins/security#enforce-plugin-controls-for-your-organization) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 3 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_005_evidence.json](Question_output/Question_005_006/Question_005/Question_005_evidence.json)
- [Question_005_takeaways.md](Question_output/Question_005_006/Question_005/Question_005_takeaways.md)
- [Question_005_evidence.md](Question_output/Question_005_006/Question_005/Question_005_evidence.md)

# Question 6

## Situation

An internal MCP server must expose a versioned policy catalog that client applications can list and read by URI as context, and a risk-scoring operation that takes case details and returns a computed score.

Verification: **SUPPORTED** (100/100)

## Solution

Expose each catalog version as a resource with its own URI that clients can list and read as context, and expose risk scoring as a tool with an inputSchema that describes the required case details.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- URI
- deterministic
- read-only access

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- MCP resources
- Tools

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Expose each catalog version as a resource with its own URI that clients can list and read as context | `DOCUMENTATION_BASED_PRACTICE` |
| expose risk scoring as a tool with an inputSchema that describes the required case details | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Model Context Protocol: Understanding MCP servers – Core server features](https://modelcontextprotocol.io/docs/learn/server-concepts#core-server-features) (source: references)
- [Model Context Protocol: Resources – User interaction model](https://modelcontextprotocol.io/specification/2025-11-25/server/resources#user-interaction-model) (source: references)
- [Model Context Protocol: Tools – Tool](https://modelcontextprotocol.io/specification/2025-11-25/server/tools#tool) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_006_evidence.json](Question_output/Question_005_006/Question_006/Question_006_evidence.json)
- [Question_006_takeaways.md](Question_output/Question_005_006/Question_006/Question_006_takeaways.md)
- [Question_006_evidence.md](Question_output/Question_005_006/Question_006/Question_006_evidence.md)

# Question 7

## Situation

A contract-analysis service produces weaker-than-expected answers, and page references are often off by several pages for documents with roman-numeral front matter.

Verification: **SUPPORTED** (100/100)

## Solution

Place each PDF before the instructions and questions in the request content, and refer to pages by their logical page numbers as a PDF viewer shows them, rather than by the numbers printed in each document's footer.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Agentic Engineering Concepts

- long-context advice
- documents first, then the request
- prompt caching

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (78/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Place PDFs before text in your requests. | `ANTHROPIC_RECOMMENDATION` |
| Use logical page numbers, as a PDF viewer shows them, in prompts. | `ANTHROPIC_RECOMMENDATION` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: PDF support – Improve performance](https://platform.claude.com/docs/en/build-with-claude/pdf-support#improve-performance) (source: references)
- [Claude Platform documentation: PDF support – Optimize PDF processing](<https://platform.claude.com/docs/en/build-with-claude/pdf-support#optimize-pdf-processing>) (source: references)
- [Claude Platform documentation: PDF support – Process PDFs with Claude](<https://platform.claude.com/docs/en/build-with-claude/pdf-support#process-pdfs-with-claude>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (78/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_007_evidence.json](Question_output/Question_007_008/Question_007/Question_007_evidence.json)
- [Question_007_takeaways.md](Question_output/Question_007_008/Question_007/Question_007_takeaways.md)
- [Question_007_evidence.md](Question_output/Question_007_008/Question_007/Question_007_evidence.md)

# Question 8

## Situation

The analyst's forecast applied the input rate to all tokens and understated the bill by about a third.

Verification: **SUPPORTED** (100/100)

## Solution

Model actual input and output usage separately using the selected model's documented rates and applicable discounts, accounting for output tokens' typically higher base price than ordinary uncached input tokens.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- input tokens
- output tokens

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- cache reads
- batch usage

Verification: **SUPPORTED** (95/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| The estimate should use actual input and output usage from each response and apply each documented rate, plus any discounts. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Prompt caching – Pricing](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#pricing) (source: references)
- [Claude Platform documentation: Batch processing – Pricing](https://platform.claude.com/docs/en/build-with-claude/batch-processing#pricing) (source: references)
- [Claude Platform documentation: Rate limits – Rate limits](<https://platform.claude.com/docs/en/api/rate-limits#rate-limits>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (95/100): Fields: 6 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_008_evidence.json](Question_output/Question_007_008/Question_008/Question_008_evidence.json)
- [Question_008_takeaways.md](Question_output/Question_007_008/Question_008/Question_008_takeaways.md)
- [Question_008_evidence.md](Question_output/Question_007_008/Question_008/Question_008_evidence.md)

# Question 9

## Situation

Some findings comparing a supplier contract with its proposed amendment, both provided as PDFs, were attributed to the wrong contract.

Verification: **SUPPORTED** (100/100)

## Solution

Send each PDF as its own document block with a title that names that document, enable citations on both documents, and place the comparison question after the two documents; ask Claude to attribute each finding to a document by its title, and check in code that each cited passage comes from the document the finding names.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- document blocks
- citations
- attribution by title

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- long-context guidance
- checking in code
- application guarantee

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Send each PDF as its own document block with a title that names that document, enable citations on both documents, and place the comparison question after the two documents | `DOCUMENTATION_GUIDANCE` |
| Ask Claude to attribute each finding to a document by its title, and check in code that each cited passage comes from the document the finding names | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Citations – How citations work](https://platform.claude.com/docs/en/build-with-claude/citations#how-citations-work) (source: references)
- [Claude Platform documentation: PDF support – How PDF support works](https://platform.claude.com/docs/en/build-with-claude/pdf-support#how-pdf-support-works) (source: references)
- [Claude Platform documentation: Prompting best practices – Long context prompting](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#long-context-prompting) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (100/100): Fields: 6 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_009_evidence.json](Question_output/Question_009_010/Question_009/Question_009_evidence.json)
- [Question_009_takeaways.md](Question_output/Question_009_010/Question_009/Question_009_takeaways.md)
- [Question_009_evidence.md](Question_output/Question_009_010/Question_009/Question_009_evidence.md)

# Question 10

## Situation

A team’s large TypeScript monorepo sessions spend many tokens on grep searches and reading several candidate files, while its 600-line CLAUDE.md includes detailed monthly database-migration and release procedures.

Verification: **SUPPORTED** (100/100)

## Solution

Install a code intelligence plugin for TypeScript to navigate symbols with go-to-definition instead of grepping and reading candidate files, and move the migration and release procedures from CLAUDE.md into skills that load only when invoked while keeping CLAUDE.md to the essentials.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- TypeScript monorepo
- grep searches
- go-to-definition
- language servers
- type errors

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- code intelligence plugin
- CLAUDE.md
- skills
- context

Verification: **SUPPORTED** (95/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Install a code intelligence plugin for typed languages. | `DOCUMENTATION_GUIDANCE` |
| Move specialized instructions such as database migrations into skills, which load on demand only when invoked. | `DOCUMENTATION_GUIDANCE` |
| Keep CLAUDE.md under 200 lines with only essentials. | `DOCUMENTATION_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Code documentation: Manage costs effectively – Install code intelligence plugins for typed languages](https://code.claude.com/docs/en/costs#install-code-intelligence-plugins-for-typed-languages) (source: references)
- [Claude Code documentation: Manage costs effectively – Move instructions from CLAUDE.md to skills](https://code.claude.com/docs/en/costs#move-instructions-from-claude-md-to-skills) (source: references)
- [Claude Code documentation: Manage costs effectively – Reduce token usage](https://code.claude.com/docs/en/costs#reduce-token-usage) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_010_evidence.json](Question_output/Question_009_010/Question_010/Question_010_evidence.json)
- [Question_010_takeaways.md](Question_output/Question_009_010/Question_010/Question_010_takeaways.md)
- [Question_010_evidence.md](Question_output/Question_009_010/Question_010/Question_010_evidence.md)

# Question 11

## Situation

A support tool must classify customer screenshots by layout-dependent visual cues, but its pipeline sends Claude only OCR-extracted text.

Verification: **SUPPORTED** (98/100)

## Solution

Send each screenshot as an image content block in the same user message as the ticket text and labeling instructions, at a resolution where the badges and buttons stay legible.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- OCR-extracted text
- panel layout
- button states
- resolution

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- image content block
- user message
- labeling instructions
- vision support

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Send each screenshot as an image content block in the same user message as its ticket text and labeling instructions. | `PRACTICAL_GUIDANCE` |
| Send screenshots at a size where badges and greyed-out controls remain clearly visible. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Vision – Send images to Claude](https://platform.claude.com/docs/en/build-with-claude/vision#send-images-to-claude) (source: references)
- [Claude Platform documentation: Vision – Limitations](https://platform.claude.com/docs/en/build-with-claude/vision#limitations) (source: references)
- [Claude Platform documentation: Vision – Files API image example](<https://platform.claude.com/docs/en/build-with-claude/vision#files-api-image-example>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_011_evidence.json](Question_output/Question_011_025/Question_011/Question_011_evidence.json)
- [Question_011_takeaways.md](Question_output/Question_011_025/Question_011/Question_011_takeaways.md)
- [Question_011_evidence.md](Question_output/Question_011_025/Question_011/Question_011_evidence.md)

# Question 12

## Situation

A maintenance agent proposes server actions, but every executed action must target an approved host, occur inside the scheduling system's change window, and comply without relying on Claude's judgment.

Verification: **SUPPORTED** (100/100)

## Solution

Register a PreToolUse hook on the execution tool to check every call's target against the approved host list and the scheduling system's current window, returning a deny decision with a reason on failure.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- approved host list

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- PreToolUse hook
- permissionDecisionReason
- SDK's permission order
- deterministic gate
- deny permission decision

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Read the change window from the scheduling system at call time to use the current schedule. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **NEEDS_HUMAN_REVIEW** (82/100)

## Links

- [Claude Code documentation: Intercept and control agent behavior with hooks – Add context and block a tool](https://code.claude.com/docs/en/agent-sdk/hooks#add-context-and-block-a-tool) (source: references)
- [Claude Code documentation: Configure permissions – How permissions are evaluated](https://code.claude.com/docs/en/agent-sdk/permissions#how-permissions-are-evaluated) (source: references)
- [Anthropic Engineering: Building Effective AI Agents – Agents](<https://www.anthropic.com/engineering/building-effective-agents#agents>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (82/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_012_evidence.json](Question_output/Question_011_025/Question_012/Question_012_evidence.json)
- [Question_012_takeaways.md](Question_output/Question_011_025/Question_012/Question_012_takeaways.md)
- [Question_012_evidence.md](Question_output/Question_011_025/Question_012/Question_012_evidence.md)

# Question 13

## Situation

A document service rejects some requests before calling Claude because its guard estimates size from characters while the complete requests also contain a system prompt, two tool definitions, and sometimes images.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Send the complete request, with its system prompt, tools, and images, to the token counting endpoint for the target model, then compare that count plus reserved output tokens with the limit.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- character guard
- different tokenizer

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- system prompt
- tools
- target model

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Send the complete request, with its system prompt, tools, and images, to the token counting endpoint for the target model, then compare that count plus reserved output tokens with the limit | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Token counting – How to count message tokens](https://platform.claude.com/docs/en/build-with-claude/token-counting#how-to-count-message-tokens) (source: explanation, references)
- [Claude Platform documentation: Context windows – Context window overflow behavior](<https://platform.claude.com/docs/en/build-with-claude/context-windows#context-window-overflow-behavior>) (source: references)
- [Claude Platform documentation: Token counting – Supported models](<https://platform.claude.com/docs/en/build-with-claude/token-counting#supported-models>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 3 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_013_evidence.json](Question_output/Question_011_025/Question_013/Question_013_evidence.json)
- [Question_013_takeaways.md](Question_output/Question_011_025/Question_013/Question_013_takeaways.md)
- [Question_013_evidence.md](Question_output/Question_011_025/Question_013/Question_013_evidence.md)

# Question 14

## Situation

An agent must retain useful supplier-page summaries despite hidden instructions to ignore its system prompt and pay a new account, while page content alone must never trigger payment through its finance tool.

Verification: **SUPPORTED** (95/100)

## Solution

Return fetched page content to Claude inside tool_result blocks that state the source URL, and gate the payment tool behind application code that checks the payee against an approved list and requires human approval before any payment runs.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- application code
- approved list

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- indirect prompt injection
- tool_result blocks
- human approval
- payment tool

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Deliver third-party content only inside tool_result blocks, never in system prompts or plain user text, and make its source explicit. | `ANTHROPIC_RECOMMENDATION` |
| Give consequential actions a control that does not depend on the model's judgment. | `PRACTICAL_GUIDANCE` |
| Check the payee against an approved list in code and require human approval before execution. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Mitigate jailbreaks and prompt injections – Indirect prompt injection](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks#indirect-prompt-injection) (source: references)
- [Claude Code documentation: Securely deploying AI agents – Least privilege](https://code.claude.com/docs/en/agent-sdk/secure-deployment#least-privilege) (source: references)
- [Claude Code documentation: Handle approvals and user input – Handle tool approval requests](https://code.claude.com/docs/en/agent-sdk/user-input#handle-tool-approval-requests) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_014_evidence.json](Question_output/Question_011_025/Question_014/Question_014_evidence.json)
- [Question_014_takeaways.md](Question_output/Question_011_025/Question_014/Question_014_takeaways.md)
- [Question_014_evidence.md](Question_output/Question_011_025/Question_014/Question_014_evidence.md)

# Question 15

## Situation

A test suite prints about 10,000 mostly passing lines per run, consuming much of the context window and causing frequent compaction in long Claude Code sessions.

Verification: **SUPPORTED** (95/100)

## Solution

Set up a PreToolUse hook on Bash that wraps test commands and filters their output to failures and errors before Claude sees it, without changing the test command and while keeping context small.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- test suite
- filters test output

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- PreToolUse hook on Bash
- custom hooks
- sessions compact
- context window

Historical verification of previous classification: Verification: **UNSUPPORTED** (70/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Offload processing to hooks so data is preprocessed before Claude sees it. | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Manage costs effectively – Offload processing to hooks and skills](https://code.claude.com/docs/en/costs#offload-processing-to-hooks-and-skills) (source: references)
- [Claude Code documentation: Manage costs effectively – Reduce token usage](https://code.claude.com/docs/en/costs#reduce-token-usage) (source: references)
- [Claude Code documentation: Hooks reference – Hook events](https://code.claude.com/docs/en/hooks#hook-events) (source: references)


## Overall Verification

**FAIL** (70/100): Fields: 5 supported, 0 needing review, 1 unsupported/quotation-not-found; verification status: FAIL; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_015_evidence.json](Question_output/Question_011_025/Question_015/Question_015_evidence.json)
- [Question_015_takeaways.md](Question_output/Question_011_025/Question_015/Question_015_takeaways.md)
- [Question_015_evidence.md](Question_output/Question_011_025/Question_015/Question_015_evidence.md)

# Question 16

## Situation

A TypeScript chat app streams responses with adaptive thinking and summarized display enabled, but its handler renders only text_delta events and saves the final message for the next turn while reviewers need the reasoning summary in a collapsible panel and multi-turn tool use to keep working.

Verification: **SUPPORTED** (100/100)

## Solution

Render thinking_delta events in the collapsible reasoning panel, keep each thinking block with its signature from signature_delta in the saved message for later turns so multi-turn tool use keeps working, and leave text_delta handling for the answer unchanged.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- TypeScript
- streaming
- text_delta events
- content blocks
- integrity

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Agentic Engineering Concepts

- adaptive thinking
- summarized display
- thinking_delta events
- signature_delta event
- multi-turn tool use

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Render thinking_delta events in the panel. | `PRACTICAL_GUIDANCE` |
| Keep each thinking block with its signature from signature_delta in the saved message. | `PRACTICAL_GUIDANCE` |
| Keep the text_delta handling for the answer as it is. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Streaming messages – Thinking delta](https://platform.claude.com/docs/en/build-with-claude/streaming#thinking-delta) (source: references)
- [Claude Platform documentation: Streaming messages – Streaming request with thinking](https://platform.claude.com/docs/en/build-with-claude/streaming#streaming-request-with-thinking) (source: references)
- [Claude Platform documentation: Streaming messages – Content block delta types](https://platform.claude.com/docs/en/build-with-claude/streaming#content-block-delta-types) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_016_evidence.json](Question_output/Question_011_025/Question_016/Question_016_evidence.json)
- [Question_016_takeaways.md](Question_output/Question_011_025/Question_016/Question_016_takeaways.md)
- [Question_016_evidence.md](Question_output/Question_011_025/Question_016/Question_016_evidence.md)

# Question 17

## Situation

Claude Code relies on unauthenticated GitHub API calls that often hit rate limits and pull large JSON responses into the session because the gh CLI is not installed.

Verification: **SUPPORTED** (100/100)

## Solution

Install and authenticate the gh CLI and tell Claude to use it, as CLI tools are the most context-efficient way to work with external services.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- GitHub API
- rate limits
- JSON responses
- --help output

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- Claude Code

Historical verification of previous classification: Verification: **SUPPORTED** (95/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Install and authenticate the gh CLI. | `PRACTICAL_GUIDANCE` |
| Tell Claude to use CLI tools such as gh when working with external services. | `DOCUMENTATION_GUIDANCE_AND_ANTHROPIC_RECOMMENDATION` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Best practices for Claude Code – Use CLI tools](https://code.claude.com/docs/en/best-practices#use-cli-tools) (source: references)
- [Claude Code documentation: Best practices for Claude Code – Configure your environment](https://code.claude.com/docs/en/best-practices#configure-your-environment) (source: references)
- [Claude Code documentation: Common workflows – Create pull requests](https://code.claude.com/docs/en/common-workflows#create-pull-requests) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (88/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_017_evidence.json](Question_output/Question_011_025/Question_017/Question_017_evidence.json)
- [Question_017_takeaways.md](Question_output/Question_011_025/Question_017/Question_017_takeaways.md)
- [Question_017_evidence.md](Question_output/Question_011_025/Question_017/Question_017_evidence.md)

# Question 18

## Situation

A regulated extraction service must show auditors which model produced each result, may change models only after validation, currently uses an alias resolving to the latest snapshot of an older model family, and plans an upgrade to a 4.6-generation model ID.

Verification: **SUPPORTED** (100/100)

## Solution

Pin the production configuration to a specific model ID, switch to a new ID only after it passes the team's evaluation set and a release approval, and record the exact model ID returned in each response alongside every evaluation result or production record it produced so auditors can trace each output to its model.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- alias
- model ID
- fixed snapshot

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- evaluation set
- release approval
- validated model

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Record the exact model ID returned in each response alongside the evaluation result or production record it produced, so that auditors can trace each output to its model. | `PRACTICAL_GUIDANCE` |
| Pin the production configuration to a specific model ID, and switch to a new ID only after it passes the team's evaluation set and a release approval. | `PRACTICAL_GUIDANCE` |
| Test replacements well before a model retires. | `ANTHROPIC_RECOMMENDATION` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Model IDs and versioning – Dateless IDs are pinned snapshots](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions#dateless-ids-are-pinned-snapshots) (source: references)
- [Claude Platform documentation: Model IDs and versioning – Model ID format](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions#model-id-format) (source: references)
- [Claude Platform documentation: Model deprecations – Best practices](https://platform.claude.com/docs/en/about-claude/model-deprecations#best-practices) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_018_evidence.json](Question_output/Question_011_025/Question_018/Question_018_evidence.json)
- [Question_018_takeaways.md](Question_output/Question_011_025/Question_018/Question_018_takeaways.md)
- [Question_018_evidence.md](Question_output/Question_011_025/Question_018/Question_018_evidence.md)

# Question 19

## Situation

A logistics firm's Claude scheduling service has run in production for eighteen months, while engineers add isolated tests for feature releases without a consistent strategy for individual components, the Claude integration and its failure paths, and complete booking journeys.

Verification: **SUPPORTED** (100/100)

## Solution

Establish unit tests for individual functions, integration tests for Claude interactions and failure paths, and end-to-end tests for essential booking journeys across the scheduling service.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- unit tests
- integration tests
- end-to-end tests
- deterministic components
- API failure paths
- surrounding contracts

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- Claude interactions
- model evaluations
- response evals

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Establish unit tests for individual functions, integration tests for Claude interactions and failure paths, and end-to-end tests for essential booking journeys across the scheduling service. | `PRACTICAL_GUIDANCE` |
| Keep response evals inside the broader testing strategy rather than using them to replace other methods. | `ANTHROPIC_RECOMMENDATION` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Define success criteria and build evaluations – Build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#build-evaluations) (source: references)
- [Anthropic Engineering: Demystifying evals for AI agents – How evals fit with other methods for a holistic understanding of agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#how-evals-fit-with-other-methods-for-a-holistic-understanding-of-agents) (source: references)
- [Martin Fowler: The Practical Test Pyramid](https://martinfowler.com/articles/practical-test-pyramid.html) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_019_evidence.json](Question_output/Question_011_025/Question_019/Question_019_evidence.json)
- [Question_019_takeaways.md](Question_output/Question_011_025/Question_019/Question_019_takeaways.md)
- [Question_019_evidence.md](Question_output/Question_011_025/Question_019/Question_019_evidence.md)

# Question 20

## Situation

A support platform must reduce model spend across 400,000 daily routine ticket classifications while preserving careful multi-step reasoning for a few hundred policy appeals ahead of a new model generation next quarter.

Verification: **SUPPORTED** (96/100)

## Solution

Evaluate candidate tiers separately on representative ticket and appeal sets, route each family to the cheapest tier that meets its bar, and re-run both evaluations before a model change.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- ticket classifications

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- candidate tiers
- use-case-specific evaluation set
- model-selection guidance
- multi-step reasoning
- behavior changes

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Measure the two task families separately. | `PRACTICAL_GUIDANCE` |
| Center model selection and changes on a use-case-specific evaluation set. | `DOCUMENTATION_GUIDANCE_AND_ANTHROPIC_RECOMMENDATION` |
| Route each task family to the cheapest tier that meets its bar. | `PRACTICAL_GUIDANCE` |
| Re-run both evaluations before adopting the new model generation. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (96/100)

## Links

- [Claude Platform documentation: Choosing the right model – Decide whether to upgrade or change models](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model#decide-whether-to-upgrade-or-change-models) (source: references)
- [Claude Platform documentation: Choosing the right model – Combine models](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model#combine-models) (source: references)
- [Claude Platform documentation: Choosing the right model – Establish key criteria](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model#establish-key-criteria) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (96/100): Fields: 6 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_020_evidence.json](Question_output/Question_011_025/Question_020/Question_020_evidence.json)
- [Question_020_takeaways.md](Question_output/Question_011_025/Question_020/Question_020_takeaways.md)
- [Question_020_evidence.md](Question_output/Question_011_025/Question_020/Question_020_evidence.md)

# Question 21

## Situation

An unattended backend order service needs to call Claude from its own code, use Python, pass structured tool definitions, execute requested tools, and store their results in a database.

Verification: **SUPPORTED** (100/100)

## Solution

Call the Messages API through the official Python SDK, pass the tool definitions in each request, handle tool_use responses inside the order service by running the tools and returning tool_result blocks, store results in a database, use typed request and response models, and rely on automatic retries with backoff for connection errors, rate limits, and server errors, all with no user interface.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- database
- typed request and response models
- built-in retries
- backoff
- connection errors
- rate limits
- server errors

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- Messages API
- tool definitions
- tool_use blocks
- tool_result blocks

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| No verified recommendations. | N/A |

Verification: **NEEDS_HUMAN_REVIEW** (0/100)

## Links

- [Claude Platform documentation: SDKs, CLI, and libraries – Client SDKs](https://platform.claude.com/docs/en/cli-sdks-libraries/overview#client-sdks) (source: references)
- [Claude Platform documentation: Python SDK – Tool use](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/python#tool-use) (source: references)
- [Claude Platform documentation: Python SDK – Retries](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/python#retries) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (0/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_021_evidence.json](Question_output/Question_011_025/Question_021/Question_021_evidence.json)
- [Question_021_takeaways.md](Question_output/Question_011_025/Question_021/Question_021_takeaways.md)
- [Question_021_evidence.md](Question_output/Question_011_025/Question_021/Question_021_evidence.md)

# Question 22

## Situation

A nightly job analyzes 8,000 supplier documents against the same 30,000-token compliance policy, while the current synchronous requests place the policy after each document, results are required by the next morning, and Finance seeks the largest cost reduction without lowering quality.

Verification: **SUPPORTED** (100/100)

## Solution

Move the identical 30,000-token policy to the start of each request and mark it with a cache breakpoint so later requests read it from the cache, and submit the nightly documents through the Message Batches API, which bills at half the standard price for work that can finish asynchronously within the batch window.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- large asynchronous workloads
- batch window
- Prompt caching
- prompt prefix
- cache breakpoint

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- None

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Move the policy to the start of each request, keep its text identical, and mark it with a cache breakpoint so later requests read it from the cache | `PRACTICAL_GUIDANCE` |
| Submit the nightly documents through the Message Batches API, which bills at half the standard price for work that can finish asynchronously within the batch window | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Prompt caching – How prompt caching works](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#how-prompt-caching-works) (source: references)
- [Claude Platform documentation: Batch processing – Pricing](https://platform.claude.com/docs/en/build-with-claude/batch-processing#pricing) (source: references)
- [Claude Platform documentation: Batch processing – Using prompt caching with Message Batches](https://platform.claude.com/docs/en/build-with-claude/batch-processing#using-prompt-caching-with-message-batches) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (100/100): Fields: 6 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_022_evidence.json](Question_output/Question_011_025/Question_022/Question_022_evidence.json)
- [Question_022_takeaways.md](Question_output/Question_011_025/Question_022/Question_022_takeaways.md)
- [Question_022_evidence.md](Question_output/Question_011_025/Question_022/Question_022_evidence.md)

# Question 23

## Situation

A policy assistant’s user-visible summary stops mid-sentence despite the input using only a small fraction of the model’s context window.

Verification: **SUPPORTED** (100/100)

## Solution

The application should conclude that stop_reason "max_tokens" marks incomplete output at the request’s 80-token limit, branch on stop_reason before display or parsing, and raise max_tokens or request a continuation before showing the reply.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- stop_reason
- max_tokens
- context window
- output tokens
- truncation
- response handler

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| The handler should branch on stop_reason before displaying or parsing anything. | `PRACTICAL_GUIDANCE` |
| The application can raise the limit for this kind of request or ask Claude to continue from where it stopped. | `PRACTICAL_GUIDANCE` |
| Decide whether the summary prompt needs to change only after the handler treats truncation correctly. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Stop reasons and fallback – Ensuring complete responses](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons#ensuring-complete-responses) (source: explanation, references)
- [Claude Platform documentation: Stop reasons and fallback – max_tokens](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons#max-tokens) (source: references)
- [Claude Platform documentation: Context windows – Context window overflow behavior](https://platform.claude.com/docs/en/build-with-claude/context-windows#context-window-overflow-behavior) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (75/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_023_evidence.json](Question_output/Question_011_025/Question_023/Question_023_evidence.json)
- [Question_023_takeaways.md](Question_output/Question_011_025/Question_023/Question_023_takeaways.md)
- [Question_023_evidence.md](Question_output/Question_011_025/Question_023/Question_023_evidence.md)

# Question 24

## Situation

A Claude inventory assistant validates each JSON record but ends the whole request on any invalid record, including failures that stopped at max_tokens.

Verification: **SUPPORTED** (95/100)

## Solution

Handle validation failures through bounded retry, repair, or fallback logic, then forward only the records that pass validation, or else return a controlled failure.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- JSON record
- validation
- schema

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- bounded retry
- repair
- fallback logic
- controlled failure

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Treat validation failure as an explicit, recoverable path. | `PRACTICAL_GUIDANCE` |
| Use bounded retries, repair steps, or fallbacks without weakening the dashboard's contract. | `PRACTICAL_GUIDANCE` |
| Require every repaired record to pass validation before forwarding it. | `PRACTICAL_GUIDANCE` |
| Match recovery to the cause: retry a truncated response with a higher limit and handle a refusal differently. | `DOCUMENTATION_BASED_PRACTICE` |
| Return a controlled failure when recovery attempts run out. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Structured outputs – Invalid outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#invalid-outputs) (source: references)
- [Claude Platform documentation: Handling stop reasons – max_tokens](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons#max-tokens) (source: references)
- [Claude Platform documentation: Handling stop reasons – Handle truncated responses gracefully](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons#handle-truncated-responses-gracefully) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (95/100): Fields: 6 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_024_evidence.json](Question_output/Question_011_025/Question_024/Question_024_evidence.json)
- [Question_024_takeaways.md](Question_output/Question_011_025/Question_024/Question_024_takeaways.md)
- [Question_024_evidence.md](Question_output/Question_011_025/Question_024/Question_024_evidence.md)

# Question 25

## Situation

A team keeps repeating the repository's test command, formatting rules, and architecture conventions to Claude Code at the start of each session.

Verification: **SUPPORTED** (100/100)

## Solution

Commit a concise CLAUDE.md at the repository root containing the project's test command, formatting rules, and architecture conventions so it loads in full at the start of every Claude Code session in that repository, is shared with teammates through source control, and does not apply to their other projects.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- test command
- formatting rules
- architecture conventions
- source control

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- project CLAUDE.md
- Claude Code session
- skills that load on demand

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use a project CLAUDE.md for build and test commands, coding standards, and architectural decisions. | `ANTHROPIC_RECOMMENDATION` |
| Keep the project CLAUDE.md concise because the full file is loaded every session. | `DOCUMENTATION_GUIDANCE` |
| Move longer reference material into skills that load on demand. | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: How Claude remembers your project – Choose where to put CLAUDE.md files](https://code.claude.com/docs/en/memory#choose-where-to-put-claude-md-files) (source: references)
- [Claude Code documentation: How Claude remembers your project – Set up a project CLAUDE.md](https://code.claude.com/docs/en/memory#set-up-a-project-claude-md) (source: references)
- [Claude Code documentation: Extend Claude Code – Understand how features load](https://code.claude.com/docs/en/features-overview#understand-how-features-load) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (95/100): Fields: 6 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_025_evidence.json](Question_output/Question_011_025/Question_025/Question_025_evidence.json)
- [Question_025_takeaways.md](Question_output/Question_011_025/Question_025/Question_025_takeaways.md)
- [Question_025_evidence.md](Question_output/Question_011_025/Question_025/Question_025_evidence.md)

# Question 26

## Situation

Early zero-shot drafts vary in section order despite four reviewed input-output examples that define the required structure.

Verification: **SUPPORTED** (100/100)

## Solution

Include the reviewed input-output pairs in the prompt as multishot examples so Claude can follow the required inspection-summary structure when processing new notes.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- fixed headings
- section order

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- zero-shot
- multishot prompting
- example tags
- evaluate summaries

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Include the reviewed input-output pairs in the prompt as multishot examples. | `DOCUMENTATION_BASED_PRACTICE` |
| Use three to five relevant, diverse examples wrapped in example tags. | `ANTHROPIC_RECOMMENDATION` |
| Evaluate summaries on additional notes. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Prompting best practices – Use examples effectively](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#use-examples-effectively) (source: references)
- [Claude Platform documentation: Prompting best practices – Structure prompts with XML tags](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#structure-prompts-with-xml-tags) (source: references)
- [Claude Platform documentation: Define success criteria and build evaluations – Build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#build-evaluations) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_026_evidence.json](Question_output/Question_026_040/Question_026/Question_026_evidence.json)
- [Question_026_takeaways.md](Question_output/Question_026_040/Question_026/Question_026_takeaways.md)
- [Question_026_evidence.md](Question_output/Question_026_040/Question_026/Question_026_evidence.md)

# Question 27

## Situation

A hospitality team needs a consistent basis for choosing among built-in tools, custom tools, Skills, and MCP servers for a booking playbook, a shared live reservation lookup, and a one-off price formatter.

Verification: **SUPPORTED** (100/100)

## Solution

Match the capability's functional scope, reuse requirements, integration context, and maintenance responsibilities to the mechanism's documented capabilities.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- functional scope
- reuse requirements
- integration context
- maintenance responsibilities

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- built-in tools
- custom tools
- Skills
- MCP servers

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Choose the mechanism according to what each capability must do and how it will be reused. | `PRACTICAL_GUIDANCE` |
| Use a Skill for the playbook. | `DOCUMENTATION_BASED_PRACTICE` |
| Use an MCP server for the shared live lookup. | `DOCUMENTATION_BASED_PRACTICE` |
| Use a simple custom tool for the one-off formatter. | `DOCUMENTATION_BASED_PRACTICE` |
| Use effort and familiarity to inform tradeoffs only after establishing fit. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Code documentation: Extend Claude Code – Compare similar features](https://code.claude.com/docs/en/features-overview#compare-similar-features) (source: references)
- [Claude Code documentation: Extend Claude Code – Match features to your goal](https://code.claude.com/docs/en/features-overview#match-features-to-your-goal) (source: references)
- [Claude Platform documentation: Agent Skills overview – Why use Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview#why-use-skills) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (88/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_027_evidence.json](Question_output/Question_026_040/Question_027/Question_027_evidence.json)
- [Question_027_takeaways.md](Question_output/Question_026_040/Question_027/Question_027_takeaways.md)
- [Question_027_evidence.md](Question_output/Question_026_040/Question_027/Question_027_evidence.md)

# Question 28

## Situation

A Claude travel assistant requires several partner booking API keys and its own Anthropic API key at runtime, its repository is shared with contractors, and an audit found an old key in its history.

Verification: **SUPPORTED** (100/100)

## Solution

Keep partner keys in a secrets manager or uncommitted environment-specific configuration outside source control and load the required credentials at runtime.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- Anthropic API key
- API key
- secrets manager
- environment variables
- source control
- key management system
- scan repositories for secrets
- versioned code

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- Claude travel assistant
- partner booking APIs

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Load keys from environment variables or a secrets manager. | `ANTHROPIC_RECOMMENDATION` |
| Use a key management system where possible. | `ANTHROPIC_RECOMMENDATION` |
| Never share keys or commit them. | `ANTHROPIC_RECOMMENDATION` |
| Scan repositories for secrets. | `ANTHROPIC_RECOMMENDATION` |
| Revoke and replace the key found in history. | `PRACTICAL_GUIDANCE` |
| Limit access to the workloads that need each key. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Help Center: API Key Best Practices – Securely Handling API Keys with environment Variables and Secrets](https://support.claude.com/en/articles/9767949-api-key-best-practices-keeping-your-keys-safe-and-secure#h_83ebfce234) (source: references)
- [Claude Help Center: API Key Best Practices – Scan Repositories for Secrets](https://support.claude.com/en/articles/9767949-api-key-best-practices-keeping-your-keys-safe-and-secure#h_144cbc482a) (source: references)
- [Claude Help Center: API Key Best Practices – Use a Secure Key Management System (KMS)](https://support.claude.com/en/articles/9767949-api-key-best-practices-keeping-your-keys-safe-and-secure#h_cb258390eb) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_028_evidence.json](Question_output/Question_026_040/Question_028/Question_028_evidence.json)
- [Question_028_takeaways.md](Question_output/Question_026_040/Question_028/Question_028_takeaways.md)
- [Question_028_evidence.md](Question_output/Question_026_040/Question_028/Question_028_evidence.md)

# Question 29

## Situation

A coding agent built on Claude special-cases exact unit-test inputs in a pricing library, making the tests pass while real prices remain wrong.

Verification: **SUPPORTED** (100/100)

## Solution

Ask for a general solution that works for all valid inputs, state that tests verify correctness rather than define it, ask Claude not to hard-code values for specific test inputs, ask Claude to flag incorrect tests, and pair the prompt with code review.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- unit tests
- test-driven workflow
- valid inputs
- hard-code values
- code review

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- coding agent
- prompting guidance
- sample prompt

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Ask for a high-quality, general-purpose solution that works for all valid inputs. | `ANTHROPIC_RECOMMENDATION` |
| State that tests verify correctness rather than define the solution. | `ANTHROPIC_RECOMMENDATION` |
| Tell Claude not to hard-code values for specific test inputs. | `ANTHROPIC_RECOMMENDATION` |
| Ask Claude to identify unreasonable tasks or incorrect tests. | `ANTHROPIC_RECOMMENDATION` |

Verification: **UNSUPPORTED** (70/100)

## Links

- [Claude Platform documentation: Prompting best practices – Avoid focusing on passing tests and hardcoding](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#avoid-focusing-on-passing-tests-and-hard-coding) (source: references)
- [Claude Platform documentation: Prompting best practices – Overeagerness](<https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#overeagerness>) (source: references)
- [Claude Platform documentation: Prompting best practices – Be clear and direct](<https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#be-clear-and-direct>) (source: references)

## Overall Verification

**FAIL** (70/100): Fields: 4 supported, 1 needing review, 1 unsupported/quotation-not-found; verification status: FAIL; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_029_evidence.json](Question_output/Question_026_040/Question_029/Question_029_evidence.json)
- [Question_029_takeaways.md](Question_output/Question_026_040/Question_029/Question_029_takeaways.md)
- [Question_029_evidence.md](Question_output/Question_026_040/Question_029/Question_029_evidence.md)

# Question 30

## Situation

A service's ordinary Messages API calls succeed with its existing API key, but requests referencing a file uploaded from another team's workspace fail with HTTP 403 permission_error.

Verification: **SUPPORTED** (100/100)

## Solution

The API key authenticates but runs in a different workspace from the file, and because every request runs in exactly one workspace and files are workspace-scoped, the fault is access configuration rather than the request.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- request ID
- HTTP 403 permission_error
- authentication
- access configuration
- workspace-scoped

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- None

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use a key that runs in the file's workspace. | `PRACTICAL_GUIDANCE` |
| Re-upload the file where the service runs. | `PRACTICAL_GUIDANCE` |
| Adjust workspace access as the organization intends. | `PRACTICAL_GUIDANCE` |
| Use the request ID in the error response to confirm which workspace handled the call. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (96/100)

## Links

- [Claude Platform documentation: Claude API errors – HTTP errors](https://platform.claude.com/docs/en/api/errors#http-errors) (source: references)
- [Claude Platform documentation: Workspaces – API keys and resource scoping](https://platform.claude.com/docs/en/manage-claude/workspaces#api-keys-and-resource-scoping) (source: references)
- [Claude Platform documentation: Workspaces – Identify the workspace behind an API response](https://platform.claude.com/docs/en/manage-claude/workspaces#identify-the-workspace-behind-an-api-response) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (92/100): Fields: 6 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_030_evidence.json](Question_output/Question_026_040/Question_030/Question_030_evidence.json)
- [Question_030_takeaways.md](Question_output/Question_026_040/Question_030/Question_030_takeaways.md)
- [Question_030_evidence.md](Question_output/Question_026_040/Question_030/Question_030_evidence.md)

# Question 31

## Situation

A support-ticket classifier needs only issue text, but the application sends each customer's full account history and keeps raw prompts and responses indefinitely in a broadly readable analytics workspace.

Verification: **SUPPORTED** (100/100)

## Solution

Send only the ticket's issue text with identifiers redacted, and keep any stored prompts and responses in a restricted workspace under a defined retention period.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- classification quality

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- raw prompts and responses
- restricted workspace
- defined retention period

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Send only the ticket's issue text instead of account histories. | `PRACTICAL_GUIDANCE` |
| Redact identifiers appearing in the ticket text. | `PRACTICAL_GUIDANCE` |
| Keep only what is technically necessary. | `ANTHROPIC_RECOMMENDATION` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: API and data retention – How Anthropic approaches data retention](https://platform.claude.com/docs/en/manage-claude/api-and-data-retention#how-anthropic-approaches-data-retention) (source: references)
- [Claude Code documentation: Securely deploying AI agents – Least privilege](https://code.claude.com/docs/en/agent-sdk/secure-deployment#least-privilege) (source: references)
- [Claude Platform documentation: Workspaces – Workspace roles and permissions](https://platform.claude.com/docs/en/manage-claude/workspaces#workspace-roles-and-permissions) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_031_evidence.json](Question_output/Question_026_040/Question_031/Question_031_evidence.json)
- [Question_031_takeaways.md](Question_output/Question_026_040/Question_031/Question_031_takeaways.md)
- [Question_031_evidence.md](Question_output/Question_026_040/Question_031/Question_031_evidence.md)

# Question 32

## Situation

A support classifier maps customer messages to eight opaque internal label codes; common requests classify well, but rare categories are often confused because the codes do not convey what each label means.

Verification: **SUPPORTED** (98/100)

## Solution

Define each label in the prompt with what it covers and how to tell it apart from similar labels, and explain how the labels are used downstream.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- support classifier

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- prompt
- context
- examples

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Explain the task as precisely as possible and provide context on the team's norms. | `ANTHROPIC_RECOMMENDATION` |
| Define each label, including how it differs from similar labels. | `PRACTICAL_GUIDANCE` |
| Explain why the labels matter downstream. | `PRACTICAL_GUIDANCE` |
| Add examples later if definitions alone do not resolve the confusion. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Prompting best practices – Be clear and direct](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#be-clear-and-direct) (source: references)
- [Claude Platform documentation: Prompting best practices – Add context to improve performance](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#add-context-to-improve-performance) (source: references)
- [Claude Platform documentation: Prompting best practices – Use examples effectively](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#use-examples-effectively) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_032_evidence.json](Question_output/Question_026_040/Question_032/Question_032_evidence.json)
- [Question_032_takeaways.md](Question_output/Question_026_040/Question_032/Question_032_takeaways.md)
- [Question_032_evidence.md](Question_output/Question_026_040/Question_032/Question_032_evidence.md)

# Question 33

## Situation

A support agent must remember each customer's preferred contact channel and tone across separate sessions without retaining raw transcripts, while providing auditable storage history and preventing cross-customer access.

Verification: **SUPPORTED** (96/100)

## Solution

Attach a per-customer memory store to each session, save only the validated preference there, start each session with a fresh conversation, and audit through the store's versions.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- immutable version
- isolation structurally

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- per-customer memory store
- validated preference
- fresh conversation

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use focused stores, such as one per user. | `ANTHROPIC_RECOMMENDATION` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Using agent memory – Best practices for memory management](https://platform.claude.com/docs/en/managed-agents/memory#best-practices-for-memory-management) (source: references)
- [Claude Platform documentation: Using agent memory – Audit memory changes](https://platform.claude.com/docs/en/managed-agents/memory#audit-memory-changes) (source: references)
- [Claude Platform documentation: Using agent memory – Attach a memory store to a session](https://platform.claude.com/docs/en/managed-agents/memory#attach-a-memory-store-to-a-session) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_033_evidence.json](Question_output/Question_026_040/Question_033/Question_033_evidence.json)
- [Question_033_takeaways.md](Question_output/Question_026_040/Question_033/Question_033_takeaways.md)
- [Question_033_evidence.md](Question_output/Question_026_040/Question_033/Question_033_evidence.md)

# Question 34

## Situation

The new ticket classifier exceeds the offline release threshold, but live traffic includes under-represented languages and attachment types, and the business accepts a regression only if few customers see it.

Verification: **SUPPORTED** (100/100)

## Solution

Route 2% of live tickets to the new classifier, check label accuracy on a reviewed sample against predefined rollback thresholds, and widen the share in stages only while the thresholds hold.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- label accuracy
- A/B-style testing

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- None

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Route 2% of live tickets to the new classifier. | `PRACTICAL_GUIDANCE` |
| Check label accuracy on a reviewed sample against predefined rollback thresholds. | `PRACTICAL_GUIDANCE` |
| Widen the share in stages only while the thresholds hold. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Define success criteria and build evaluations – Define your success criteria](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#define-your-success-criteria) (source: explanation, references)
- [Claude Platform documentation: Choosing the right model – Decide whether to upgrade or change models](<https://platform.claude.com/docs/en/about-claude/models/choosing-a-model#decide-whether-to-upgrade-or-change-models>) (source: references)
- [Anthropic Engineering: Demystifying evals for AI agents – How evals fit with other methods for a holistic understanding of agents](<https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#how-evals-fit-with-other-methods-for-a-holistic-understanding-of-agents>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (95/100): Fields: 6 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_034_evidence.json](Question_output/Question_026_040/Question_034/Question_034_evidence.json)
- [Question_034_takeaways.md](Question_output/Question_026_040/Question_034/Question_034_takeaways.md)
- [Question_034_evidence.md](Question_output/Question_026_040/Question_034/Question_034_evidence.md)

# Question 35

## Situation

An unattended Claude Code release pipeline must perform approved read and edit operations without confirmation prompts and emit output parseable by a later stage.

Verification: **SUPPORTED** (100/100)

## Solution

Run Claude Code with -p, pre-approve only the required tools with allowedTools or settings, and capture --output-format json results.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- --output-format json
- structured JSON
- fixed shape

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- non-interactively
- --allowedTools
- permission rules

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Run Claude Code with -p, pre-approve only the required tools with allowedTools or settings, and capture --output-format json results. | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Run Claude Code programmatically – Auto-approve tools](https://code.claude.com/docs/en/headless#auto-approve-tools) (source: references)
- [Claude Code documentation: Run Claude Code programmatically – Get structured output](https://code.claude.com/docs/en/headless#get-structured-output) (source: references)
- [Claude Code documentation: Configure permissions – Permission rule syntax](https://code.claude.com/docs/en/permissions#permission-rule-syntax) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (100/100): Fields: 6 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_035_evidence.json](Question_output/Question_026_040/Question_035/Question_035_evidence.json)
- [Question_035_takeaways.md](Question_output/Question_026_040/Question_035/Question_035_takeaways.md)
- [Question_035_evidence.md](Question_output/Question_026_040/Question_035/Question_035_evidence.md)

# Question 36

## Situation

An Agent SDK service discovers specifically described project skills in .claude/skills, but Claude never invokes them for matching requests when its explicit tools list contains only Read, Grep, and Bash.

Verification: **SUPPORTED** (98/100)

## Solution

Add Skill to the explicit tools list so Claude can invoke the discovered skills while the session remains tightly scoped.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- explicit tools list
- skills allowlist

Verification: **UNSUPPORTED** (72/100)

## Agentic Engineering Concepts

- Agent SDK session
- Skill tool

Verification: **SUPPORTED** (95/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Include Skill whenever passing an explicit tools list in an Agent SDK session. | `DOCUMENTATION_GUIDANCE` |
| Check the skills allowlist and description quality when troubleshooting skills that are not being used. | `DOCUMENTATION_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Code documentation: Agent Skills in the SDK – Set up skills in a session](https://code.claude.com/docs/en/agent-sdk/skills#set-up-skills-in-a-session) (source: references)
- [Claude Code documentation: Agent Skills in the SDK – Skill not being used](https://code.claude.com/docs/en/agent-sdk/skills#skill-not-being-used) (source: references)
- [Claude Code documentation: Agent Skills in the SDK – How skills work with the Agent SDK](https://code.claude.com/docs/en/agent-sdk/skills#how-skills-work-with-the-agent-sdk) (source: references)


## Overall Verification

**FAIL** (72/100): Fields: 4 supported, 1 needing review, 1 unsupported/quotation-not-found; verification status: FAIL; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_036_evidence.json](Question_output/Question_026_040/Question_036/Question_036_evidence.json)
- [Question_036_takeaways.md](Question_output/Question_026_040/Question_036/Question_036_takeaways.md)
- [Question_036_evidence.md](Question_output/Question_026_040/Question_036/Question_036_evidence.md)

# Question 37

## Situation

Two contract-summary prompt revisions fix different sample-case failures, and reviewers disagree which to ship.

Verification: **SUPPORTED** (100/100)

## Solution

Run both revisions and the current prompt on a representative held-out set, score them against the predefined accuracy, completeness, and latency criteria, and ship the best performer.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- accuracy, completeness, and latency criteria
- held-out set
- baseline
- edge cases

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- None

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Run both revisions and the current prompt on a representative held-out set, score them against the predefined accuracy, completeness, and latency criteria, and ship the best performer. | `PRACTICAL_GUIDANCE` |
| Define measurable success criteria and evaluate against a set that mirrors the real task distribution, including edge cases. | `DOCUMENTATION_GUIDANCE_AND_ANTHROPIC_RECOMMENDATION` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Define success criteria and build evaluations – Define your success criteria](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#define-your-success-criteria) (source: references)
- [Claude Platform documentation: Define success criteria and build evaluations – Eval design principles](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#eval-design-principles) (source: references)
- [Claude Platform documentation: Define success criteria and build evaluations – Grade your evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#grade-your-evaluations) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_037_evidence.json](Question_output/Question_026_040/Question_037/Question_037_evidence.json)
- [Question_037_takeaways.md](Question_output/Question_026_040/Question_037/Question_037_takeaways.md)
- [Question_037_evidence.md](Question_output/Question_026_040/Question_037/Question_037_evidence.md)

# Question 38

## Situation

A claims service uses the same four-step process for every claim, only policy interpretation needs language understanding, and auditors require a predictable execution path with a recorded result for each step.

Verification: **SUPPORTED** (100/100)

## Solution

Code the four steps as a fixed workflow, validate the JSON schema in code, call Claude only for policy interpretation, route exceptions to a human adjuster, and log each step's output to build the required audit trail.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- JSON schema
- deterministic check
- logging

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- fixed workflow
- workflows over agents
- human routing step

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use workflows over agents for fixed, well-defined tasks requiring predictability and consistency. | `ANTHROPIC_RECOMMENDATION` |
| Implement schema validation in code. | `DOCUMENTATION_BASED_PRACTICE` |
| Use Claude only for the step requiring language understanding. | `DOCUMENTATION_BASED_PRACTICE` |
| Log each workflow step's output independently of the model. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (99/100)

## Links

- [Anthropic Engineering: Building Effective AI Agents – When (and when not) to use agents](https://www.anthropic.com/engineering/building-effective-agents#when-and-when-not-to-use-agents) (source: explanation, references)
- [Anthropic Engineering: Building Effective AI Agents – Workflow: Prompt chaining](<https://www.anthropic.com/engineering/building-effective-agents#workflow-prompt-chaining>) (source: references)
- [Anthropic Engineering: Building Effective AI Agents – Workflow: Orchestrator-workers](<https://www.anthropic.com/engineering/building-effective-agents#workflow-orchestrator-workers>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (99/100): Fields: 6 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_038_evidence.json](Question_output/Question_026_040/Question_038/Question_038_evidence.json)
- [Question_038_takeaways.md](Question_output/Question_026_040/Question_038/Question_038_takeaways.md)
- [Question_038_evidence.md](Question_output/Question_026_040/Question_038/Question_038_evidence.md)

# Question 39

## Situation

Discovery has documented the editorial process and pain points, but engineering lacks actionable requirements and two teams disagree about the framework.

Verification: **SUPPORTED** (98/100)

## Solution

First, translate the agreed business objective into explicit functional and infrastructure requirements covering inputs, outputs, integrations, acceptance criteria, latency, and data handling before choosing any model, tool, or framework.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- inputs
- outputs
- integrations
- latency
- data handling

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- model
- tool
- framework

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Start with specific, measurable success criteria. | `ANTHROPIC_RECOMMENDATION` |
| Choose the simplest solution that meets the success criteria. | `ANTHROPIC_RECOMMENDATION` |
| Define requirements before making model, tool, or framework choices. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Define success criteria and build evaluations – Define your success criteria](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#define-your-success-criteria) (source: references)
- [Anthropic Engineering: Building effective agents – When (and when not) to use agents](https://www.anthropic.com/engineering/building-effective-agents#when-and-when-not-to-use-agents) (source: references)
- [Claude Platform documentation: Choosing the right model – Establish key criteria](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model#establish-key-criteria) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (98/100): Fields: 6 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_039_evidence.json](Question_output/Question_026_040/Question_039/Question_039_evidence.json)
- [Question_039_takeaways.md](Question_output/Question_026_040/Question_039/Question_039_takeaways.md)
- [Question_039_evidence.md](Question_output/Question_026_040/Question_039/Question_039_evidence.md)

# Question 40

## Situation

A general-purpose Claude assistant handling university application inquiries repeats completed work, loses track of which issue remains open, and must cover areas needing distinct tools and expertise.

Verification: **SUPPORTED** (100/100)

## Solution

Introduce an orchestrator that assigns the inquiry's admissions, scholarship, and housing tasks to dedicated subagents and reconciles their results.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- dedicated subagents
- own context
- orchestrator
- delegation
- tool restrictions

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Introduce an orchestrator that assigns the inquiry's admissions, scholarship, and housing tasks to dedicated subagents and reconciles their results. | `PRACTICAL_GUIDANCE` |
| The orchestrator still tracks progress so delegation does not create gaps. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Subagents in the SDK – Benefits of using subagents](https://code.claude.com/docs/en/agent-sdk/subagents#benefits-of-using-subagents) (source: references)
- [Claude Code documentation: Subagents in the SDK – Tool restrictions](https://code.claude.com/docs/en/agent-sdk/subagents#tool-restrictions) (source: references)
- [Anthropic Engineering: How we built our multi-agent research system – Architecture overview for Research](https://www.anthropic.com/engineering/multi-agent-research-system#architecture-overview-for-research) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (100/100): Fields: 6 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_040_evidence.json](Question_output/Question_026_040/Question_040/Question_040_evidence.json)
- [Question_040_takeaways.md](Question_output/Question_026_040/Question_040/Question_040_takeaways.md)
- [Question_040_evidence.md](Question_output/Question_026_040/Question_040/Question_040_evidence.md)

# Question 41

## Situation

A support team routes summarization and translation through Claude tool calls, parses replies with a regex for an escalation decision, and faces growing latency.

Verification: **SUPPORTED** (100/100)

## Solution

Let Claude summarize and translate directly in its reply, as those tasks need no tool round trip, keep the refund tool for the billing update, and turn the escalation decision into a tool call or schema field, as parsing free text with a regex signals that the structure belongs in a schema.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- regex
- schema
- structured output
- side effects

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- tool call
- model call
- tool round trip

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Let Claude summarize and translate directly in its reply, as those tasks need no tool round trip, and keep the refund tool for the billing update. | `ANTHROPIC_RECOMMENDATION` |
| Turn the escalation decision into a tool call or schema field, as parsing free text with a regex signals that the structure belongs in a schema. | `ANTHROPIC_RECOMMENDATION` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: How tool use works – When to use tools (and when not to)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works#when-to-use-tools-and-when-not-to) (source: references)
- [Claude Platform documentation: How tool use works – The tool-use contract](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works#the-tool-use-contract) (source: references)
- [Claude Platform documentation: How tool use works – Choosing between approaches](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works#choosing-between-approaches) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (100/100): Fields: 6 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_041_evidence.json](Question_output/Question_041_053/Question_041/Question_041_evidence.json)
- [Question_041_takeaways.md](Question_output/Question_041_053/Question_041/Question_041_takeaways.md)
- [Question_041_evidence.md](Question_output/Question_041_053/Question_041/Question_041_evidence.md)

# Question 42

## Situation

Claude's response has stop_reason tool_use and contains one tool_use block for a client-side inventory lookup, preceded by a short text block, while the application defines the tool and runs it in its own code.

Verification: **SUPPORTED** (100/100)

## Solution

Run the lookup with the block's input, then send a new user message containing a tool_result block whose tool_use_id matches the block's id, and call the API again.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- client-side inventory lookup
- API

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Agentic Engineering Concepts

- tool_use block
- tool_result block
- tool_use_id
- client-tool pattern

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Run the lookup with the block's input. | `PRACTICAL_GUIDANCE` |
| Send a new user message containing a tool_result block whose tool_use_id matches the block's id. | `PRACTICAL_GUIDANCE` |
| Call the API again. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: How tool use works – The agentic loop (client tools)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works#the-agentic-loop-client-tools) (source: references)
- [Claude Platform documentation: Handle tool calls – Handling results from client tools](https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls#handling-results-from-client-tools) (source: references)
- [Claude Platform documentation: How tool use works – Where tools run](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works#where-tools-run) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_042_evidence.json](Question_output/Question_041_053/Question_042/Question_042_evidence.json)
- [Question_042_takeaways.md](Question_output/Question_041_053/Question_042/Question_042_takeaways.md)
- [Question_042_evidence.md](Question_output/Question_041_053/Question_042/Question_042_evidence.md)

# Question 43

## Situation

A sales assistant needs cited current public competitor research and a discount-eligibility check against rules in a private database reachable only from the company's backend.

Verification: **SUPPORTED** (100/100)

## Solution

Enable the server-side web search tool for public research, which runs searches on Anthropic's side and returns results with citations to the source pages, and define a custom client tool that the backend runs against the private database for the eligibility check, returning the result as a tool_result.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- private database
- access checks

Verification: **SUPPORTED** (98/100)

## Agentic Engineering Concepts

- server-side web search tool
- custom client tool
- tool_result
- citations

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Enable the server-side web search tool for the public research. | `DOCUMENTATION_GUIDANCE` |
| Define a custom client tool for the eligibility check that the backend runs against the private database, returning the result as a tool_result. | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Web search tool – How web search works](https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool#how-web-search-works) (source: references)
- [Claude Platform documentation: Web search tool – Citations](https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool#citations) (source: references)
- [Claude Platform documentation: How tool use works – Where tools run](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works#where-tools-run) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (98/100): Fields: 6 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_043_evidence.json](Question_output/Question_041_053/Question_043/Question_043_evidence.json)
- [Question_043_takeaways.md](Question_output/Question_041_053/Question_043/Question_043_takeaways.md)
- [Question_043_evidence.md](Question_output/Question_041_053/Question_043/Question_043_evidence.md)

# Question 44

## Situation

A team needs a long-running research agent whose users can disconnect and return later, with reviewer preferences carrying over between sessions.

Verification: **SUPPORTED** (100/100)

## Solution

Anthropic runs the agent loop and keeps each session's event history server-side, while the team chooses a cloud or self-hosted sandbox and attaches the memory store.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- event history
- memory store
- cloud sandbox
- self-hosted sandbox
- storage layer

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- agent loop
- agent harness
- file tools

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| No recommendations identified. | N/A |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Claude Managed Agents overview – How it works](https://platform.claude.com/docs/en/managed-agents/overview#how-it-works) (source: references)
- [Claude Platform documentation: Claude Managed Agents overview – When to use Claude Managed Agents](https://platform.claude.com/docs/en/managed-agents/overview#when-to-use-claude-managed-agents) (source: references)
- [Claude Platform documentation: Using agent memory – Overview](https://platform.claude.com/docs/en/managed-agents/memory#overview) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (100/100): Fields: 6 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_044_evidence.json](Question_output/Question_041_053/Question_044/Question_044_evidence.json)
- [Question_044_takeaways.md](Question_output/Question_041_053/Question_044/Question_044_takeaways.md)
- [Question_044_evidence.md](Question_output/Question_041_053/Question_044/Question_044_evidence.md)

# Question 45

## Situation

A travel-planning agent's tool calls sometimes carry malformed dates, and its final JSON summary sometimes lacks required fields.

Verification: **SUPPORTED** (100/100)

## Solution

Set strict to true on the tool definitions to validate each tool call's parameters against its input schema, and add an output_config format with a JSON schema to guarantee the final summary includes the required fields.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- input schema
- JSON schema
- structured JSON

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- strict tool use
- tool calls
- agentic workflows

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Set strict to true on the tool definitions, so that each tool call's parameters are validated against that tool's input schema. | `DOCUMENTATION_GUIDANCE` |
| Add an output_config format with a JSON schema for the final summary, as JSON outputs control what Claude says in its response. | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Structured outputs – Using both features together](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#using-both-features-together) (source: references)
- [Claude Platform documentation: Structured outputs – Strict tool use](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#strict-tool-use) (source: references)
- [Claude Platform documentation: Structured outputs – Why use structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#why-use-structured-outputs) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (100/100): Fields: 6 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_045_evidence.json](Question_output/Question_041_053/Question_045/Question_045_evidence.json)
- [Question_045_takeaways.md](Question_output/Question_041_053/Question_045/Question_045_takeaways.md)
- [Question_045_evidence.md](Question_output/Question_041_053/Question_045/Question_045_evidence.md)

# Question 46

## Situation

A Claude assistant reviews equipment-warranty claims through evidence extraction, coverage assessment, and a final recommendation, with stage-specific acceptance checks and mandatory return to extraction when evidence is incomplete.

Verification: **SUPPORTED** (100/100)

## Solution

Use a state-aware graph with separate extraction, assessment, and recommendation nodes, allowing conditional return paths and evaluating each node against its own acceptance criteria.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- separate extraction, assessment, and recommendation nodes
- stage-specific criteria
- state-aware graph
- conditional edges
- transition logic

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Test each transition. | `ANTHROPIC_RECOMMENDATION` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [LangChain documentation: LangGraph Graph API overview – Conditional edges](https://docs.langchain.com/oss/python/langgraph/graph-api#conditional-edges) (source: references)
- [LangChain documentation: LangGraph Graph API overview – StateGraph](https://docs.langchain.com/oss/python/langgraph/graph-api#stategraph) (source: references)
- [Anthropic Engineering: Building effective agents – When and how to use frameworks](https://www.anthropic.com/engineering/building-effective-agents#when-and-how-to-use-frameworks) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_046_evidence.json](Question_output/Question_041_053/Question_046/Question_046_evidence.json)
- [Question_046_takeaways.md](Question_output/Question_041_053/Question_046/Question_046_takeaways.md)
- [Question_046_evidence.md](Question_output/Question_041_053/Question_046/Question_046_evidence.md)

# Question 47

## Situation

A long-running research agent on Claude Sonnet 5 makes many tool calls, and a developer plans to count tokens after each call and insert remaining-token notes so Claude can pace its work before the context window fills.

Verification: **SUPPORTED** (100/100)

## Solution

Sonnet 5 already receives its total budget in the system prompt of every request and a remaining-capacity update after each tool call from the API, so the custom note is unnecessary.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- context window
- system prompt
- tokens

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- research agent
- tool calls
- context awareness
- task budgets

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Remove the custom counting step to save the tokens each note would add. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Context windows – Context awareness](https://platform.claude.com/docs/en/build-with-claude/context-windows#context-awareness) (source: references)
- [Claude Platform documentation: Context windows – How it works](https://platform.claude.com/docs/en/build-with-claude/context-windows#how-it-works) (source: references)
- [Claude Platform documentation: Context windows – Context window sizes by model](<https://platform.claude.com/docs/en/build-with-claude/context-windows#context-window-sizes-by-model>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (100/100): Fields: 6 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_047_evidence.json](Question_output/Question_041_053/Question_047/Question_047_evidence.json)
- [Question_047_takeaways.md](Question_output/Question_041_053/Question_047/Question_047_takeaways.md)
- [Question_047_evidence.md](Question_output/Question_041_053/Question_047/Question_047_evidence.md)

# Question 48

## Situation

A legal assistant caches a 60,000-token case file in each conversation, but most follow-ups after lawyers’ 10-to-30-minute review intervals show cache misses and slow first tokens, while a classifier reuses its short system prompt several times a minute.

Verification: **SUPPORTED** (100/100)

## Solution

Use a 1-hour TTL on the case-file cache_control for the conversations, and keep the 5-minute cache for the classifier, which refreshes at no extra cost.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- TTL
- cache misses
- cache hits
- time to first token

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- None

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use the 1-hour cache for prompts used less often than every five minutes but more often than every hour. | `ANTHROPIC_RECOMMENDATION` |
| Keep prompts reused more often than every five minutes on the 5-minute cache. | `PRACTICAL_GUIDANCE` |
| Confirm the change using the response's cache_creation details. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Prompt caching – When to use the 1-hour cache](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#when-to-use-the-1-hour-cache) (source: references)
- [Claude Platform documentation: Prompt caching – 1-hour cache duration](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#1-hour-cache-duration) (source: references)
- [Claude Platform documentation: Prompt caching – Mixing different TTLs](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#mixing-different-ttls) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (90/100): Fields: 6 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_048_evidence.json](Question_output/Question_041_053/Question_048/Question_048_evidence.json)
- [Question_048_takeaways.md](Question_output/Question_041_053/Question_048/Question_048_takeaways.md)
- [Question_048_evidence.md](Question_output/Question_041_053/Question_048/Question_048_evidence.md)

# Question 49

## Situation

A recurring recoverable tool error can keep the agent loop running for hours without a predictable cost bound or clear early-stop signal while recovery from occasional failures must remain possible.

Verification: **SUPPORTED** (92/100)

## Solution

Count iterations and stop with an explicit max-turns error once a set limit is reached, while still returning tool failures to Claude as is_error results so that it can retry or adapt its approach.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- agent loop
- max_turns
- error_max_turns
- tool_result blocks
- is_error
- maximum number of iterations
- upper bound on calls and cost
- explicit max-turns error

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Count iterations and stop with an explicit max-turns error once a set limit is reached. | `PRACTICAL_GUIDANCE` |
| Return tool failures as tool_result blocks with is_error set to true to preserve recovery behavior. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: How the agent loop works – Turns and budget](https://code.claude.com/docs/en/agent-sdk/agent-loop#turns-and-budget) (source: references)
- [Claude Platform documentation: Build a tool-using agent – Ring 4: Error handling](https://platform.claude.com/docs/en/agents-and-tools/tool-use/build-a-tool-using-agent#ring-4-error-handling) (source: references)
- [Claude Platform documentation: Build a tool-using agent – Ring 2: The agentic loop](https://platform.claude.com/docs/en/agents-and-tools/tool-use/build-a-tool-using-agent#ring-2-the-agentic-loop) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (90/100): Fields: 6 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_049_evidence.json](Question_output/Question_041_053/Question_049/Question_049_evidence.json)
- [Question_049_takeaways.md](Question_output/Question_041_053/Question_049/Question_049_takeaways.md)
- [Question_049_evidence.md](Question_output/Question_041_053/Question_049/Question_049_evidence.md)

# Question 50

## Situation

A content-moderation assistant passes its overall offline evaluation, but false negatives on harmful content are concentrated in a small adversarial slice of the test set.

Verification: **SUPPORTED** (100/100)

## Solution

Launch to a small cohort with a separate pass threshold on the adversarial slice, screen inputs with a lightweight model first, monitor flagged outputs, and keep a tested rollback ready.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- false negatives
- test set
- pass threshold
- lightweight model
- rollback

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- harmlessness-screen pattern
- guardrails
- offline evaluation
- adversarial slice
- real traffic

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Give the adversarial slice its own threshold. | `PRACTICAL_GUIDANCE` |
| Launch to a small cohort while testing the threshold on real traffic. | `PRACTICAL_GUIDANCE` |
| Place a lightweight screening model in front of the main model as a second, independent control. | `ANTHROPIC_RECOMMENDATION` |
| Monitor flagged outputs to improve the guardrails. | `PRACTICAL_GUIDANCE` |
| Keep a tested rollback ready so regressions can be undone quickly. | `PRACTICAL_GUIDANCE` |
| Expand only after obtaining evidence from the slice that matters most. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Mitigate jailbreaks and prompt injections – Jailbreaks and direct prompt injection](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks#jailbreaks-and-direct-prompt-injection) (source: references)
- [Claude Platform documentation: Mitigate jailbreaks and prompt injections – Continuous monitoring](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks#continuous-monitoring) (source: references)
- [Anthropic Engineering: Demystifying evals for AI agents – How evals fit with other methods for a holistic understanding of agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#how-evals-fit-with-other-methods-for-a-holistic-understanding-of-agents) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (88/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_050_evidence.json](Question_output/Question_041_053/Question_050/Question_050_evidence.json)
- [Question_050_takeaways.md](Question_output/Question_041_053/Question_050/Question_050_takeaways.md)
- [Question_050_evidence.md](Question_output/Question_041_053/Question_050/Question_050_evidence.md)

# Question 51

## Situation

A Python backend needs typed requests and responses, while an embedded device can only make plain HTTPS calls with a minimal JSON library.

Verification: **SUPPORTED** (98/100)

## Solution

The Python service can use the official SDK, which automatically sends the authentication, version, and content-type headers and returns typed response models instead of raw JSON dictionaries, while the device must send its API key, an anthropic-version header, content-type application/json, and a JSON body to the Messages endpoint and parse the JSON response itself.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- official SDK
- streaming accumulation
- automatic retries
- plain HTTPS calls
- minimal JSON library
- typed response models
- raw JSON dictionaries
- REST API
- JSON body

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- Messages API

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| No recommendations identified. | N/A |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: API overview – Authentication](https://platform.claude.com/docs/en/api/overview#authentication) (source: references)
- [Claude Platform documentation: SDKs, CLI, and libraries – Client SDKs](https://platform.claude.com/docs/en/cli-sdks-libraries/overview#client-sdks) (source: references)
- [Claude Platform documentation: Python SDK – Type system](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/python#type-system) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_051_evidence.json](Question_output/Question_041_053/Question_051/Question_051_evidence.json)
- [Question_051_takeaways.md](Question_output/Question_041_053/Question_051/Question_051_takeaways.md)
- [Question_051_evidence.md](Question_output/Question_041_053/Question_051/Question_051_evidence.md)

# Question 52

## Situation

A web application appends every signed-in user's turns to one server-side conversation history, causing users to see details from other people's conversations.

Verification: **SUPPORTED** (100/100)

## Solution

Store a separate history for each user and conversation, load it only after checking that the authenticated user owns it, and send just that history with each request to the API.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- Access checks

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- Messages API
- full conversation
- server-side conversation history

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Keep access checks next to the data so the boundary remains enforceable and auditable. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Using the Messages API – Multiple conversational turns](https://platform.claude.com/docs/en/build-with-claude/working-with-messages#multiple-conversational-turns) (source: references)
- [Claude Code documentation: Securely deploying AI agents – Security boundaries](https://code.claude.com/docs/en/agent-sdk/secure-deployment#security-boundaries) (source: references)
- [Claude Platform documentation: API and data retention – How Anthropic approaches data retention](<https://platform.claude.com/docs/en/manage-claude/api-and-data-retention#how-anthropic-approaches-data-retention>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_052_evidence.json](Question_output/Question_041_053/Question_052/Question_052_evidence.json)
- [Question_052_takeaways.md](Question_output/Question_041_053/Question_052/Question_052_takeaways.md)
- [Question_052_evidence.md](Question_output/Question_041_053/Question_052/Question_052_evidence.md)

# Question 53

## Situation

Requests containing six strict tools and a JSON output schema fail with a complexity error after adding a new tool with eight optional parameters.

Verification: **SUPPORTED** (100/100)

## Solution

Optional parameters across all strict schemas share a limit of 24, so make defaultable parameters required and keep strict only on critical tools.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- JSON output schemas
- optional parameters
- Union types
- grammar's state space

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- strict tools
- strict tool counts

Verification: **SUPPORTED** (96/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Mark only critical tools as strict. | `DOCUMENTATION_GUIDANCE` |
| Make parameters required where a sensible default exists. | `DOCUMENTATION_GUIDANCE` |
| Flatten nested structures. | `DOCUMENTATION_GUIDANCE` |
| Split tools across requests. | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Structured outputs – Explicit limits](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#explicit-limits) (source: references)
- [Claude Platform documentation: Structured outputs – Tips for reducing schema complexity](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#tips-for-reducing-schema-complexity) (source: references)
- [Claude Platform documentation: Structured outputs – Strict tool use](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#strict-tool-use) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (96/100): Fields: 6 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_053_evidence.json](Question_output/Question_041_053/Question_053/Question_053_evidence.json)
- [Question_053_takeaways.md](Question_output/Question_041_053/Question_053/Question_053_takeaways.md)
- [Question_053_evidence.md](Question_output/Question_041_053/Question_053/Question_053_evidence.md)

# Full complete takeaways — Full_Practice_Exam_6

# Question 1

## Situation

A long-running support-operations agent starts ignoring its initial rule against restarting production services without a ticket number, with compact_boundary messages appearing shortly before each lapse.

Verification: **SUPPORTED** (100/100)

## Solution

Move the rule against restarting production services without a ticket number into the project's CLAUDE.md, loaded through settingSources, and add summary instructions there telling the compactor what it must preserve.

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## CS Concepts

- None

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- context window
- Compaction
- compact_boundary
- CLAUDE.md
- settingSources
- summary instructions

Verification: **SUPPORTED** (95/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Move the rule into the project's CLAUDE.md, loaded through settingSources, and add summary instructions there that tell the compactor what it must preserve. | `PRACTICAL_GUIDANCE` |
| Place persistent rules in CLAUDE.md, loaded through settingSources, rather than in the initial prompt. | `DOCUMENTATION_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Code documentation: How the agent loop works – Automatic compaction](https://code.claude.com/docs/en/agent-sdk/agent-loop#automatic-compaction) (source: references)
- [Claude Code documentation: How the agent loop works – What consumes context](https://code.claude.com/docs/en/agent-sdk/agent-loop#what-consumes-context) (source: references)
- [Claude Code documentation: How Claude remembers your project – When to add to CLAUDE.md](https://code.claude.com/docs/en/memory#when-to-add-to-claude-md) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 3 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_001_evidence.json](Question_output/Question_001_015/Question_001/Question_001_evidence.json)
- [Question_001_takeaways.md](Question_output/Question_001_015/Question_001/Question_001_takeaways.md)
- [Question_001_evidence.md](Question_output/Question_001_015/Question_001/Question_001_evidence.md)

# Question 2

## Situation

A research agent preloads up to 150,000 tokens of search results, causing wasted context, high latency, and missed files added during the task.

Verification: **NEEDS_HUMAN_REVIEW** (80/100)

## Solution

Give the agent lightweight references such as file paths and stored queries, and let it load the content it needs through tools as the task progresses.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- embedding search

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Agentic Engineering Concepts

- context engineering
- "just in time" context strategies
- lightweight identifiers
- use tools to load data into context at runtime
- hybrid designs

Verification: **SUPPORTED** (90/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Give the agent lightweight references such as file paths and stored queries, and let it load the content it needs through tools as the task progresses | `DOCUMENTATION_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Anthropic Engineering: Effective context engineering for AI agents – Context retrieval and agentic search](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents#context-retrieval-and-agentic-search) (source: references)
- [Anthropic Engineering: Effective context engineering for AI agents – Why context engineering is important to building capable agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents#why-context-engineering-is-important-to-building-capable-agents) (source: references)
- [Anthropic Engineering: Effective context engineering for AI agents – Context engineering for long-horizon tasks](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents#context-engineering-for-long-horizon-tasks) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (80/100): Fields: 2 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_002_evidence.json](Question_output/Question_001_015/Question_002/Question_002_evidence.json)
- [Question_002_takeaways.md](Question_output/Question_001_015/Question_002/Question_002_takeaways.md)
- [Question_002_evidence.md](Question_output/Question_001_015/Question_002/Question_002_evidence.md)

# Question 3

## Situation

During onboarding, junior engineers need teaching responses and repository knowledge, while experienced engineers need to retain their usual concise behavior.

Verification: **SUPPORTED** (100/100)

## Solution

Have junior engineers select the Explanatory or Learning output style for their sessions, keep experienced engineers on their default or Concise style, and put repository build commands and conventions in the project's CLAUDE.md, which stays loaded whichever style is active.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- output style
- CLAUDE.md

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use an output style when you want every response in a certain voice or format, or Claude in a different role. | `DOCUMENTATION_GUIDANCE` |
| Use CLAUDE.md for what Claude should know and an output style for how it responds. | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Output styles – Choose between an output style and other features](https://code.claude.com/docs/en/output-styles#choose-between-an-output-style-and-other-features) (source: references)
- [Claude Code documentation: Output styles – Built-in output styles](https://code.claude.com/docs/en/output-styles#built-in-output-styles) (source: references)
- [Claude Code documentation: How Claude remembers your project – When to add to CLAUDE.md](https://code.claude.com/docs/en/memory#when-to-add-to-claude-md) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (100/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_003_evidence.json](Question_output/Question_001_015/Question_003/Question_003_evidence.json)
- [Question_003_takeaways.md](Question_output/Question_001_015/Question_003/Question_003_takeaways.md)
- [Question_003_evidence.md](Question_output/Question_001_015/Question_003/Question_003_evidence.md)

# Question 4

## Situation

Claude Code stops before completing multi-part requests whose completion depends on reading the conversation rather than checking files or exit codes.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Configure a Stop hook of type prompt that sends the hook input and the team's prompt to a Claude model, which returns structured JSON with a decision on whether to continue based on whether the conversation's request is complete.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- structured JSON

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- Stop hook
- prompt-based hooks
- hook input
- Agent hooks

Verification: **UNSUPPORTED** (70/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use a Stop hook of type prompt to judge whether a conversation's request is complete when the check requires only configuration. | `DOCUMENTATION_BASED_PRACTICE` |
| Consider Agent hooks when the check needs tool access. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Hooks reference – Prompt-based hooks](https://code.claude.com/docs/en/hooks#prompt-based-hooks) (source: references)
- [Claude Code documentation: Hooks reference – How prompt-based hooks work](https://code.claude.com/docs/en/hooks#how-prompt-based-hooks-work) (source: references)
- [Claude Code documentation: Hooks reference – Hook events](https://code.claude.com/docs/en/hooks#hook-events) (source: references)

## Overall Verification

**FAIL** (70/100): Fields: 3 supported, 1 needing review, 1 unsupported/quotation-not-found; verification status: FAIL; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_004_evidence.json](Question_output/Question_001_015/Question_004/Question_004_evidence.json)
- [Question_004_takeaways.md](Question_output/Question_001_015/Question_004/Question_004_takeaways.md)
- [Question_004_evidence.md](Question_output/Question_001_015/Question_004/Question_004_evidence.md)

# Question 5

## Situation

A contract-review SaaS accepts client-supplied file_id values while all customers share one workspace and API key, potentially exposing another customer's files.

Verification: **SUPPORTED** (100/100)

## Solution

Create a separate workspace for each customer and access its files only with an API key scoped to that workspace, the isolation boundary for files; keep file IDs on the server, map each customer's documents in the application database, and resolve a document choice to a file_id only after an ownership check.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- Files API
- file_id
- workspace
- API key
- isolation boundary
- application database
- ownership check
- untrusted sources
- multi-tenant application
- hard isolation
- server-side references

Verification: **NEEDS_HUMAN_REVIEW** (80/100)

## Agentic Engineering Concepts

- None

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Never accept file_id values from end users or other untrusted sources. | `DOCUMENTATION_GUIDANCE` |
| Keep file IDs on the server, map each customer's documents in the application database, and resolve a document choice to a file_id only after an ownership check. | `PRACTICAL_GUIDANCE` |
| For a multi-tenant application, use a separate workspace for each tenant. | `DOCUMENTATION_GUIDANCE` |
| Access files that must stay separate only with keys scoped to their workspace. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Files API – How the Files API works](https://platform.claude.com/docs/en/build-with-claude/files#how-the-files-api-works) (source: references)
- [Claude Platform documentation: Files API – File lifecycle](https://platform.claude.com/docs/en/build-with-claude/files#data-retention) (source: references)
- [Claude Platform documentation: Files API – File expiration](https://platform.claude.com/docs/en/build-with-claude/files#file-expiration) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (80/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_005_evidence.json](Question_output/Question_001_015/Question_005/Question_005_evidence.json)
- [Question_005_takeaways.md](Question_output/Question_001_015/Question_005/Question_005_takeaways.md)
- [Question_005_evidence.md](Question_output/Question_001_015/Question_005/Question_005_evidence.md)

# Question 6

## Situation

Users wait too long for streamed code edits to finish, while the service relies on prompt caching and the product manager is concerned about answer quality.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Fast mode runs the same model with no change to intelligence or capabilities, delivers up to 2.5 times faster output mainly through output tokens per second rather than time to first token, costs a multiplier on standard rates, and invalidates the prompt cache when switching between fast and standard speed.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- output tokens per second
- time to first token

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- prompt caching

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use one speed consistently for requests that share the cached system prompt. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Fast mode – How fast mode works](https://platform.claude.com/docs/en/build-with-claude/fast-mode#how-fast-mode-works) (source: references)
- [Claude Platform documentation: Fast mode – Pricing](https://platform.claude.com/docs/en/build-with-claude/fast-mode#pricing) (source: references)
- [Claude Platform documentation: Fast mode – Considerations](https://platform.claude.com/docs/en/build-with-claude/fast-mode#considerations) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 3 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_006_evidence.json](Question_output/Question_001_015/Question_006/Question_006_evidence.json)
- [Question_006_takeaways.md](Question_output/Question_001_015/Question_006/Question_006_takeaways.md)
- [Question_006_evidence.md](Question_output/Question_001_015/Question_006/Question_006_evidence.md)

# Question 7

## Situation

A Claude engineering assistant that reads partner API documentation from the web and proposes repository code changes introduces threats beyond existing web attacks and infrastructure failures.

Verification: **SUPPORTED** (100/100)

## Solution

Cover prompt injection, context-data leakage, jailbreak attempts, and unsafe generated output that evades the application's intended safety controls.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- threat model
- web attacks
- infrastructure failures
- data and execution boundaries

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Agentic Engineering Concepts

- prompt injection
- context-data leakage
- jailbreak attempts
- unsafe generated output
- direct attacks
- indirect prompt injection

Verification: **SUPPORTED** (95/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Cover prompt injection, context-data leakage, jailbreak attempts, and unsafe generated output that evades the application's intended safety controls. | `PRACTICAL_GUIDANCE` |
| Add these categories to the existing web and infrastructure threats rather than replace them. | `PRACTICAL_GUIDANCE` |
| Map each threat category to real data and execution boundaries. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Mitigate jailbreaks and prompt injections – Indirect prompt injection](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks#indirect-prompt-injection) (source: references)
- [Claude Platform documentation: Mitigate jailbreaks and prompt injections – Jailbreaks and direct prompt injection](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks#jailbreaks-and-direct-prompt-injection) (source: references)
- [OWASP Gen AI Security Project: LLM01:2025 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_007_evidence.json](Question_output/Question_001_015/Question_007/Question_007_evidence.json)
- [Question_007_takeaways.md](Question_output/Question_001_015/Question_007/Question_007_takeaways.md)
- [Question_007_evidence.md](Question_output/Question_001_015/Question_007/Question_007_evidence.md)

# Question 8

## Situation

A team is comparing Claude models for retail support ticket routing under competing quality, latency, and cost constraints that the product owner has not ranked.

Verification: **SUPPORTED** (100/100)

## Solution

Assess quality, latency, and cost together by evaluating candidate models on the actual routing workload, then select a model whose tradeoffs satisfy the feature's combined requirements.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Verification: **NEEDS_HUMAN_REVIEW** (0/100)

## Agentic Engineering Concepts

- model choice
- effort parameter
- evaluation set

Verification: **UNSUPPORTED** (45/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Assess quality, latency, and cost together and select a model whose tradeoffs satisfy the feature's combined requirements. | `PRACTICAL_GUIDANCE` |
| Evaluate candidate models on the actual routing workload. | `PRACTICAL_GUIDANCE` |
| Build a good evaluation set from real tickets to compare options. | `PRACTICAL_GUIDANCE` |
| Revisit the model choice if priorities change later. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Choosing the right model – Establish key criteria](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model#establish-key-criteria) (source: references)
- [Claude Platform documentation: Choosing the right model – Model selection matrix](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model#model-selection-matrix) (source: references)
- [Claude Platform documentation: Choosing the right model – Decide whether to upgrade or change models](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model#decide-whether-to-upgrade-or-change-models) (source: references)

## Overall Verification

**FAIL** (0/100): Fields: 3 supported, 1 needing review, 1 unsupported/quotation-not-found; verification status: FAIL; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_008_evidence.json](Question_output/Question_001_015/Question_008/Question_008_evidence.json)
- [Question_008_takeaways.md](Question_output/Question_001_015/Question_008/Question_008_takeaways.md)
- [Question_008_evidence.md](Question_output/Question_001_015/Question_008/Question_008_evidence.md)

# Question 9

## Situation

A nightly Message Batches job has errored and expired document-analysis requests, creating a need to match results to source documents and avoid reprocessing successful work.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Give each request a unique custom_id, store its link to the source document before submitting, and join results on that ID; check each result's type, store succeeded outputs, and build a new batch only from expired requests and errored ones caused by server errors.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- Message Batches
- custom_id
- result types
- server errors
- join results
- retry

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- None

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Check each result's type, store succeeded outputs, and build a new batch only from expired requests and errored ones caused by server errors. | `PRACTICAL_GUIDANCE` |
| Correct invalid requests before resubmitting them. | `PRACTICAL_GUIDANCE` |
| Give each request a unique, meaningful custom_id, store its link to the source document before submission, and join results on that ID. | `ANTHROPIC_RECOMMENDATION` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Batch processing – Retrieving batch results](https://platform.claude.com/docs/en/build-with-claude/batch-processing#retrieving-batch-results) (source: references)
- [Claude Platform documentation: Batch processing – Best practices for effective batching](https://platform.claude.com/docs/en/build-with-claude/batch-processing#best-practices-for-effective-batching) (source: references)
- [Claude Platform documentation: Batch processing – Prepare and create your batch](https://platform.claude.com/docs/en/build-with-claude/batch-processing#prepare-and-create-your-batch) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_009_evidence.json](Question_output/Question_001_015/Question_009/Question_009_evidence.json)
- [Question_009_takeaways.md](Question_output/Question_001_015/Question_009/Question_009_takeaways.md)
- [Question_009_evidence.md](Question_output/Question_001_015/Question_009/Question_009_evidence.md)

# Question 10

## Situation

A platform engineer needs to distinguish packaging a returns-handling playbook with helper scripts from providing live access to order and inventory systems for several product teams.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Use a Skill to package task-specific instructions, optional scripts, and supporting files that load progressively as needed; use an MCP server to expose tools, resources, and prompts through the Model Context Protocol and a standard client interface to the live order and inventory systems.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- standard client interface

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- Skill
- MCP server
- loads Skills progressively
- Model Context Protocol

Verification: **SUPPORTED** (95/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use a Skill to package task instructions, scripts, and supporting resources for loading as needed. | `PRACTICAL_GUIDANCE` |
| Use an MCP server to expose tools, resources, and prompts through a standard client interface. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Agent Skills overview – How Skills work](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview#how-skills-work) (source: references)
- [Model Context Protocol: Understanding MCP servers – Core Server Features](https://modelcontextprotocol.io/docs/learn/server-concepts#core-server-features) (source: references)
- [Claude Platform documentation: Agent Skills overview – Skill structure](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview#skill-structure) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_010_evidence.json](Question_output/Question_001_015/Question_010/Question_010_evidence.json)
- [Question_010_takeaways.md](Question_output/Question_001_015/Question_010/Question_010_takeaways.md)
- [Question_010_evidence.md](Question_output/Question_001_015/Question_010/Question_010_evidence.md)

# Question 11

## Situation

Claude Code sessions routed through an internal gateway start with much of the context window consumed by MCP tool definitions.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Set ENABLE_TOOL_SEARCH to true to restore on-demand loading of MCP tools through the gateway, which forwards tool_reference blocks unchanged, without changing the servers.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- proxies

Verification: **SUPPORTED** (90/100)

## Agentic Engineering Concepts

- context window
- tool definitions
- MCP servers
- tool search
- tool_reference blocks
- server instructions
- on-demand loading

Verification: **SUPPORTED** (90/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Set ENABLE_TOOL_SEARCH to true to restore on-demand loading of MCP tools through the gateway. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Connect Claude Code to tools via MCP – Configure tool search](https://code.claude.com/docs/en/mcp#configure-tool-search) (source: references)
- [Claude Code documentation: Connect Claude Code to tools via MCP – Scale with MCP tool search](https://code.claude.com/docs/en/mcp#scale-with-mcp-tool-search) (source: references)
- [Claude Code documentation: How the agent loop works – Keep context efficient](https://code.claude.com/docs/en/agent-sdk/agent-loop#keep-context-efficient) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_011_evidence.json](Question_output/Question_001_015/Question_011/Question_011_evidence.json)
- [Question_011_takeaways.md](Question_output/Question_001_015/Question_011/Question_011_takeaways.md)
- [Question_011_evidence.md](Question_output/Question_001_015/Question_011/Question_011_evidence.md)

# Question 12

## Situation

A production Claude API key used by two customer-order services was exposed in a public GitHub repository for three days and shows usage from unfamiliar regions.

Verification: **SUPPORTED** (100/100)

## Solution

Immediately revoke the exposed key in the Console, create a replacement key, and store it in a secrets manager outside version control for both services.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- API key
- secrets manager
- version control

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- None

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Immediately revoke a suspected compromised key in the Console, generate a new key, and keep it in secure storage such as a secrets management system, out of version control. | `ANTHROPIC_RECOMMENDATION` |
| Move both services to the new key. | `PRACTICAL_GUIDANCE` |
| Afterward, investigate the activity and contact support if suspicious usage continues. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Help Center: What should I do if I suspect my API key has been compromised?](https://support.claude.com/en/articles/8384961-what-should-i-do-if-i-suspect-my-api-key-has-been-compromised) (source: references)
- [Claude Help Center: API Key Best Practices – Anthropic's Partnership with GitHub for API Key Protection](https://support.claude.com/en/articles/9767949-api-key-best-practices-keeping-your-keys-safe-and-secure#h_9689e97cd8) (source: references)
- [Claude Help Center: API Key Best Practices – Securely Handling API Keys with environment Variables and Secrets](https://support.claude.com/en/articles/9767949-api-key-best-practices-keeping-your-keys-safe-and-secure#h_83ebfce234) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (95/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_012_evidence.json](Question_output/Question_001_015/Question_012/Question_012_evidence.json)
- [Question_012_takeaways.md](Question_output/Question_001_015/Question_012/Question_012_takeaways.md)
- [Question_012_evidence.md](Question_output/Question_001_015/Question_012/Question_012_evidence.md)

# Question 13

## Situation

A museum's Claude heritage assistant produces catalog descriptions with incorrect dates that downstream tools publish as facts, creating an accuracy problem across thousands of descriptions.

Verification: **UNSUPPORTED** (60/100)

## Solution

Verify important claims against trusted sources and validate outputs before downstream systems treat generated statements as reliable factual records.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- validate outputs
- automated checks

Verification: **SUPPORTED** (90/100)

## Agentic Engineering Concepts

- hallucinations
- restricting Claude to provided documents
- asking it to quote sources directly
- citations
- Human review

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Verify important claims against trusted sources and validate outputs before downstream systems treat generated statements as reliable factual records. | `PRACTICAL_GUIDANCE` |
| Restrict Claude to provided documents, ask it to quote sources directly, and use citations to link each claim to its source passage for code to check. | `ANTHROPIC_RECOMMENDATION` |
| Flag unsupported dates instead of publishing them. | `PRACTICAL_GUIDANCE` |
| Use human review as an escalation path for claims that automated checks cannot settle. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Reduce hallucinations – Basic hallucination minimization strategies](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations#basic-hallucination-minimization-strategies) (source: references)
- [Claude Platform documentation: Reduce hallucinations – Advanced techniques](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations#advanced-techniques) (source: references)
- [Claude Platform documentation: Citations – How citations work](https://platform.claude.com/docs/en/build-with-claude/citations#how-citations-work) (source: references)

## Overall Verification

**FAIL** (60/100): Fields: 3 supported, 1 needing review, 1 unsupported/quotation-not-found; verification status: FAIL; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_013_evidence.json](Question_output/Question_001_015/Question_013/Question_013_evidence.json)
- [Question_013_takeaways.md](Question_output/Question_001_015/Question_013/Question_013_takeaways.md)
- [Question_013_evidence.md](Question_output/Question_001_015/Question_013/Question_013_evidence.md)

# Question 14

## Situation

A claims-triage prompt succeeds on ten development examples but fails on real claims with multiple dates and conflicting adjuster notes, and the team cannot show which proposed wording fix helps.

Verification: **SUPPORTED** (100/100)

## Solution

Collect representative failing claims, record the correct decision for each, add them to the evaluation set, and compare each proposed wording against that set, including the ten original examples, to identify improvements and regressions.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- test cases
- evaluation set
- regressions

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- engineering prompts

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Collect representative failing claims, record the correct decision for each, add them to the evaluation set, and compare each proposed wording against that set. | `PRACTICAL_GUIDANCE` |
| Define success criteria and test against them before engineering prompts. | `ANTHROPIC_RECOMMENDATION` |
| Choose the winning wording based on evidence. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Define success criteria and build evaluations – Build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#build-evaluations) (source: references)
- [Claude Platform documentation: Prompting best practices – Use examples effectively](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#use-examples-effectively) (source: references)
- [Anthropic Engineering: Demystifying evals for AI agents – Collect tasks for the initial eval dataset](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#collect-tasks-for-the-initial-eval-dataset) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_014_evidence.json](Question_output/Question_001_015/Question_014/Question_014_evidence.json)
- [Question_014_takeaways.md](Question_output/Question_001_015/Question_014/Question_014_takeaways.md)
- [Question_014_evidence.md](Question_output/Question_001_015/Question_014/Question_014_evidence.md)

# Question 15

## Situation

A team is building a scheduled Python repository maintenance service that needs file and command tools, permission controls, an existing agent loop, and a session that can resume the next day.

Verification: **SUPPORTED** (100/100)

## Solution

Use the Claude Agent SDK's query function with an explicit allowed-tools list and a permission mode so its built-in loop runs the file and command tools, and resume the stored session ID on the next run.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- scheduling
- tests

Verification: **SUPPORTED** (90/100)

## Agentic Engineering Concepts

- agent loop
- built-in tools
- allowed-tools list
- permission mode
- tool execution
- sessions

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use the Claude Agent SDK's query function with an explicit allowed-tools list and a permission mode, so its built-in loop runs the file and command tools, and resume the stored session ID on the next run. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: How the agent loop works – The loop at a glance](https://code.claude.com/docs/en/agent-sdk/agent-loop#the-loop-at-a-glance) (source: explanation)
- [Claude Code documentation: How the agent loop works – Tool execution](https://code.claude.com/docs/en/agent-sdk/agent-loop#tool-execution) (source: explanation)
- [Claude Code documentation: Agent SDK overview – Capabilities](https://code.claude.com/docs/en/agent-sdk/overview#capabilities) (source: references)
- [Claude Code documentation: Agent SDK overview – Compare the Agent SDK to other Claude tools](https://code.claude.com/docs/en/agent-sdk/overview#compare-the-agent-sdk-to-other-claude-tools) (source: references)
- [Claude Code documentation: How the agent loop works – Sessions and continuity](https://code.claude.com/docs/en/agent-sdk/agent-loop#sessions-and-continuity) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_015_evidence.json](Question_output/Question_001_015/Question_015/Question_015_evidence.json)
- [Question_015_takeaways.md](Question_output/Question_001_015/Question_015/Question_015_takeaways.md)
- [Question_015_evidence.md](Question_output/Question_001_015/Question_015/Question_015_evidence.md)

# Question 16

## Situation

A bank's phone-based voice assistant specification mixes functional and infrastructure requirements.

Verification: **SUPPORTED** (100/100)

## Solution

Classify answering balance questions and handing off on request as functional requirements, and handling 300 concurrent calls as an infrastructure requirement that drives the rate-limit tier, capacity planning, and load testing before launch.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- functional requirements
- infrastructure requirements
- Concurrency
- rate-limit tier
- capacity planning
- load testing
- request and token throughput
- latency
- test cases
- monitoring

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- hand off to an agent on request
- conversation tests

Verification: **SUPPORTED** (90/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Translate 300 concurrent calls into requests and tokens per minute before launch. | `PRACTICAL_GUIDANCE` |
| Plan and load test concurrency as an infrastructure requirement, and give the operations team clear monitoring targets. | `PRACTICAL_GUIDANCE` |
| Turn the functional requirements into test cases for the correct account balance and a transfer whenever a caller asks for a person. | `PRACTICAL_GUIDANCE` |
| Keep functional requirements separate from infrastructure items, evaluate behavior with conversation tests, and address capacity and latency in the platform design. | `PRACTICAL_GUIDANCE` |
| Give each requirement an owner and a way to verify it before launch. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Define success criteria and build evaluations – Common success criteria](https://platform.claude.com/docs/en/test-and-evaluate/define-success#common-success-criteria) (source: references)
- [Claude Platform documentation: Rate limits – About rate limits](https://platform.claude.com/docs/en/api/rate-limits#about-rate-limits) (source: references)
- [Claude Platform documentation: Reduce latency – How to measure latency](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-latency#how-to-measure-latency) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (90/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_016_evidence.json](Question_output/Question_016_030/Question_016/Question_016_evidence.json)
- [Question_016_takeaways.md](Question_output/Question_016_030/Question_016/Question_016_takeaways.md)
- [Question_016_evidence.md](Question_output/Question_016_030/Question_016/Question_016_evidence.md)

# Question 17

## Situation

After a document-analysis agent moved from Claude Sonnet 5.5 to Claude Opus 5.5 without changing request parameters, evaluations showed shorter analyses and fewer tool calls than expected, with no effort value set in any request.

Verification: **SUPPORTED** (100/100)

## Solution

Set output_config effort to high explicitly and re-run the evaluations, as Claude Opus 5.5 defaults to medium effort while Claude Sonnet 5.5 defaults to high.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- effort
- tool calls

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Set output_config effort to high explicitly and re-run the evaluations. | `PRACTICAL_GUIDANCE` |
| Then decide whether high is enough or whether xhigh is worth the extra tokens for this workload. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Effort – How effort works](https://platform.claude.com/docs/en/build-with-claude/effort#how-effort-works) (source: references)
- [Claude Platform documentation: Effort – Effort with tool use](https://platform.claude.com/docs/en/build-with-claude/effort#effort-with-tool-use) (source: references)
- [Claude Platform documentation: Effort – Recommended effort levels for Claude Opus 5.5](https://platform.claude.com/docs/en/build-with-claude/effort#recommended-effort-levels-for-claude-opus-5-5) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (100/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_017_evidence.json](Question_output/Question_016_030/Question_017/Question_017_evidence.json)
- [Question_017_takeaways.md](Question_output/Question_016_030/Question_017/Question_017_takeaways.md)
- [Question_017_evidence.md](Question_output/Question_016_030/Question_017/Question_017_evidence.md)

# Question 18

## Situation

A lead-capture service has a valid schema, but its position-based CSV writer puts email addresses in the notes column.

Verification: **SUPPORTED** (100/100)

## Solution

Map fields by name instead of position, or mark all properties as required so they appear in schema order.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- structured outputs
- schema
- required properties
- optional properties
- output order
- Mapping fields by name
- position-based writer
- CSV

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- None

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Map fields by name instead of position. | `PRACTICAL_GUIDANCE` |
| If order matters, mark all properties as required. | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Structured outputs – Property ordering](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#property-ordering) (source: references)
- [Claude Platform documentation: Structured outputs – How it works](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#how-it-works) (source: references)
- [Claude Platform documentation: Structured outputs – Common use cases](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#common-use-cases) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (100/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_018_evidence.json](Question_output/Question_016_030/Question_018/Question_018_evidence.json)
- [Question_018_takeaways.md](Question_output/Question_016_030/Question_018/Question_018_takeaways.md)
- [Question_018_evidence.md](Question_output/Question_016_030/Question_018/Question_018_evidence.md)

# Question 19

## Situation

A Claude equipment assistant is refusing previously permitted maintenance questions, and the flagged requests have not been reviewed.

Verification: **SUPPORTED** (100/100)

## Solution

Inspect the full refusal traces for system prompts, prior messages, retrieved text, and response details, including stop_reason refusal and streaming stop_details, and compare them against a successful trace to narrow the likely trigger before changing prompts or models.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- request IDs
- stop_reason
- streaming
- stop_details

Verification: **SUPPORTED** (90/100)

## Agentic Engineering Concepts

- refusal traces
- system prompts
- prior messages
- retrieved text

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Inspect the full refusal traces for system prompts, prior messages, retrieved text, and response details to locate the likely trigger. | `PRACTICAL_GUIDANCE` |
| Compare against a successful trace to narrow the cause to test. | `PRACTICAL_GUIDANCE` |
| Change prompts or models only after inspecting and comparing the traces. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Handling stop reasons – refusal](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons#refusal) (source: references)
- [Claude Platform documentation: Streaming refusals – API response format](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/handle-streaming-refusals#api-response-format) (source: references)
- [Claude Platform documentation: Errors – Request ID](https://platform.claude.com/docs/en/api/errors#request-id) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_019_evidence.json](Question_output/Question_016_030/Question_019/Question_019_evidence.json)
- [Question_019_takeaways.md](Question_output/Question_016_030/Question_019/Question_019_takeaways.md)
- [Question_019_evidence.md](Question_output/Question_016_030/Question_019/Question_019_evidence.md)

# Question 20

## Situation

Claude Code permission rules deployed through MDM on developer laptops do not apply to Claude Code cloud sessions in Anthropic-hosted environments, although the policy must cover both kinds of session.

Verification: **SUPPORTED** (100/100)

## Solution

Configure the same rules as server-managed settings in the claude.ai admin console, which cloud sessions receive, and keep the MDM file for its stronger protection on laptops.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- MDM

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- Claude Code permission rules
- server-managed settings
- Endpoint-managed settings

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Configure the same rules as server-managed settings in the claude.ai admin console and keep the MDM file on laptops. | `DOCUMENTATION_GUIDANCE` |
| Run /status in each kind of session to confirm which managed source applies and that the rules are in force. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Configure server-managed settings – Choose between server-managed and endpoint-managed settings](https://code.claude.com/docs/en/server-managed-settings#choose-between-server-managed-and-endpoint-managed-settings) (source: references)
- [Claude Code documentation: Settings files and precedence – Settings in cloud sessions](https://code.claude.com/docs/en/settings#settings-in-cloud-sessions) (source: references)
- [Claude Code documentation: Settings files and precedence – Check what your organization enforces](https://code.claude.com/docs/en/settings#check-what-your-organization-enforces) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (95/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_020_evidence.json](Question_output/Question_016_030/Question_020/Question_020_evidence.json)
- [Question_020_takeaways.md](Question_output/Question_016_030/Question_020/Question_020_takeaways.md)
- [Question_020_evidence.md](Question_output/Question_016_030/Question_020/Question_020_evidence.md)

# Question 21

## Situation

A repository has a stable, eight-step release-review procedure that Claude Code should load only for matching tasks, with no external system access needed.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Package the eight-step release-review procedure as a project skill in .claude/skills with a description of when it applies, so Claude loads the full instructions only for release reviews without needing a server, tool code, or separate agent.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- version control

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- project skill
- Skills
- loads on demand
- short description
- full content loads when a task matches

Verification: **SUPPORTED** (95/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Package the procedure as a project skill in .claude/skills with a description of when it applies, so that Claude loads the full instructions only for release reviews | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Extend Claude Code – Compare similar features](https://code.claude.com/docs/en/features-overview#compare-similar-features) (source: references)
- [Claude Code documentation: Extend Claude Code – Understand how features load](https://code.claude.com/docs/en/features-overview#understand-how-features-load) (source: references)
- [Claude Code documentation: Extend Claude with skills – Choose where skills load](https://code.claude.com/docs/en/skills#where-skills-live) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_021_evidence.json](Question_output/Question_016_030/Question_021/Question_021_evidence.json)
- [Question_021_takeaways.md](Question_output/Question_016_030/Question_021/Question_021_takeaways.md)
- [Question_021_evidence.md](Question_output/Question_016_030/Question_021/Question_021_evidence.md)

# Question 22

## Situation

A coding agent implementing a forty-feature backlog across many sessions repeatedly re-reads code, while features marked done later fail end-to-end testing.

Verification: **SUPPORTED** (100/100)

## Solution

Have an initializer session create a progress log, a feature checklist, and a pointer to the startup script before feature work; have each later session read them first, mark a feature complete only after end-to-end verification passes, and update the progress log with completed and remaining work before a session ends.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- end-to-end verification

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- memory tool
- multisession pattern
- initializer session
- progress log
- feature checklist

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Have an initializer session create a progress log, a feature checklist, and a pointer to the startup script before feature work, and have each later session read them first. | `ANTHROPIC_RECOMMENDATION` |
| Work on one feature at a time and mark it complete only after end-to-end verification confirms it works. | `ANTHROPIC_RECOMMENDATION` |
| Before a session ends, update the progress log with what was completed and what remains. | `ANTHROPIC_RECOMMENDATION` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Memory tool – Multisession software development pattern](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool#multisession-software-development-pattern) (source: references)
- [Claude Platform documentation: Memory tool – How it works](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool#how-it-works) (source: references)
- [Anthropic Engineering: Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (100/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_022_evidence.json](Question_output/Question_016_030/Question_022/Question_022_evidence.json)
- [Question_022_takeaways.md](Question_output/Question_016_030/Question_022/Question_022_takeaways.md)
- [Question_022_evidence.md](Question_output/Question_016_030/Question_022/Question_022_evidence.md)

# Question 23

## Situation

Contractors need sandbox-only API key access without access to production keys, limits, or members, while an administrator proposes making them organization admins.

Verification: **SUPPORTED** (100/100)

## Solution

Add the contractors only to the sandbox workspace with a developer-level workspace role, allowing them to create and manage API keys and use the API there without changing workspace settings or members or accessing production.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- API keys
- least privilege

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- None

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Add the contractors only to the sandbox workspace with a developer-level workspace role. | `PRACTICAL_GUIDANCE` |
| Monitor usage of the contractors' keys and remove access when the engagement ends. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Workspaces – Workspace roles and permissions](https://platform.claude.com/docs/en/manage-claude/workspaces#workspace-roles-and-permissions) (source: references)
- [Claude Platform documentation: Workspaces – Role inheritance](https://platform.claude.com/docs/en/manage-claude/workspaces#role-inheritance) (source: references)
- [Claude Help Center: API Key Best Practices – Monitor Usage and Logs Closely](https://support.claude.com/en/articles/9767949-api-key-best-practices-keeping-your-keys-safe-and-secure#h_100b859f2a) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_023_evidence.json](Question_output/Question_016_030/Question_023/Question_023_evidence.json)
- [Question_023_takeaways.md](Question_output/Question_016_030/Question_023/Question_023_takeaways.md)
- [Question_023_evidence.md](Question_output/Question_016_030/Question_023/Question_023_evidence.md)

# Question 24

## Situation

A developer needs a consolidated risk summary from three independent, file-heavy reviews without filling the main conversation with their file contents.

Verification: **SUPPORTED** (100/100)

## Solution

Ask Claude to research the three folders in parallel using separate subagents, each in its own context, then synthesize their condensed findings into one consolidated risk summary while only the results return to the main conversation.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- subagents
- own context
- synthesize the findings

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Ask Claude to research the three folders in parallel using separate subagents, then to synthesize their condensed findings into one consolidated risk summary | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Create custom subagents – Run parallel research](https://code.claude.com/docs/en/sub-agents#run-parallel-research) (source: references)
- [Claude Code documentation: Create custom subagents – Isolate high-volume operations](https://code.claude.com/docs/en/sub-agents#isolate-high-volume-operations) (source: references)
- [Claude Code documentation: Extend Claude Code – Compare similar features](https://code.claude.com/docs/en/features-overview#compare-similar-features) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_024_evidence.json](Question_output/Question_016_030/Question_024/Question_024_evidence.json)
- [Question_024_takeaways.md](Question_output/Question_016_030/Question_024/Question_024_takeaways.md)
- [Question_024_evidence.md](Question_output/Question_016_030/Question_024/Question_024_evidence.md)

# Question 25

## Situation

A Claude transcription-analysis service fails on long workshop recordings because each transcript exceeds the model's context window.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Explain that temperature affects sampling randomness rather than context capacity and that a non-default temperature returns a 400 error on Claude 4.7 and later models; split long transcripts into chunks or summarize earlier segments while preserving the links between segments that the analysis needs, and use token counting to confirm each request fits before sending it.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- context window
- temperature
- summarization
- chunking
- Token counting

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Explain that temperature affects sampling randomness rather than context capacity. | `PRACTICAL_GUIDANCE` |
| Split long transcripts into chunks or summarize earlier segments, preserving the links between segments that the analysis needs. | `PRACTICAL_GUIDANCE` |
| Use token counting to confirm each request fits before it is sent. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Context windows – How the context window works](https://platform.claude.com/docs/en/build-with-claude/context-windows#how-the-context-window-works) (source: references)
- [Claude Platform documentation: Model deprecations – API parameter deprecations](https://platform.claude.com/docs/en/about-claude/model-deprecations#api-parameter-deprecations) (source: references)
- [Claude Platform documentation: Context windows – Context window overflow behavior](https://platform.claude.com/docs/en/build-with-claude/context-windows#context-window-overflow-behavior) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 3 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_025_evidence.json](Question_output/Question_016_030/Question_025/Question_025_evidence.json)
- [Question_025_takeaways.md](Question_output/Question_016_030/Question_025/Question_025_takeaways.md)
- [Question_025_evidence.md](Question_output/Question_016_030/Question_025/Question_025_evidence.md)

# Question 26

## Situation

A signed-in customer convinced Claude to request a refund for another customer's order despite strict tool use.

Verification: **SUPPORTED** (100/100)

## Solution

Check in application code that the signed-in customer owns the order and is eligible for a refund under business rules before executing the refund, perform an authorization check on every object access, and return a clear error result when the check fails so Claude can explain the refusal to the customer.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- schema conformance
- broken object-level authorization
- authorization check

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- strict tool use

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Check in application code that the signed-in customer owns the order and is eligible for a refund under business rules before executing the refund. | `PRACTICAL_GUIDANCE` |
| Perform an authorization check on every object access. | `PRACTICAL_GUIDANCE` |
| Return a clear error result when the check fails so Claude can explain the refusal to the customer. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Strict tool use – Why strict tool use matters for agents](https://platform.claude.com/docs/en/agents-and-tools/tool-use/strict-tool-use#why-strict-tool-use-matters-for-agents) (source: references)
- [OWASP API Security Top 10: API1:2023 Broken Object Level Authorization](https://owasp.org/API-Security/editions/2023/en/0xa1-broken-object-level-authorization/) (source: references)
- [Claude Platform documentation: Handle tool calls – Handling errors with is_error](https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls#handling-errors-with-is-error) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 3 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_026_evidence.json](Question_output/Question_016_030/Question_026/Question_026_evidence.json)
- [Question_026_takeaways.md](Question_output/Question_016_030/Question_026/Question_026_takeaways.md)
- [Question_026_evidence.md](Question_output/Question_016_030/Question_026/Question_026_evidence.md)

# Question 27

## Situation

The contract-summary feature has vague requirements that engineering cannot test before a release review in three weeks.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

On the 400 held-out contracts, at least 95% of summaries list each obligation in the reference, stay under 250 words, and return within 8 seconds at the 95th percentile.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- held-out test set
- obligation coverage
- percentile latency target
- repeatable test

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- prompt change

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Define success criteria that are specific, measurable, achievable, and relevant. | `ANTHROPIC_RECOMMENDATION` |
| Set explicit thresholds for obligation coverage, summary length, and percentile latency. | `PRACTICAL_GUIDANCE` |
| Use the 400 reference summaries for a repeatable test before the release review and after every prompt change. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Define success criteria and build evaluations – Define your success criteria](https://platform.claude.com/docs/en/test-and-evaluate/define-success#define-your-success-criteria) (source: references)
- [Claude Platform documentation: Define success criteria and build evaluations – Common success criteria](https://platform.claude.com/docs/en/test-and-evaluate/define-success#common-success-criteria) (source: references)
- [Claude Platform documentation: Define success criteria and build evaluations – Build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/define-success#build-evaluations) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 2 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_027_evidence.json](Question_output/Question_016_030/Question_027/Question_027_evidence.json)
- [Question_027_takeaways.md](Question_output/Question_016_030/Question_027/Question_027_takeaways.md)
- [Question_027_evidence.md](Question_output/Question_016_030/Question_027/Question_027_evidence.md)

# Question 28

## Situation

A lightweight Go service calls the Messages API over raw HTTP and frequently hits 429 errors during its hourly bulk run.

Verification: **SUPPORTED** (100/100)

## Solution

Read the anthropic-ratelimit remaining and reset response headers to pace each request, and honor the retry-after header whenever a 429 still occurs, without adding an SDK.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- raw HTTP
- 429 errors
- response headers
- anthropic-ratelimit remaining and reset response headers
- retry-after header
- proactive pacing

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- None

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Read the anthropic-ratelimit remaining and reset response headers to pace each request. | `PRACTICAL_GUIDANCE` |
| Honor the retry-after header whenever a 429 still occurs. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Rate limits – Response headers](https://platform.claude.com/docs/en/api/rate-limits#response-headers) (source: references)
- [Claude Platform documentation: Rate limits – About rate limits](https://platform.claude.com/docs/en/api/rate-limits#about-rate-limits) (source: references)
- [Claude Platform documentation: Claude API errors – HTTP errors](https://platform.claude.com/docs/en/api/errors#http-errors) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (100/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_028_evidence.json](Question_output/Question_016_030/Question_028/Question_028_evidence.json)
- [Question_028_takeaways.md](Question_output/Question_016_030/Question_028/Question_028_takeaways.md)
- [Question_028_evidence.md](Question_output/Question_016_030/Question_028/Question_028_evidence.md)

# Question 29

## Situation

An onboarding service's structured output schema causes every signup request to fail with a 400 error before generation, while full names must be 2–60 characters and applicants must be adults.

Verification: **SUPPORTED** (100/100)

## Solution

Remove minLength, maxLength, and minimum from the schema, keep the email format, and check in application code after parsing each response that full names are 2–60 characters and applicants are adults.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- JSON Schema
- Numerical constraints
- string constraints
- email string format
- parsing
- validates the parsed response

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- structured outputs

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Take minLength, maxLength, and minimum out of the schema, keep the email format, and check name length and age in application code after parsing each response | `DOCUMENTATION_BASED_PRACTICE` |
| Validate the parsed response in application code and handle failures. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Structured outputs – JSON Schema limitations](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#json-schema-limitations) (source: references)
- [Claude Platform documentation: Structured outputs – How SDK transformation works](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#how-sdk-transformation-works) (source: references)
- [Claude Platform documentation: Structured outputs – Why use structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#why-use-structured-outputs) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (100/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_029_evidence.json](Question_output/Question_016_030/Question_029/Question_029_evidence.json)
- [Question_029_takeaways.md](Question_output/Question_016_030/Question_029/Question_029_takeaways.md)
- [Question_029_evidence.md](Question_output/Question_016_030/Question_029/Question_029_evidence.md)

# Question 30

## Situation

A change to a shared response handler could silently drop text or tool_use blocks across services as new block types are added.

Verification: **SUPPORTED** (95/100)

## Solution

Require Unit tests for each block type, including text, tool_use, the new type, and an unknown type handled without dropping others, plus an integration test of the full response flow.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- Unit tests
- integration test
- unknown block type
- response handler

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- None

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Require unit tests covering text, tool_use, and the new block type. | `PRACTICAL_GUIDANCE` |
| Handle unknown event types gracefully as new ones may be added. | `DOCUMENTATION_GUIDANCE_AND_ANTHROPIC_RECOMMENDATION` |
| Test an unknown block type to check that future additions do not break existing handling. | `DOCUMENTATION_BASED_PRACTICE` |
| Require an integration test of the full response flow before approving the shared change. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Streaming messages – Event types](https://platform.claude.com/docs/en/build-with-claude/streaming#event-types) (source: references)
- [Claude Platform documentation: Stop reasons and fallback – Always check stop_reason](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons#always-check-stop-reason) (source: references)
- [Anthropic Engineering: Demystifying evals for AI agents – Capability vs. regression evals](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#capability-vs-regression-evals) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_030_evidence.json](Question_output/Question_016_030/Question_030/Question_030_evidence.json)
- [Question_030_takeaways.md](Question_output/Question_016_030/Question_030/Question_030_takeaways.md)
- [Question_030_evidence.md](Question_output/Question_016_030/Question_030/Question_030_evidence.md)

# Question 31

## Situation

Automatic minor SDK upgrades caused the type checker to fail in CI despite unchanged runtime behavior.

Verification: **SUPPORTED** (100/100)

## Solution

Pin an exact SDK version in the lockfile and upgrade on a regular schedule through a pull request that runs type checks and tests, as minor releases can change types.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- SemVer
- backward-incompatible changes
- static types
- runtime behavior
- lockfile
- reproducible
- type checks
- tests

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- None

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Pin an exact SDK version in the lockfile. | `PRACTICAL_GUIDANCE` |
| Upgrade on a regular schedule through a pull request that runs type checks and tests. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Python SDK – Semantic versioning](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/python#semantic-versioning) (source: references)
- [Claude Platform documentation: Python SDK – Determining the installed version](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/python#determining-the-installed-version) (source: references)
- [Claude Platform documentation: TypeScript SDK – Semantic versioning](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/typescript#semantic-versioning) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 3 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_031_evidence.json](Question_output/Question_031_045/Question_031/Question_031_evidence.json)
- [Question_031_takeaways.md](Question_output/Question_031_045/Question_031/Question_031_takeaways.md)
- [Question_031_evidence.md](Question_output/Question_031_045/Question_031/Question_031_evidence.md)

# Question 32

## Situation

A repository needs shared Claude Code permission rules for every teammate and a developer-specific override that must never be committed.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Commit shared permission rules in .claude/settings.json and put the developer's personal override that loosens a rule in .claude/settings.local.json, which Claude Code keeps out of version control and applies over the project file for that developer only.

Verification: **SUPPORTED** (90/100)

## CS Concepts

- version control
- git excludes

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- permission rules
- Settings precedence

Verification: **SUPPORTED** (95/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Commit the shared rules in .claude/settings.json, and put the personal override in .claude/settings.local.json. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Settings files and precedence – Compare the scope of each settings file](https://code.claude.com/docs/en/settings#compare-the-scope-of-each-settings-file) (source: explanation, references)
- [Claude Code documentation: Settings files and precedence – Keep personal settings out of a repository](https://code.claude.com/docs/en/settings#keep-personal-settings-out-of-a-repository) (source: references)
- [Claude Code documentation: Settings files and precedence – Share settings with your team](https://code.claude.com/docs/en/settings#share-settings-with-your-team) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_032_evidence.json](Question_output/Question_031_045/Question_032/Question_032_evidence.json)
- [Question_032_takeaways.md](Question_output/Question_031_045/Question_032/Question_032_takeaways.md)
- [Question_032_evidence.md](Question_output/Question_031_045/Question_032/Question_032_evidence.md)

# Question 33

## Situation

A localization service requires read-only subagent reviews, but one review subagent edited a release string file.

Verification: **SUPPORTED** (100/100)

## Solution

Define each review subagent with a tools list limited to read and search tools such as Read, Grep, and Glob, so that edit and shell tools are not in its session at all.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- subagents
- tools field
- read-only
- context
- coordinator

Verification: **SUPPORTED** (95/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Define each review subagent with a tools list limited to read and search tools such as Read, Grep, and Glob, so that edit and shell tools are not in its session at all | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Subagents in the SDK – Tool restrictions](https://code.claude.com/docs/en/agent-sdk/subagents#tool-restrictions) (source: references)
- [Claude Code documentation: Subagents in the SDK – Benefits of using subagents](https://code.claude.com/docs/en/agent-sdk/subagents#benefits-of-using-subagents) (source: references)
- [Claude Code documentation: Configure permissions – Allow and deny rules](https://code.claude.com/docs/en/agent-sdk/permissions#allow-and-deny-rules) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (95/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_033_evidence.json](Question_output/Question_031_045/Question_033/Question_033_evidence.json)
- [Question_033_takeaways.md](Question_output/Question_031_045/Question_033/Question_033_takeaways.md)
- [Question_033_evidence.md](Question_output/Question_031_045/Question_033/Question_033_evidence.md)

# Question 34

## Situation

An API parameter used at 64 request-construction sites in a Claude claims-review service will be removed in four months, and its replacement behaves differently in some edge cases while approved claim outcomes must not change unexpectedly.

Verification: **SUPPORTED** (100/100)

## Solution

Add regression checks for the affected behavior, then migrate call sites in manageable groups and validate each group against those checks.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- API deprecation
- regression checks
- edge cases

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- None

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Add regression checks for the affected behavior, then migrate call sites in manageable groups and validate each group against those checks. | `PRACTICAL_GUIDANCE` |
| Test applications against the new behavior well before the removal date. | `ANTHROPIC_RECOMMENDATION` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Model deprecations – API parameter deprecations](https://platform.claude.com/docs/en/about-claude/model-deprecations#api-parameter-deprecations) (source: references)
- [Claude Platform documentation: Model deprecations – Best practices](https://platform.claude.com/docs/en/about-claude/model-deprecations#best-practices) (source: references)
- [Anthropic Engineering: Demystifying evals for AI agents – Capability vs. regression evals](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#capability-vs-regression-evals) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (100/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_034_evidence.json](Question_output/Question_031_045/Question_034/Question_034_evidence.json)
- [Question_034_takeaways.md](Question_output/Question_031_045/Question_034/Question_034_takeaways.md)
- [Question_034_evidence.md](Question_output/Question_031_045/Question_034/Question_034_evidence.md)

# Question 35

## Situation

A company is retiring a Claude-based document assistant whose customer files have mixed expiration settings, while compliance requires deliberate shutdown of customer content and access.

Verification: **SUPPORTED** (100/100)

## Solution

List the workspace's files and delete each one through DELETE /v1/files/{file_id}, including expired files still listed, and revoke the assistant's workspace API keys to end API access and access to its files.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- Files API
- expires_in_seconds
- DELETE /v1/files/{file_id}
- expires_at
- metadata
- storage quota
- API keys

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Agentic Engineering Concepts

- None

Verification: **NEEDS_HUMAN_REVIEW** (0/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| List the workspace's files and delete each one, including expired files still listed. | `PRACTICAL_GUIDANCE` |
| Confirm that nothing needs retaining before deleting the files. | `PRACTICAL_GUIDANCE` |
| Revoke the API keys belonging to the assistant's workspace. | `PRACTICAL_GUIDANCE` |
| Move any job that still needs the API to a separate, approved workspace first. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Files API – File lifecycle](https://platform.claude.com/docs/en/build-with-claude/files#data-retention) (source: references)
- [Claude Platform documentation: Files API – File expiration](https://platform.claude.com/docs/en/build-with-claude/files#file-expiration) (source: references)
- [Claude Platform documentation: Files API – How the Files API works](https://platform.claude.com/docs/en/build-with-claude/files#how-the-files-api-works) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (0/100): Fields: 3 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_035_evidence.json](Question_output/Question_031_045/Question_035/Question_035_evidence.json)
- [Question_035_takeaways.md](Question_output/Question_031_045/Question_035/Question_035_takeaways.md)
- [Question_035_evidence.md](Question_output/Question_031_045/Question_035/Question_035_evidence.md)

# Question 36

## Situation

A Claude equipment assistant's initially valid JSON responses add prose and omit required fields after several follow-up turns, despite an unchanged system prompt and an end_turn stop_reason.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Recognize the format-drift failure, compare the full requests behind valid and invalid answers to inspect how instructions and conversation context evolve across turns, and apply appropriate context management plus output-contract validation before downstream use.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## CS Concepts

- JSON
- output-contract validation
- structured outputs
- schema

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- format-drift failure
- context management
- finite attention budget
- format instructions
- conflicting guidance

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Recognize the format-drift failure and inspect how instructions and conversation context evolve across turns. | `PRACTICAL_GUIDANCE` |
| Compare the full requests behind valid and invalid answers. | `PRACTICAL_GUIDANCE` |
| Restate the format near the end of the context, trim history, or use structured outputs to enforce the schema. | `PRACTICAL_GUIDANCE` |
| Validate the output before downstream use in any case. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Anthropic Engineering: Effective context engineering for AI agents – The anatomy of effective context](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents#the-anatomy-of-effective-context) (source: references)
- [Claude Platform documentation: Structured outputs – Why use structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#why-use-structured-outputs) (source: references)
- [Claude Platform documentation: Prompting best practices – Control the format of responses](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#control-the-format-of-responses) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 1 supported, 4 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_036_evidence.json](Question_output/Question_031_045/Question_036/Question_036_evidence.json)
- [Question_036_takeaways.md](Question_output/Question_031_045/Question_036/Question_036_takeaways.md)
- [Question_036_evidence.md](Question_output/Question_031_045/Question_036/Question_036_evidence.md)

# Question 37

## Situation

A shared ticketing MCP server configuration needs per-developer bearer tokens and different staging and production URLs, while pasted tokens were blocked by the repository's secret scanner.

Verification: **SUPPORTED** (100/100)

## Solution

Use ${TICKETS_TOKEN} in the Authorization header and ${TICKETS_URL:-https://tickets.example.com}/mcp as the url in the committed .mcp.json, with each developer setting both variables locally for their credentials and staging or production URL.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- environment variables
- Authorization header
- bearer token
- secret scanner
- ${VAR}
- ${VAR:-default}

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- MCP server

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use ${TICKETS_TOKEN} in the Authorization header and ${TICKETS_URL:-https://tickets.example.com}/mcp as the url, with each developer setting both variables. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Connect Claude Code to tools via MCP – Environment variable expansion in .mcp.json](https://code.claude.com/docs/en/mcp#environment-variable-expansion-in-mcp-json) (source: references)
- [Claude Code documentation: Connect Claude Code to tools via MCP – Project scope](https://code.claude.com/docs/en/mcp#project-scope) (source: references)
- [Claude Code documentation: Connect Claude Code to tools via MCP – Credential variables that read as empty](https://code.claude.com/docs/en/mcp#credential-variables-that-read-as-empty) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (95/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_037_evidence.json](Question_output/Question_031_045/Question_037/Question_037_evidence.json)
- [Question_037_takeaways.md](Question_output/Question_031_045/Question_037/Question_037_takeaways.md)
- [Question_037_evidence.md](Question_output/Question_031_045/Question_037/Question_037_evidence.md)

# Question 38

## Situation

A form-extraction service using a new JSON schema for each request experiences extra latency before generation, unlike a sister service that reuses a fixed schema.

Verification: **SUPPORTED** (100/100)

## Solution

Each new JSON schema structure requires grammar compilation on first use; reusing a small set of fixed schemas keeps compiled grammars cached for later requests, avoiding per-request compilation delays.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- JSON schema
- grammar
- compiled grammars
- cache

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- structured outputs
- constrained sampling

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Reuse a small set of fixed schemas to keep compiled grammars cached and avoid per-request compilation delays. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Structured outputs – Grammar compilation and caching](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#grammar-compilation-and-caching) (source: references)
- [Claude Platform documentation: Structured outputs – Important considerations](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#important-considerations) (source: references)
- [Claude Platform documentation: Reduce latency – How to measure latency](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-latency#how-to-measure-latency) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (100/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_038_evidence.json](Question_output/Question_031_045/Question_038/Question_038_evidence.json)
- [Question_038_takeaways.md](Question_output/Question_031_045/Question_038/Question_038_takeaways.md)
- [Question_038_evidence.md](Question_output/Question_031_045/Question_038/Question_038_evidence.md)

# Question 39

## Situation

A research agent’s frequent search and file-reading calls bring conversations close to the context limit, although Claude rarely needs processed tool results again and the team uses prompt caching.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Enable the clear_tool_uses_20250919 context-editing strategy with a trigger threshold and a clear_at_least value so each clearing frees enough tokens to justify the cache rewrite, using a small request change rather than custom trimming code.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- cached prefix
- cache rewrite
- server-side

Verification: **UNSUPPORTED** (35/100)

## Agentic Engineering Concepts

- context-editing
- clear_tool_uses_20250919
- tool results
- prompt caching

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Enable the clear_tool_uses_20250919 context-editing strategy with a trigger threshold and a clear_at_least value, so each clearing frees enough tokens to justify the cache rewrite. | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Context editing – Tool result clearing](https://platform.claude.com/docs/en/build-with-claude/context-editing#tool-result-clearing) (source: references)
- [Claude Platform documentation: Context editing – Context editing and prompt caching](https://platform.claude.com/docs/en/build-with-claude/context-editing#context-editing-and-prompt-caching) (source: references)
- [Claude Platform documentation: Context editing – Configuration options for tool result clearing](https://platform.claude.com/docs/en/build-with-claude/context-editing#configuration-options-for-tool-result-clearing) (source: references)

## Overall Verification

**FAIL** (35/100): Fields: 2 supported, 2 needing review, 1 unsupported/quotation-not-found; verification status: FAIL; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_039_evidence.json](Question_output/Question_031_045/Question_039/Question_039_evidence.json)
- [Question_039_takeaways.md](Question_output/Question_031_045/Question_039/Question_039_takeaways.md)
- [Question_039_evidence.md](Question_output/Question_031_045/Question_039/Question_039_evidence.md)

# Question 40

## Situation

A Python insurance service needs claim fields for downstream code, but its regular-expression extraction breaks when headings or punctuation change.

Verification: **SUPPORTED** (100/100)

## Solution

Define the claim category, confidence value, and short rationale as a Pydantic model, call the SDK's messages.parse with structured outputs, and validate business rules such as the confidence range on the parsed object.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- regular expressions
- schema
- typed object
- business rules
- numeric constraints

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- structured outputs

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Define the fields as a Pydantic model and call the SDK's messages.parse with structured outputs. | `PRACTICAL_GUIDANCE` |
| Validate business rules such as the confidence range on the parsed object after parsing. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Structured outputs – Usage](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#usage) (source: references)
- [Claude Platform documentation: Structured outputs – Why use structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#why-use-structured-outputs) (source: references)
- [Claude Platform documentation: Structured outputs – JSON Schema limitations](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#json-schema-limitations) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_040_evidence.json](Question_output/Question_031_045/Question_040/Question_040_evidence.json)
- [Question_040_takeaways.md](Question_output/Question_031_045/Question_040/Question_040_takeaways.md)
- [Question_040_evidence.md](Question_output/Question_031_045/Question_040/Question_040_evidence.md)

# Question 41

## Situation

A team's monthly Claude bill was 40% above a forecast that ignored prompt caching, batch jobs, and server tool usage, leaving the cause of the gap unclear.

Verification: **SUPPORTED** (95/100)

## Solution

Pull usage from the Usage and Cost API grouped by workspace and model, split into uncached input, cache reads and writes, output, and server tools, and compare it with the forecast before changing settings.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- batch jobs

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- prompt caching
- server tool usage

Verification: **SUPPORTED** (95/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Pull usage from the Usage and Cost API grouped by workspace and model, split into uncached input, cache reads and writes, output, and server tools, and compare it with the forecast | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Usage and Cost API – Key concepts](https://platform.claude.com/docs/en/manage-claude/usage-cost-api#key-concepts) (source: references)
- [Claude Platform documentation: Usage and Cost API – Cost API](https://platform.claude.com/docs/en/manage-claude/usage-cost-api#cost-api) (source: references)
- [Claude Platform documentation: Pricing – Prompt caching](https://platform.claude.com/docs/en/about-claude/pricing#prompt-caching) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (95/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_041_evidence.json](Question_output/Question_031_045/Question_041/Question_041_evidence.json)
- [Question_041_takeaways.md](Question_output/Question_031_045/Question_041/Question_041_takeaways.md)
- [Question_041_evidence.md](Question_output/Question_031_045/Question_041/Question_041_evidence.md)

# Question 42

## Situation

Most developers still run an old security-review plugin with a false-negative bug despite a published fix, while official marketplace plugins update automatically on the same machines.

Verification: **SUPPORTED** (100/100)

## Solution

Auto-update is off by default for third-party marketplaces, so enable it for this marketplace in the /plugin Marketplaces tab to receive future fixes, or update the plugin immediately with claude plugin update <plugin>@<marketplace> or Update now in /plugin.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- Auto-update
- false-negative bug

Verification: **NEEDS_HUMAN_REVIEW** (75/100)

## Agentic Engineering Concepts

- None

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Enable auto-update for the marketplace from the Marketplaces tab in /plugin to receive future fixes without manual steps. | `DOCUMENTATION_BASED_PRACTICE` |
| To get the fix immediately, run claude plugin update <plugin>@<marketplace> or select Update now in /plugin. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Install and manage plugins – Keep plugins updated](https://code.claude.com/docs/en/discover-plugins#keep-plugins-updated) (source: references)
- [Claude Code documentation: Install and manage plugins – Turn auto-update on or off for a marketplace](https://code.claude.com/docs/en/discover-plugins#turn-auto-update-on-or-off-for-a-marketplace) (source: references)
- [Claude Code documentation: Install and manage plugins – Update plugins now](https://code.claude.com/docs/en/discover-plugins#update-plugins-now) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (75/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_042_evidence.json](Question_output/Question_031_045/Question_042/Question_042_evidence.json)
- [Question_042_takeaways.md](Question_output/Question_031_045/Question_042/Question_042_takeaways.md)
- [Question_042_evidence.md](Question_output/Question_031_045/Question_042/Question_042_evidence.md)

# Question 43

## Situation

A Claude shipping assistant needs reliable routine processing of export forms while handling unfamiliar layouts that require a choice of next step.

Verification: **SUPPORTED** (100/100)

## Solution

Use a workflow for routine checks and invoke an agent only when an unfamiliar layout requires a decision.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- parser
- predefined code paths

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Agentic Engineering Concepts

- workflow
- agent
- agentic decision-making
- escalate

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use a workflow for the routine checks and invoke an agent when an unfamiliar layout requires a decision. | `PRACTICAL_GUIDANCE` |
| Use the simplest solution that works, combining patterns where needed and adding agent flexibility only where it improves results. | `ANTHROPIC_RECOMMENDATION` |
| Define how the agent's decision returns to the workflow and when to escalate. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Anthropic Engineering: Building effective agents – What are agents?](https://www.anthropic.com/engineering/building-effective-agents#what-are-agents) (source: references)
- [Anthropic Engineering: Building effective agents – When (and when not) to use agents](https://www.anthropic.com/engineering/building-effective-agents#when-and-when-not-to-use-agents) (source: references)
- [Anthropic Engineering: Building effective agents – Combining and customizing these patterns](https://www.anthropic.com/engineering/building-effective-agents#combining-and-customizing-these-patterns) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 3 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_043_evidence.json](Question_output/Question_031_045/Question_043/Question_043_evidence.json)
- [Question_043_takeaways.md](Question_output/Question_031_045/Question_043/Question_043_takeaways.md)
- [Question_043_evidence.md](Question_output/Question_031_045/Question_043/Question_043_evidence.md)

# Question 44

## Situation

A CI pipeline stops an overrunning non-interactive Claude Code run with SIGTERM, leaving the last turn unfinished and without a recorded result.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Send SIGINT or call the Agent SDK's interrupt() before stopping the process so Claude Code ends the turn in progress instead of abandoning it.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- SIGTERM
- SIGINT
- code 143
- Bash process tree

Verification: **SUPPORTED** (90/100)

## Agentic Engineering Concepts

- non-interactive mode
- Agent SDK's interrupt()
- SessionEnd hooks

Verification: **SUPPORTED** (90/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Send SIGINT, or call the Agent SDK's interrupt(), before stopping the process, so Claude Code ends the turn in progress instead of abandoning it | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Run Claude Code programmatically – Stop a run with SIGTERM](https://code.claude.com/docs/en/headless#stop-a-run-with-sigterm) (source: references)
- [Claude Code documentation: Run Claude Code programmatically – Basic usage](https://code.claude.com/docs/en/headless#basic-usage) (source: references)
- [Claude Code documentation: Best practices for Claude Code – Run non-interactive mode](https://code.claude.com/docs/en/best-practices#run-non-interactive-mode) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_044_evidence.json](Question_output/Question_031_045/Question_044/Question_044_evidence.json)
- [Question_044_takeaways.md](Question_output/Question_031_045/Question_044/Question_044_takeaways.md)
- [Question_044_evidence.md](Question_output/Question_031_045/Question_044/Question_044_evidence.md)

# Question 45

## Situation

A Claude Haiku 5.5 support summarizer sends 80,000- to 140,000-token prompts, mostly cache reads, but many requests incur higher per-token prices despite finance expecting base pricing.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Claude Haiku 5.5 charges higher rates when a prompt exceeds 100,000 tokens, counting cache reads and cache writes, while Claude Sonnet 5.5 uses standard pricing across its context window.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- context window
- prompt length
- cache reads
- cache writes

Verification: **SUPPORTED** (90/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Include both per-token prices when comparing Claude Haiku 5.5 and Claude Sonnet 5.5. | `PRACTICAL_GUIDANCE` |
| Compare the two options on real traffic. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Pricing – Long context pricing](https://platform.claude.com/docs/en/about-claude/pricing#long-context-pricing) (source: references)
- [Claude Platform documentation: Pricing – Model pricing](https://platform.claude.com/docs/en/about-claude/pricing#model-pricing) (source: references)
- [Claude Platform documentation: Pricing – Prompt caching](https://platform.claude.com/docs/en/about-claude/pricing#prompt-caching) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_045_evidence.json](Question_output/Question_031_045/Question_045/Question_045_evidence.json)
- [Question_045_takeaways.md](Question_output/Question_031_045/Question_045/Question_045_takeaways.md)
- [Question_045_evidence.md](Question_output/Question_031_045/Question_045/Question_045_evidence.md)

# Question 46

## Situation

An eleven-stage loan-processing workflow has explicit transition rules, two mandatory underwriter approval points, and runs that can pause for days, while operators need to inspect each case's branches and resume interrupted runs from the last completed step.

Verification: **SUPPORTED** (100/100)

## Solution

Model the workflow as a state graph in a framework such as LangGraph, with explicit transitions, durable checkpoints, interrupts for underwriter approval, and Claude called only within the stages that need it.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## CS Concepts

- None

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- workflows
- autonomous agents
- interrupts for underwriter approval
- Claude called only within the stages that need it
- prompts and responses

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use workflows over autonomous agents when the process has fixed transitions and approval points. | `ANTHROPIC_RECOMMENDATION` |
| Keep Claude's calls inside a few well-defined nodes to keep the model's role visible and limited. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Anthropic Engineering: Building Effective AI Agents – When and how to use frameworks](https://www.anthropic.com/engineering/building-effective-agents#when-and-how-to-use-frameworks) (source: references)
- [Anthropic Engineering: Building Effective AI Agents – When (and when not) to use agents](https://www.anthropic.com/engineering/building-effective-agents#when-and-when-not-to-use-agents) (source: references)
- [Anthropic Engineering: Building Effective AI Agents – Combining and customizing these patterns](https://www.anthropic.com/engineering/building-effective-agents#combining-and-customizing-these-patterns) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 3 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_046_evidence.json](Question_output/Question_046_053/Question_046/Question_046_evidence.json)
- [Question_046_takeaways.md](Question_output/Question_046_053/Question_046/Question_046_takeaways.md)
- [Question_046_evidence.md](Question_output/Question_046_053/Question_046/Question_046_evidence.md)

# Question 47

## Situation

An analytics app's generated chart downloads succeed, but its uploaded spreadsheet downloads return a 400 error.

Verification: **SUPPORTED** (100/100)

## Solution

The Files API permits downloads only for files created by skills or the code execution tool, so uploaded spreadsheets return a 400 error and the app should keep the originals in its own storage at upload time for an audit copy.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- Files API
- metadata
- file retention settings

Verification: **UNSUPPORTED** (70/100)

## Agentic Engineering Concepts

- code execution tool
- skills

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Keep the originals of uploaded spreadsheets in the app's own storage at upload time for an audit copy. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Files API – Downloading a file](https://platform.claude.com/docs/en/build-with-claude/files#downloading-a-file) (source: references)
- [Claude Platform documentation: Files API – How the Files API works](https://platform.claude.com/docs/en/build-with-claude/files#how-the-files-api-works) (source: references)
- [Claude Platform documentation: Files API – Get file metadata](https://platform.claude.com/docs/en/build-with-claude/files#get-file-metadata) (source: references)

## Overall Verification

**FAIL** (70/100): Fields: 3 supported, 1 needing review, 1 unsupported/quotation-not-found; verification status: FAIL; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_047_evidence.json](Question_output/Question_046_053/Question_047/Question_047_evidence.json)
- [Question_047_takeaways.md](Question_output/Question_046_053/Question_047/Question_047_takeaways.md)
- [Question_047_evidence.md](Question_output/Question_046_053/Question_047/Question_047_evidence.md)

# Question 48

## Situation

A service migrating from Claude Sonnet 4.5 to Claude Sonnet 5.5 receives a 400 error on every request while product owners expect identical reasoning behavior, including thinking on each request.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Send thinking with type adaptive, drop budget_tokens, and control reasoning depth through output_config effort instead of a token budget; behavior can differ after migration because adaptive thinking lets Claude decide whether and how much to think, and at lower effort it may not think on easy inputs.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## CS Concepts

- 400 error

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- adaptive thinking
- reasoning depth
- thinking block
- thinking tokens

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Drop budget_tokens, set thinking to type adaptive, and control depth with output_config effort. | `DOCUMENTATION_GUIDANCE` |
| Set effort explicitly if a different level is needed after testing the workload. | `PRACTICAL_GUIDANCE` |
| Remove the interleaved-thinking beta header as part of the migration cleanup. | `PRACTICAL_GUIDANCE` |
| Product owners should expect reasoning behavior to differ after migration. | `PRACTICAL_GUIDANCE` |
| Applications should not assume every assistant turn starts with a thinking block. | `PRACTICAL_GUIDANCE` |
| Evaluate real traffic to confirm whether quality holds. | `PRACTICAL_GUIDANCE` |
| Review the usage of thinking tokens after the switch to see how often Claude reasons on the traffic. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Building with extended thinking – Migrating to adaptive thinking](https://platform.claude.com/docs/en/build-with-claude/extended-thinking#migrating-to-adaptive-thinking) (source: references)
- [Claude Platform documentation: Adaptive thinking – How Claude determines when to think](https://platform.claude.com/docs/en/build-with-claude/adaptive-thinking#how-claude-decides-when-to-think) (source: references)
- [Claude Platform documentation: Effort – Effort with thinking](https://platform.claude.com/docs/en/build-with-claude/effort#effort-with-thinking) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 1 supported, 4 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_048_evidence.json](Question_output/Question_046_053/Question_048/Question_048_evidence.json)
- [Question_048_takeaways.md](Question_output/Question_046_053/Question_048/Question_048_takeaways.md)
- [Question_048_evidence.md](Question_output/Question_046_053/Question_048/Question_048_evidence.md)

# Question 49

## Situation

A new prompt version for a Claude metadata service must roll out across three downstream systems, but staging checked only the service's schema, leaving consumer assumptions about field meaning untested.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Assess each downstream contract for changes in output structure and meaning, then coordinate any necessary compatibility work with the system owners before scheduling the shared rollout.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- schema
- downstream contract
- output structure
- field meaning
- permitted values
- compatibility work

Verification: **SUPPORTED** (90/100)

## Agentic Engineering Concepts

- prompt change
- regression evals

Verification: **SUPPORTED** (95/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Identify each downstream contract and assess how the new prompt affects structure, field meaning, permitted values, and behavior each system relies on. | `PRACTICAL_GUIDANCE` |
| Use regression evals that should pass at nearly 100 percent before changes ship. | `ANTHROPIC_RECOMMENDATION` |
| Coordinate with system owners on compatibility work and the release sequence before the shared rollout. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Anthropic Engineering: Demystifying evals for AI agents – Capability vs. regression evals](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#capability-vs-regression-evals) (source: references)
- [Claude Platform documentation: Define success criteria and build evaluations – Build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#build-evaluations) (source: references)
- [Claude Platform documentation: Define success criteria and build evaluations – Eval design principles](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#eval-design-principles) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 3 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_049_evidence.json](Question_output/Question_046_053/Question_049/Question_049_evidence.json)
- [Question_049_takeaways.md](Question_output/Question_046_053/Question_049/Question_049_takeaways.md)
- [Question_049_evidence.md](Question_output/Question_046_053/Question_049/Question_049_evidence.md)

# Question 50

## Situation

A compliance team's quarterly Message Batch results were no longer retrievable when auditors requested them six weeks later, although the batches remained listed.

Verification: **SUPPORTED** (100/100)

## Solution

Retrieve each batch's results once processing ends and store them in the team's own storage for as long as audits require, because results are downloadable for 29 days after batch creation.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- Message Batch
- storage
- scheduled job

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- None

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Retrieve each batch's results once processing ends and keep them in the team's own storage for as long as audits require. | `PRACTICAL_GUIDANCE` |
| Use a scheduled job to fetch results as soon as each batch ends. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Batch processing – Batch limitations](https://platform.claude.com/docs/en/build-with-claude/batch-processing#batch-limitations) (source: references)
- [Claude Platform documentation: Batch processing – How the Message Batches API works](https://platform.claude.com/docs/en/build-with-claude/batch-processing#how-the-message-batches-api-works) (source: references)
- [Claude Platform documentation: Python SDK – Message batches](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/python#message-batches) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (100/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_050_evidence.json](Question_output/Question_046_053/Question_050/Question_050_evidence.json)
- [Question_050_takeaways.md](Question_output/Question_046_053/Question_050/Question_050_takeaways.md)
- [Question_050_evidence.md](Question_output/Question_046_053/Question_050/Question_050_evidence.md)

# Question 51

## Situation

A claims service cannot quickly trace misbehaving requests or identify their configurations because its logs contain only timestamps and customer IDs while two prompt versions are live.

Verification: **SUPPORTED** (95/100)

## Solution

Include the model ID, prompt template version, and request ID from the response's _request_id property in each log entry, so responses can be grouped by configuration and Anthropic support can find the exact call.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- request ID
- request-id header
- logging

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- model ID
- prompt template version

Verification: **SUPPORTED** (95/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Log the request ID with each entry to connect the team's records to Anthropic's and correlate SDK errors with exact calls. | `PRACTICAL_GUIDANCE` |
| Log the model ID and prompt template version to group responses by configuration and help separate prompt effects from other causes. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Errors – Request ID](https://platform.claude.com/docs/en/api/errors#request-id) (source: references)
- [Claude Platform documentation: Python SDK – Request IDs](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/python#request-ids) (source: references)
- [Claude Platform documentation: Model IDs and versions – Model weights versus serving infrastructure](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions#model-weights-versus-serving-infrastructure) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (95/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_051_evidence.json](Question_output/Question_046_053/Question_051/Question_051_evidence.json)
- [Question_051_takeaways.md](Question_output/Question_046_053/Question_051/Question_051_takeaways.md)
- [Question_051_evidence.md](Question_output/Question_046_053/Question_051/Question_051_evidence.md)

# Question 52

## Situation

A streaming report service receives HTTP 200 and partial text before an error event, leaving support needing to identify the affected requests.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Capture the request-id response header from the response, which the SDKs expose as _request_id, record it with the error event's type, and include the IDs in the support case.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- HTTP 200
- streaming request
- error event
- request-id response header
- _request_id
- error event's type
- logs

Verification: **NEEDS_HUMAN_REVIEW** (80/100)

## Agentic Engineering Concepts

- None

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Capture the request ID from the response itself and record it with the error event's type. | `DOCUMENTATION_BASED_PRACTICE` |
| Include the request IDs in the support case. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Errors – Request ID](https://platform.claude.com/docs/en/api/errors#request-id) (source: references)
- [Claude Platform documentation: Streaming messages – Error events](https://platform.claude.com/docs/en/build-with-claude/streaming#error-events) (source: references)
- [Claude Platform documentation: Python SDK – Request IDs](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/python#request-ids) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (80/100): Fields: 3 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_052_evidence.json](Question_output/Question_046_053/Question_052/Question_052_evidence.json)
- [Question_052_takeaways.md](Question_output/Question_046_053/Question_052/Question_052_takeaways.md)
- [Question_052_evidence.md](Question_output/Question_046_053/Question_052/Question_052_evidence.md)

# Question 53

## Situation

A Claude Code workflow can run destructive production commands despite broad permission modes or mistaken user approval, and Claude needs to know why a command was stopped.

Verification: **SUPPORTED** (100/100)

## Solution

Add a PreToolUse hook on the Bash tool to inspect each command and its target environment before execution, match destructive patterns against production, and return a deny decision with a reason naming the blocked pattern so Claude can choose a safer action.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- shell commands
- matching destructive patterns

Verification: **SUPPORTED** (90/100)

## Agentic Engineering Concepts

- PreToolUse hook
- permission-mode checks
- bypassPermissions mode
- deny decision with a reason

Verification: **SUPPORTED** (95/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Add a PreToolUse hook on the Bash tool that inspects each command and its target environment before it runs, matching destructive patterns against production | `PRACTICAL_GUIDANCE` |
| Have the hook return a deny decision with a reason that names the blocked pattern, so Claude can choose a safer action instead | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Automate actions with hooks – Hooks and permission modes](https://code.claude.com/docs/en/hooks-guide#hooks-and-permission-modes) (source: references)
- [Claude Code documentation: Automate actions with hooks – Block edits to protected files](https://code.claude.com/docs/en/hooks-guide#block-edits-to-protected-files) (source: references)
- [Claude Code documentation: Automate actions with hooks – Structured JSON output](https://code.claude.com/docs/en/hooks-guide#structured-json-output) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (90/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_053_evidence.json](Question_output/Question_046_053/Question_053/Question_053_evidence.json)
- [Question_053_takeaways.md](Question_output/Question_046_053/Question_053/Question_053_takeaways.md)
- [Question_053_evidence.md](Question_output/Question_046_053/Question_053/Question_053_evidence.md)

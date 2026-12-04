# Full complete takeaways — Full_Practice_Exam_5

# Question 1

## Situation

An address-update tool returns a success-shaped string when a locked customer record or validation failure prevents saving, causing Claude to falsely confirm the update.

Verification: **SUPPORTED** (100/100)

## Solution

Return a tool_result with is_error set to true and a message naming the failure category, so Claude can retry, ask for a fix, or explain it.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- validation

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Agentic Engineering Concepts

- tool_result
- is_error

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| When a tool fails, its result should say so. | `DOCUMENTATION_BASED_PRACTICE` |
| Return a tool_result with is_error set to true and a message naming the failure category. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Handle tool calls – Handling errors with is_error](https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls#handling-errors-with-is-error) (source: references)
- [Claude Platform documentation: Build a tool-using agent – Ring 4: Error handling](https://platform.claude.com/docs/en/agents-and-tools/tool-use/build-a-tool-using-agent#ring-4-error-handling) (source: references)
- [Anthropic Engineering: Writing effective tools for AI agents—using AI agents](https://www.anthropic.com/engineering/writing-tools-for-agents) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 3 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_001_evidence.json](Question_output/Question_001_015/Question_001/Question_001_evidence.json)
- [Question_001_takeaways.md](Question_output/Question_001_015/Question_001/Question_001_takeaways.md)
- [Question_001_evidence.md](Question_output/Question_001_015/Question_001/Question_001_evidence.md)

# Question 2

## Situation

Five service folders in a monorepo have drifted copies of shared API and testing conventions in their CLAUDE.md files.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Move the shared conventions into one file and import it with @path syntax from each service's CLAUDE.md, keeping service-specific rules local.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- monorepo
- Relative import paths

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- CLAUDE.md
- @path syntax

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Move the shared conventions into one file and import it with @path syntax from each service's CLAUDE.md, keeping service-specific rules local | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: How Claude remembers your project – Import additional files](https://code.claude.com/docs/en/memory#import-additional-files) (source: references)
- [Claude Code documentation: How Claude remembers your project – How CLAUDE.md files load](https://code.claude.com/docs/en/memory#how-claude-md-files-load) (source: references)
- [Claude Code documentation: How Claude remembers your project – Choose where to put CLAUDE.md files](https://code.claude.com/docs/en/memory#choose-where-to-put-claude-md-files) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (80/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_002_evidence.json](Question_output/Question_001_015/Question_002/Question_002_evidence.json)
- [Question_002_takeaways.md](Question_output/Question_001_015/Question_002/Question_002_takeaways.md)
- [Question_002_evidence.md](Question_output/Question_001_015/Question_002/Question_002_evidence.md)

# Question 3

## Situation

A research assistant using the Claude API must keep working during an outage by failing over to Claude in Amazon Bedrock.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Inventory each feature, check Bedrock support, design fallbacks using inline documents, its own search, and real-time requests, then test failover before relying on it.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- real-time requests

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- server-side web search
- failover

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Inventory each feature and check it against Bedrock's support. | `DOCUMENTATION_BASED_PRACTICE` |
| Design fallback paths using inline documents, its own search, and real-time requests. | `DOCUMENTATION_BASED_PRACTICE` |
| Test failover before relying on it. | `PRACTICAL_GUIDANCE` |
| Document which capabilities degrade during failover to set expectations for users and support teams. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Claude on Amazon Bedrock – Features not supported](https://platform.claude.com/docs/en/build-with-claude/claude-on-amazon-bedrock#features-not-supported) (source: references)
- [Claude Platform documentation: Claude on Amazon Bedrock – API model IDs](<https://platform.claude.com/docs/en/build-with-claude/claude-on-amazon-bedrock#api-model-ids>) (source: references)
- [Claude Platform documentation: Claude on Amazon Bedrock – Supported feature highlights](<https://platform.claude.com/docs/en/build-with-claude/claude-on-amazon-bedrock#supported-feature-highlights>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 3 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_003_evidence.json](Question_output/Question_001_015/Question_003/Question_003_evidence.json)
- [Question_003_takeaways.md](Question_output/Question_001_015/Question_003/Question_003_takeaways.md)
- [Question_003_evidence.md](Question_output/Question_001_015/Question_003/Question_003_evidence.md)

# Question 4

## Situation

A newer model improves reasoning by 11 percent but breaks the required output structure in 4 percent of responses, while the current model meets it.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Revise the system prompt for the newer model, repeat representative and regression evaluations, and migrate only after the results resolve the observed formatting regression while retaining the reasoning improvement.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- output structure

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- system prompt
- regression evaluations
- capability evals
- model migration

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Adjust prompts for a new model. | `DOCUMENTATION_GUIDANCE_AND_ANTHROPIC_RECOMMENDATION` |
| Regression evals should pass at nearly 100 percent. | `PRACTICAL_GUIDANCE` |
| Migrate once the revised prompt resolves the regression and keeps the reasoning improvement. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Prompting best practices – Migration considerations](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#migration-considerations) (source: references)
- [Anthropic Engineering: Demystifying evals for AI agents – Capability vs. regression evals](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#capability-vs-regression-evals) (source: references)
- [Claude Platform documentation: Define success criteria and build evaluations – Build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#build-evaluations) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 3 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_004_evidence.json](Question_output/Question_001_015/Question_004/Question_004_evidence.json)
- [Question_004_takeaways.md](Question_output/Question_001_015/Question_004/Question_004_takeaways.md)
- [Question_004_evidence.md](Question_output/Question_001_015/Question_004/Question_004_evidence.md)

# Question 5

## Situation

A team launching a Claude support assistant needs its rate limits to absorb a forecast peak of 600 requests per minute.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Estimate peak requests, uncached input tokens, and output tokens per minute, compare each with its limit, and request higher limits before launch.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- rate limits
- requests per minute
- input tokens per minute
- output tokens per minute
- 429

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- cached system prompt

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Estimate peak requests, uncached input tokens, and output tokens per minute, compare each with its limit, and request higher limits before launch. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Rate limits – Rate limits](https://platform.claude.com/docs/en/api/rate-limits#rate-limits) (source: references)
- [Claude Platform documentation: Rate limits – Cache-aware ITPM](https://platform.claude.com/docs/en/api/rate-limits#cache-aware-itpm) (source: references)
- [Claude Platform documentation: Rate limits – Requesting higher limits](https://platform.claude.com/docs/en/api/rate-limits#requesting-higher-limits) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_005_evidence.json](Question_output/Question_001_015/Question_005/Question_005_evidence.json)
- [Question_005_takeaways.md](Question_output/Question_001_015/Question_005/Question_005_takeaways.md)
- [Question_005_evidence.md](Question_output/Question_001_015/Question_005/Question_005_evidence.md)

# Question 6

## Situation

A reply-drafting prompt mixes instructions, example tickets and the actual ticket in plain paragraphs, causing example details to leak into replies and making parsing difficult.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Wrap examples in example tags inside an examples tag, place the actual ticket in an input tag and instructions in an instructions tag, and ask Claude to put the reply in a named tag such as reply so the parser extracts only that tag's content.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- XML format indicators
- XML tags
- parser

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- instructions
- context
- examples
- variable inputs

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use XML tags to separate instructions, context, examples, and variable inputs. | `ANTHROPIC_RECOMMENDATION` |
| Wrap examples in example tags inside an examples tag. | `DOCUMENTATION_GUIDANCE` |
| Put the actual ticket in its own input tag. | `DOCUMENTATION_BASED_PRACTICE` |
| Keep instructions in a separate instructions tag. | `DOCUMENTATION_BASED_PRACTICE` |
| Ask Claude to write the reply inside a named tag such as reply. | `ANTHROPIC_RECOMMENDATION` |
| Have the parser extract only the content of the reply tag. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Prompting best practices – Structure prompts with XML tags](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#structure-prompts-with-xml-tags) (source: references)
- [Claude Platform documentation: Prompting best practices – Use examples effectively](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#use-examples-effectively) (source: references)
- [Claude Platform documentation: Prompting best practices – Control the format of responses](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#control-the-format-of-responses) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_006_evidence.json](Question_output/Question_001_015/Question_006/Question_006_evidence.json)
- [Question_006_takeaways.md](Question_output/Question_001_015/Question_006/Question_006_takeaways.md)
- [Question_006_evidence.md](Question_output/Question_001_015/Question_006/Question_006_evidence.md)

# Question 7

## Situation

A sports analytics team needs to choose a Claude model for post-match summaries without defined quality, latency, or cost targets.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Clarify the required quality, latency, and cost targets with the product team, then compare models against those workload-specific requirements.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- latency

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- Model selection
- real prompts and data

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Make quality, latency, and cost targets explicit before choosing a model. | `PRACTICAL_GUIDANCE` |
| Build a good evaluation set from real prompts and data. | `DOCUMENTATION_GUIDANCE_AND_ANTHROPIC_RECOMMENDATION` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Choosing the right model – Establish key criteria](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model#establish-key-criteria) (source: references)
- [Claude Platform documentation: Choosing the right model – Decide whether to upgrade or change models](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model#decide-whether-to-upgrade-or-change-models) (source: references)
- [Claude Platform documentation: Define success criteria and build evaluations – Define your success criteria](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#define-your-success-criteria) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (80/100): Fields: 2 supported, 4 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_007_evidence.json](Question_output/Question_001_015/Question_007/Question_007_evidence.json)
- [Question_007_takeaways.md](Question_output/Question_001_015/Question_007/Question_007_takeaways.md)
- [Question_007_evidence.md](Question_output/Question_001_015/Question_007/Question_007_evidence.md)

# Question 8

## Situation

Independent vendor reviews mixed evidence and exhausted the context window before scoring finished.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Have a coordinator delegate each vendor to its own subagent with an isolated context, require each subagent to return rubric scores with cited evidence, and compare those scores against the 12-point security rubric to recommend one vendor.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- parallelization

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- coordinator
- subagent
- isolated context
- synthesis
- context window

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Delegate independent, well-scoped vendor reviews to separate subagents with isolated contexts. | `ANTHROPIC_RECOMMENDATION` |
| Require each subagent to return rubric scores with cited evidence. | `PRACTICAL_GUIDANCE` |
| Apply the same rubric to all four result sets and produce one recommendation. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (95/100)

## Links

- [Claude Platform documentation: Multiagent orchestration – What to delegate](https://platform.claude.com/docs/en/managed-agents/multiagent-orchestration#what-to-delegate) (source: explanation, references)
- [Anthropic Engineering: Building Effective AI Agents – Workflow: Parallelization](https://www.anthropic.com/engineering/building-effective-agents#workflow-parallelization) (source: explanation, references)
- [Anthropic Engineering: Building Effective AI Agents – Workflow: Orchestrator-workers](<https://www.anthropic.com/engineering/building-effective-agents#workflow-orchestrator-workers>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 3 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_008_evidence.json](Question_output/Question_001_015/Question_008/Question_008_evidence.json)
- [Question_008_takeaways.md](Question_output/Question_001_015/Question_008/Question_008_takeaways.md)
- [Question_008_evidence.md](Question_output/Question_001_015/Question_008/Question_008_evidence.md)

# Question 9

## Situation

A Claude research assistant handles reports that may contain injected instructions, while unsafe behavior must remain restricted if any single safeguard fails.

Verification: **SUPPORTED** (100/100)

## Solution

Layer complementary safeguards across inputs, tool permissions, execution boundaries, and outputs so independent controls can still contain a single safeguard's failure.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- tool authorization
- execution restrictions

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- indirect prompt injection
- tool boundary
- output review

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Treat retrieved content as untrusted. | `ANTHROPIC_RECOMMENDATION` |
| Enforce boundaries outside the model. | `DOCUMENTATION_GUIDANCE` |
| Test what happens when each control fails. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Mitigate jailbreaks and prompt injections – Indirect prompt injection](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks#indirect-prompt-injection) (source: references)
- [Claude Code documentation: Securely deploying AI agents – Security boundaries](https://code.claude.com/docs/en/agent-sdk/secure-deployment#security-boundaries) (source: references)
- [Claude Platform documentation: Mitigate jailbreaks and prompt injections – Advanced: Chain safeguards](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks#advanced-chain-safeguards) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 3 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_009_evidence.json](Question_output/Question_001_015/Question_009/Question_009_evidence.json)
- [Question_009_takeaways.md](Question_output/Question_001_015/Question_009/Question_009_takeaways.md)
- [Question_009_evidence.md](Question_output/Question_001_015/Question_009/Question_009_evidence.md)

# Question 10

## Situation

An incident-summary prompt names six required fields, but severity and impact formatting vary between outputs.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Add three to five example incidents with expected summaries in example tags showing the exact severity scale and expected impact length, then pass the existing evaluation set before release.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- output format

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- examples
- evaluation set
- example tags

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Add three to five example incidents with their expected summaries, wrapped in example tags, that show the exact severity scale and the expected length of the impact field. | `PRACTICAL_GUIDANCE` |
| Use relevant, diverse examples to improve accuracy and consistency. | `ANTHROPIC_RECOMMENDATION` |
| Run the revised prompt through the existing evaluation set to confirm that variation has dropped. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Prompting best practices – Use examples effectively](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#use-examples-effectively) (source: references)
- [Claude Platform documentation: Increase output consistency – Constrain with examples](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/increase-consistency#constrain-with-examples) (source: references)
- [Claude Platform documentation: Glossary – Temperature](<https://platform.claude.com/docs/en/about-claude/glossary#temperature>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 3 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_010_evidence.json](Question_output/Question_001_015/Question_010/Question_010_evidence.json)
- [Question_010_takeaways.md](Question_output/Question_001_015/Question_010/Question_010_takeaways.md)
- [Question_010_evidence.md](Question_output/Question_001_015/Question_010/Question_010_evidence.md)

# Question 11

## Situation

Technician notes may contain badge numbers and door access codes that company policy prohibits sending to external model services and reports never need.

Verification: **SUPPORTED** (100/100)

## Solution

Define the outbound trust boundary, identify permitted content, and filter or redact prohibited identifiers before any request leaves the application.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## CS Concepts

- filtering or redaction
- sanitization
- data-minimization principle
- sensitive information disclosure

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- outbound trust boundary

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Define the outbound trust boundary, identify permitted content, and filter or redact prohibited identifiers before any request leaves the application. | `PRACTICAL_GUIDANCE` |
| Stop the request when it cannot meet the condition that the model service receives only permitted content. | `PRACTICAL_GUIDANCE` |
| If Claude does not need information to do the task, do not include it. | `ANTHROPIC_RECOMMENDATION` |
| Validate the path with representative identifier formats. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Reduce prompt leak – Strategies to reduce prompt leak](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-prompt-leak#strategies-to-reduce-prompt-leak) (source: references)
- [OWASP Gen AI Security Project: LLM02:2025 Sensitive Information Disclosure](https://genai.owasp.org/llmrisk/llm022025-sensitive-information-disclosure/) (source: references)
- [Claude Platform documentation: API and data retention – How Anthropic approaches data retention](<https://platform.claude.com/docs/en/manage-claude/api-and-data-retention#how-anthropic-approaches-data-retention>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 3 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_011_evidence.json](Question_output/Question_001_015/Question_011/Question_011_evidence.json)
- [Question_011_takeaways.md](Question_output/Question_001_015/Question_011/Question_011_takeaways.md)
- [Question_011_evidence.md](Question_output/Question_001_015/Question_011/Question_011_evidence.md)

# Question 12

## Situation

A new engineer treats prompt engineering and context engineering as interchangeable in a document review with many tool calls and findings carried between steps.

Verification: **SUPPORTED** (100/100)

## Solution

Prompt engineering shapes task instructions and examples, while context engineering selects and manages relevant instructions, data, and state across the review's turns and tool interactions.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- inference
- tokens
- task state

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- prompt engineering
- context engineering
- tool calls
- tool results
- retrieved data

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Choose what to retrieve, keep, summarize, or drop, aiming for the smallest set of high-signal tokens. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Anthropic Engineering: Effective context engineering for AI agents – Context engineering vs. prompt engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents#context-engineering-vs-prompt-engineering) (source: references)
- [Anthropic Engineering: Effective context engineering for AI agents – The anatomy of effective context](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents#the-anatomy-of-effective-context) (source: references)
- [Claude Platform documentation: Prompting best practices – Be clear and direct](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#be-clear-and-direct) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_012_evidence.json](Question_output/Question_001_015/Question_012/Question_012_evidence.json)
- [Question_012_takeaways.md](Question_output/Question_001_015/Question_012/Question_012_takeaways.md)
- [Question_012_evidence.md](Question_output/Question_001_015/Question_012/Question_012_evidence.md)

# Question 13

## Situation

Compliance report generation takes five to twelve minutes, causing HTTP client timeouts while the proxy drops idle connections after five minutes.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Return 202 Accepted with a job ID, generate the report in a background worker using streaming, and let clients poll a status endpoint for the result.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- HTTP request
- 202 Accepted
- job ID
- background worker
- status endpoint
- streaming
- timeout

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- streaming Messages API
- Message Batches API

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Work that runs for minutes should not hold an HTTP request open. | `PRACTICAL_GUIDANCE` |
| Return 202 Accepted with a job ID, run generation in a background worker, and expose a status endpoint so clients can disconnect and retrieve the result. | `PRACTICAL_GUIDANCE` |
| Use the streaming Messages API or the Message Batches API for long requests, especially those over ten minutes. | `ANTHROPIC_RECOMMENDATION` |
| The worker should stream even though no user sees the stream. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Errors – Long requests](https://platform.claude.com/docs/en/api/errors#long-requests) (source: references)
- [Claude Platform documentation: Python SDK – Long requests](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/python#long-requests) (source: references)
- [MDN Web Docs: 202 Accepted](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/202) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 2 supported, 4 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_013_evidence.json](Question_output/Question_001_015/Question_013/Question_013_evidence.json)
- [Question_013_takeaways.md](Question_output/Question_001_015/Question_013/Question_013_takeaways.md)
- [Question_013_evidence.md](Question_output/Question_001_015/Question_013/Question_013_evidence.md)

# Question 14

## Situation

A demand-forecasting agent incurs high costs and rarely delegates cleaning tasks to its data-cleaning subagent.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

In the subagent's AgentDefinition, set the model field to a lower-cost model such as haiku, and replace the vague description with a specific statement of when Claude should use it.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Historical verification of previous classification: Verification: **UNSUPPORTED** (65/100)

## Agentic Engineering Concepts

- Claude Agent SDK
- subagent
- AgentDefinition
- model field
- description
- model ID

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Set the subagent's model field to a lower-cost model such as haiku. | `DOCUMENTATION_GUIDANCE` |
| Replace the vague description with a specific statement of when Claude should use it. | `ANTHROPIC_RECOMMENDATION` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Subagents in the SDK – AgentDefinition configuration](https://code.claude.com/docs/en/agent-sdk/subagents#agentdefinition-configuration) (source: references)
- [Claude Code documentation: Subagents in the SDK – Automatic invocation](https://code.claude.com/docs/en/agent-sdk/subagents#automatic-invocation) (source: references)
- [Claude Code documentation: Subagents in the SDK – Benefits of using subagents](<https://code.claude.com/docs/en/agent-sdk/subagents#benefits-of-using-subagents>) (source: references)

## Overall Verification

**FAIL** (65/100): Fields: 3 supported, 2 needing review, 1 unsupported/quotation-not-found; verification status: FAIL; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_014_evidence.json](Question_output/Question_001_015/Question_014/Question_014_evidence.json)
- [Question_014_takeaways.md](Question_output/Question_001_015/Question_014/Question_014_takeaways.md)
- [Question_014_evidence.md](Question_output/Question_001_015/Question_014/Question_014_evidence.md)

# Question 15

## Situation

The invoice extractor invents plausible po_number strings when purchase orders are absent, leaving downstream code unable to identify genuinely missing values.

Verification: **SUPPORTED** (95/100)

## Solution

Allow null for po_number using anyOf of string and null, keep it required, instruct Claude to return null when no purchase order appears, and check each returned po_number against the purchasing system before use, routing mismatches to a reviewer.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- structured outputs
- schema
- null
- anyOf
- string
- validation
- source of truth

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- reviewer

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Allow null for po_number with anyOf of string and null, keep it required, and instruct Claude to return null when no purchase order appears. | `DOCUMENTATION_BASED_PRACTICE` |
| Check each returned po_number against the purchasing system before using it, and route any mismatches to a reviewer. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Structured outputs – JSON Schema limitations](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#json-schema-limitations) (source: references)
- [Claude Platform documentation: Structured outputs – Invalid outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#invalid-outputs) (source: references)
- [Claude Platform documentation: Structured outputs – Schema complexity limits](<https://platform.claude.com/docs/en/build-with-claude/structured-outputs#schema-complexity-limits>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_015_evidence.json](Question_output/Question_001_015/Question_015/Question_015_evidence.json)
- [Question_015_takeaways.md](Question_output/Question_001_015/Question_015/Question_015_takeaways.md)
- [Question_015_evidence.md](Question_output/Question_001_015/Question_015/Question_015_evidence.md)

# Question 16

## Situation

A PostToolUse hook formats files only some of the time, and debug mode shows nothing extra in the terminal.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Before rewriting the hook, read the debug log under ~/.claude/debug and check its Hooks lines for each run's matched tool, status, and duration.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- matcher
- timed out

Verification: **UNSUPPORTED** (70/100)

## Agentic Engineering Concepts

- PostToolUse hook
- debug log

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Before rewriting the hook, read the debug log under ~/.claude/debug and check its Hooks lines for each run's matched tool, status, and duration. | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Hooks reference – Debug hooks](https://code.claude.com/docs/en/hooks#debug-hooks) (source: references)
- [Claude Code documentation: Hooks reference – Hook events](<https://code.claude.com/docs/en/hooks#hook-events>) (source: references)
- [Claude Code documentation: Hooks reference – Configuration](<https://code.claude.com/docs/en/hooks#configuration>) (source: references)

## Overall Verification

**FAIL** (70/100): Fields: 3 supported, 2 needing review, 1 unsupported/quotation-not-found; verification status: FAIL; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_016_evidence.json](Question_output/Question_016_030/Question_016/Question_016_evidence.json)
- [Question_016_takeaways.md](Question_output/Question_016_030/Question_016/Question_016_takeaways.md)
- [Question_016_evidence.md](Question_output/Question_016_030/Question_016/Question_016_evidence.md)

# Question 17

## Situation

A Claude-powered archive search service is used daily and requires ownership beyond launch as its model approaches deprecation.

Verification: **SUPPORTED** (100/100)

## Solution

Operate and maintain the service through monitoring, incident response, and planned improvements.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- monitoring
- incident response
- regression suite

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- evals
- capability tests

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Test applications with newer models well before the current model's retirement date. | `ANTHROPIC_RECOMMENDATION` |
| Maintain and run evals continuously after launch. | `DOCUMENTATION_GUIDANCE` |
| Set clear operational ownership for ongoing work. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Anthropic Engineering: Demystifying evals for AI agents – Maintain and use the eval long-term](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#maintain-and-use-the-eval-long-term) (source: references)
- [Claude Platform documentation: Model deprecations – Best practices](https://platform.claude.com/docs/en/about-claude/model-deprecations#best-practices) (source: references)
- [Anthropic Engineering: Demystifying evals for AI agents – How evals fit with other methods for a holistic understanding of agents](<https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#how-evals-fit-with-other-methods-for-a-holistic-understanding-of-agents>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_017_evidence.json](Question_output/Question_016_030/Question_017/Question_017_evidence.json)
- [Question_017_takeaways.md](Question_output/Question_016_030/Question_017/Question_017_takeaways.md)
- [Question_017_evidence.md](Question_output/Question_016_030/Question_017/Question_017_evidence.md)

# Question 18

## Situation

After migrating a document pipeline from Claude Sonnet 4.6 to a newer Claude model while retaining old token counts and budgets, requests exceed the context window, max_tokens settings no longer fit, and costs rise faster than traffic.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Recount representative prompts with the token counting endpoint against the new model, then revise context, max_tokens, and cost budgets using the new counts rather than counts measured on the older model.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- tokenizer
- tokens

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- token counting endpoint
- system prompts
- tools
- max_tokens
- context window

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Recount representative prompts against the model you plan to use rather than reusing counts from earlier models. | `DOCUMENTATION_GUIDANCE` |
| Revise context, max_tokens, and cost budgets using the new counts rather than counts measured on the older model. | `PRACTICAL_GUIDANCE` |
| Monitor actual usage after the change to confirm that revised budgets match real traffic. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Token counting – Supported models](https://platform.claude.com/docs/en/build-with-claude/token-counting#supported-models) (source: references)
- [Claude Platform documentation: Token counting – How to count message tokens](https://platform.claude.com/docs/en/build-with-claude/token-counting#how-to-count-message-tokens) (source: references)
- [Claude Platform documentation: Context windows – How the context window works](https://platform.claude.com/docs/en/build-with-claude/context-windows#how-the-context-window-works) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 3 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_018_evidence.json](Question_output/Question_016_030/Question_018/Question_018_evidence.json)
- [Question_018_takeaways.md](Question_output/Question_016_030/Question_018/Question_018_takeaways.md)
- [Question_018_evidence.md](Question_output/Question_016_030/Question_018/Question_018_evidence.md)

# Question 19

## Situation

A shared Claude API key prevents the team from attributing a usage spike or revoking access without stopping all three systems.

Verification: **SUPPORTED** (100/100)

## Solution

Issue a separate key for each system and environment, place the keys in workspaces with their own spend and rate limits, and track usage per workspace and per key.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- API keys
- spend and rate limits

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- None

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use separate API keys for different purposes and environments. | `ANTHROPIC_RECOMMENDATION` |
| Place the keys in workspaces with their own spend and rate limits. | `PRACTICAL_GUIDANCE` |
| Track usage per workspace and per key. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Help Center: API Key Best Practices – Use separate keys for different purposes](https://support.claude.com/en/articles/9767949-api-key-best-practices-keeping-your-keys-safe-and-secure#h_84bf246403) (source: references)
- [Claude Platform documentation: Workspaces – Set workspace limits](https://platform.claude.com/docs/en/manage-claude/workspaces#set-workspace-limits) (source: references)
- [Claude Platform documentation: Workspaces – Usage and cost tracking](https://platform.claude.com/docs/en/manage-claude/workspaces#usage-and-cost-tracking) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 3 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_019_evidence.json](Question_output/Question_016_030/Question_019/Question_019_evidence.json)
- [Question_019_takeaways.md](Question_output/Question_016_030/Question_019/Question_019_takeaways.md)
- [Question_019_evidence.md](Question_output/Question_016_030/Question_019/Question_019_evidence.md)

# Question 20

## Situation

An unattended Claude Code session opened a pull request for a rate-limiter feature, but its own tests alone do not provide a dependable review.

Verification: **SUPPORTED** (98/100)

## Solution

Have Claude iterate against independent checks such as the existing test suite and build before opening the pull request, then have a subagent review the diff in a fresh context against the plan and requirements, followed by human review of its findings and the diff.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## CS Concepts

- rate-limiter
- test suite
- build
- diff

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- independent checks
- fresh context
- adversarial review

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Give Claude a way to verify its work with a test suite, build, or another pass-or-fail check, and have it iterate until the check passes. | `ANTHROPIC_RECOMMENDATION` |
| Use the existing test suite and build, not only tests written in the same session, to provide an independent signal. | `DOCUMENTATION_BASED_PRACTICE` |
| Before treating a task as done, have a subagent review the diff in a fresh context against the plan and criteria. | `DOCUMENTATION_GUIDANCE` |
| Complete a human review of the subagent's findings and the diff. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Code documentation: Best practices for Claude Code – Give Claude a way to verify its work](https://code.claude.com/docs/en/best-practices#give-claude-a-way-to-verify-its-work) (source: references)
- [Claude Code documentation: Best practices for Claude Code – Add an adversarial review step](https://code.claude.com/docs/en/best-practices#add-an-adversarial-review-step) (source: references)
- [Claude Code documentation: Best practices for Claude Code – Avoid common failure patterns](<https://code.claude.com/docs/en/best-practices#avoid-common-failure-patterns>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 2 supported, 4 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_020_evidence.json](Question_output/Question_016_030/Question_020/Question_020_evidence.json)
- [Question_020_takeaways.md](Question_output/Question_016_030/Question_020/Question_020_takeaways.md)
- [Question_020_evidence.md](Question_output/Question_016_030/Question_020/Question_020_evidence.md)

# Question 21

## Situation

A support assistant using embeddings and BM25 often misses manual chunks that do not identify their product.

Verification: **SUPPORTED** (100/100)

## Solution

Use Claude to generate a short chunk-specific context from the full document, including the product and section, and prepend it to each chunk before embedding and BM25 indexing.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- embeddings
- BM25
- BM25 indexing

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- Contextual Retrieval
- prompt caching

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use Claude to write a short chunk-specific context, such as the product and the section, and prepend it to each chunk before embedding and BM25 indexing. | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Anthropic: Introducing Contextual Retrieval – Introducing Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval#introducing-contextual-retrieval) (source: references)
- [Anthropic: Introducing Contextual Retrieval – Implementing Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval#implementing-contextual-retrieval) (source: references)
- [Anthropic: Introducing Contextual Retrieval – A note on simply using a longer prompt](<https://www.anthropic.com/news/contextual-retrieval#a-note-on-simply-using-a-longer-prompt>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_021_evidence.json](Question_output/Question_016_030/Question_021/Question_021_evidence.json)
- [Question_021_takeaways.md](Question_output/Question_016_030/Question_021/Question_021_takeaways.md)
- [Question_021_evidence.md](Question_output/Question_016_030/Question_021/Question_021_evidence.md)

# Question 22

## Situation

Paused claims disappear after service restarts, and customers receive duplicate notices when the approval node emails them before interrupt.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Use a durable checkpointer such as PostgresSaver with a stable thread_id per claim and resume the graph with a Command carrying the decision; move the customer email after interrupt or into a separate node because a resumed node runs again from its start.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- side effects
- idempotent
- upsert

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- LangGraph
- interrupt
- checkpointer
- thread_id
- Command
- checkpoints

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use a durable checkpointer such as PostgresSaver in production. | `DOCUMENTATION_GUIDANCE` |
| Place side effects after the interrupt, separate them into their own node, or make them idempotent. | `DOCUMENTATION_GUIDANCE` |
| Where a side effect must stay before the pause, make it idempotent, for example with an upsert. | `DOCUMENTATION_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [LangChain documentation: LangGraph Interrupts – Pause using interrupt](https://docs.langchain.com/oss/python/langgraph/interrupts#pause-using-interrupt) (source: references)
- [LangChain documentation: LangGraph Interrupts – Side effects called before interrupt must be idempotent](https://docs.langchain.com/oss/python/langgraph/interrupts#side-effects-called-before-interrupt-must-be-idempotent) (source: references)
- [LangChain documentation: LangGraph Persistence – MemorySaver does not persist between restarts](https://docs.langchain.com/oss/python/langgraph/persistence#memorysaver-does-not-persist-between-restarts) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 3 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_022_evidence.json](Question_output/Question_016_030/Question_022/Question_022_evidence.json)
- [Question_022_takeaways.md](Question_output/Question_016_030/Question_022/Question_022_takeaways.md)
- [Question_022_evidence.md](Question_output/Question_016_030/Question_022/Question_022_evidence.md)

# Question 23

## Situation

A SaaS company's Claude assistant has high input costs and must prevent one client's documents from appearing in another client's answers.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Place shared instructions and tool definitions first with a cache breakpoint, add each client's retrieved documents after it, and retrieve documents using the client ID from the authenticated session on the server rather than text in the user's message.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- authentication
- client ID

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- Prompt caching
- cache breakpoint
- tool definitions
- retrieval

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Scope retrieval by the client identity established by authentication on the server, not by anything a user types. | `PRACTICAL_GUIDANCE` |
| Log which client's documents were retrieved for each request. | `PRACTICAL_GUIDANCE` |
| Place shared instructions and tools first, with a breakpoint after them, and client documents afterward. | `PRACTICAL_GUIDANCE` |
| Use cache_read_input_tokens to confirm cache savings. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Prompt caching – Cache storage and sharing](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#cache-storage-and-sharing) (source: references)
- [Claude Platform documentation: Prompt caching – Structuring your prompt](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#structuring-your-prompt) (source: references)
- [Claude Platform documentation: Mitigate jailbreaks and prompt injections – Indirect prompt injection](<https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks#indirect-prompt-injection>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 2 supported, 4 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_023_evidence.json](Question_output/Question_016_030/Question_023/Question_023_evidence.json)
- [Question_023_takeaways.md](Question_output/Question_016_030/Question_023/Question_023_takeaways.md)
- [Question_023_evidence.md](Question_output/Question_016_030/Question_023/Question_023_evidence.md)

# Question 24

## Situation

A single Claude call with retrieved policy passages and three worked examples already meets the HR policy prototype's accuracy, latency, and cost targets.

Verification: **SUPPORTED** (100/100)

## Solution

Ship the single-call design with retrieval and examples, keep evaluating against the prototype's evaluation set, and add agentic components only if later evaluations show a need that the simple design cannot meet.

Verification: **SUPPORTED** (95/100)

## CS Concepts

- latency
- accuracy
- retrieval

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- multi-agent system
- agentic components
- in-context examples

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Find the simplest solution possible and increase complexity only when needed. | `ANTHROPIC_RECOMMENDATION` |
| Ship the prototype, keep evaluating, and add agents only if a measured need appears. | `PRACTICAL_GUIDANCE` |
| Use the prototype's evaluation set as the baseline for judging future added complexity. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Anthropic Engineering: Building effective agents – When (and when not) to use agents](https://www.anthropic.com/engineering/building-effective-agents#when-and-when-not-to-use-agents) (source: references)
- [Anthropic Engineering: Building effective agents – Building block: The augmented LLM](https://www.anthropic.com/engineering/building-effective-agents#building-block-the-augmented-llm) (source: references)
- [Anthropic Engineering: Building effective agents – Summary](https://www.anthropic.com/engineering/building-effective-agents#summary) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_024_evidence.json](Question_output/Question_016_030/Question_024/Question_024_evidence.json)
- [Question_024_takeaways.md](Question_output/Question_016_030/Question_024/Question_024_takeaways.md)
- [Question_024_evidence.md](Question_output/Question_016_030/Question_024/Question_024_evidence.md)

# Question 25

## Situation

A coding agent's relative file paths lead to edits in the wrong files after it changes directories, despite detailed prompt instructions.

Verification: **SUPPORTED** (100/100)

## Solution

Require absolute paths in file tools so the argument format prevents the mistake wherever the agent is working.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- relative file paths
- absolute paths
- current working directory

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- poka-yoke tools
- tool definitions
- prompt engineering

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Give tool definitions as much prompt engineering attention as the main prompt. | `ANTHROPIC_RECOMMENDATION` |
| Change tool arguments to make mistakes harder to make. | `ANTHROPIC_RECOMMENDATION` |
| Require absolute paths in file tools to prevent errors regardless of the current directory. | `ANTHROPIC_RECOMMENDATION` |

Verification: **SUPPORTED** (100/100)

## Links

- [Anthropic Engineering: Building effective agents – Appendix 2: Prompt engineering your tools](https://www.anthropic.com/engineering/building-effective-agents#appendix-2-prompt-engineering-your-tools) (source: references)
- [Anthropic Engineering: Writing effective tools for agents – Prompt-engineering your tool descriptions](<https://www.anthropic.com/engineering/writing-tools-for-agents#prompt-engineering-your-tool-descriptions>) (source: references)
- [Claude Platform documentation: Define tools – Best practices for tool definitions](<https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools#best-practices-for-tool-definitions>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (100/100): Fields: 6 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_025_evidence.json](Question_output/Question_016_030/Question_025/Question_025_evidence.json)
- [Question_025_takeaways.md](Question_output/Question_016_030/Question_025/Question_025_takeaways.md)
- [Question_025_evidence.md](Question_output/Question_016_030/Question_025/Question_025_evidence.md)

# Question 26

## Situation

An engineer suspects adaptive thinking is misconfigured because simple lookups return no thinking block while complex requests do.

Verification: **SUPPORTED** (100/100)

## Solution

Explain that adaptive thinking lets Claude decide when and how much to think, so simple requests may be answered directly, and that effort shifts how much Claude thinks.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Verification: **NEEDS_HUMAN_REVIEW** (0/100)

## Agentic Engineering Concepts

- adaptive thinking
- thinking blocks
- effort parameter

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| If the team wants more thinking on hard requests, raise effort rather than forcing a thinking block onto every simple lookup. | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Building with thinking – How thinking works](https://platform.claude.com/docs/en/build-with-claude/thinking#how-thinking-works) (source: references)
- [Claude Platform documentation: Effort – How effort works](https://platform.claude.com/docs/en/build-with-claude/effort#how-effort-works) (source: references)
- [Claude Platform documentation: Prompting best practices – Leverage thinking & interleaved thinking capabilities](<https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#leverage-thinking-and-interleaved-thinking-capabilities>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (0/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_026_evidence.json](Question_output/Question_016_030/Question_026/Question_026_evidence.json)
- [Question_026_takeaways.md](Question_output/Question_016_030/Question_026/Question_026_takeaways.md)
- [Question_026_evidence.md](Question_output/Question_016_030/Question_026/Question_026_evidence.md)

# Question 27

## Situation

After a new Opus release, 300 developers using Claude Code through Amazon Bedrock received inconsistent model versions.

Verification: **SUPPORTED** (100/100)

## Solution

Pin the approved Bedrock model IDs with the ANTHROPIC_DEFAULT model environment variables in managed settings, and update the pins deliberately.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- environment variables
- model IDs

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- pin model versions
- aliases
- fallback
- managed settings

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Pin model versions before rolling out to users. | `ANTHROPIC_RECOMMENDATION` |
| Update the pins deliberately after evaluation. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Code documentation: Model configuration – Pin models for third-party deployments](https://code.claude.com/docs/en/model-config#pin-models-for-third-party-deployments) (source: references)
- [Claude Code documentation: Model configuration – Environment variables](https://code.claude.com/docs/en/model-config#environment-variables) (source: references)
- [Claude Code documentation: Settings files and precedence – Organization settings override everything](https://code.claude.com/docs/en/settings#organization-settings-override-everything) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_027_evidence.json](Question_output/Question_016_030/Question_027/Question_027_evidence.json)
- [Question_027_takeaways.md](Question_output/Question_016_030/Question_027/Question_027_takeaways.md)
- [Question_027_evidence.md](Question_output/Question_016_030/Question_027/Question_027_evidence.md)

# Question 28

## Situation

A CI job without an attached terminal needs a machine-readable repository summary for a later pipeline step and must exit without waiting for input.

Verification: **SUPPORTED** (100/100)

## Solution

Run `claude -p "Summarize the repository" --output-format json` non-interactively to print one JSON object containing the result and session metadata, then exit for parsing by a later pipeline step.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- structured JSON
- session metadata

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- non-interactively

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| If output must conform to a specific schema, add --json-schema to the same invocation. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Run Claude Code programmatically – Basic usage](https://code.claude.com/docs/en/headless#basic-usage) (source: references)
- [Claude Code documentation: Run Claude Code programmatically – Get structured output](https://code.claude.com/docs/en/headless#get-structured-output) (source: references)
- [Claude Code documentation: Run Claude Code programmatically – Continue conversations](<https://code.claude.com/docs/en/headless#continue-conversations>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_028_evidence.json](Question_output/Question_016_030/Question_028/Question_028_evidence.json)
- [Question_028_takeaways.md](Question_output/Question_016_030/Question_028/Question_028_takeaways.md)
- [Question_028_evidence.md](Question_output/Question_016_030/Question_028/Question_028_evidence.md)

# Question 29

## Situation

An operations assistant's schema-matching JSON configuration changes may contain wrong values.

Verification: **SUPPORTED** (100/100)

## Solution

Before applying a change, confirm stop_reason is end_turn, check the values against business rules and the live service registry, and require approval for changes above a risk threshold.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- JSON
- schema
- stop_reason
- structured outputs
- business rules

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- person in the loop
- live service registry
- risk threshold

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Confirm stop_reason is end_turn before applying a change. | `PRACTICAL_GUIDANCE` |
| Check the values against business rules and the live service registry before applying a change. | `PRACTICAL_GUIDANCE` |
| Require approval for changes above a risk threshold before applying. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Structured outputs – Invalid outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#invalid-outputs) (source: references)
- [Claude Platform documentation: Stop reasons and fallback – Always check stop_reason](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons#always-check-stop-reason) (source: references)
- [Claude Platform documentation: Reduce hallucinations – Basic hallucination minimization strategies](<https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations#basic-hallucination-minimization-strategies>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_029_evidence.json](Question_output/Question_016_030/Question_029/Question_029_evidence.json)
- [Question_029_takeaways.md](Question_output/Question_016_030/Question_029/Question_029_takeaways.md)
- [Question_029_evidence.md](Question_output/Question_016_030/Question_029/Question_029_evidence.md)

# Question 30

## Situation

A response parser rewrite must be assessed for safe merge before Friday's release after the old parser crashed on non-text content.

Verification: **SUPPORTED** (100/100)

## Solution

Use table-driven tests that feed recorded responses with text, tool_use, refusal, and max_tokens stop reasons through the new parser and assert the expected handling for each case.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- Table-driven tests
- deterministic
- CI

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- tool_use
- stop_reason
- refusal
- max_tokens

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Check stop_reason for every response. | `ANTHROPIC_RECOMMENDATION` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Stop reasons and fallback – Always check stop_reason](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons#always-check-stop-reason) (source: references)
- [Claude Platform documentation: Stop reasons and fallback – refusal](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons#refusal) (source: references)
- [Claude Platform documentation: Stop reasons and fallback – max_tokens](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons#max-tokens) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_030_evidence.json](Question_output/Question_016_030/Question_030/Question_030_evidence.json)
- [Question_030_takeaways.md](Question_output/Question_016_030/Question_030/Question_030_takeaways.md)
- [Question_030_evidence.md](Question_output/Question_016_030/Question_030/Question_030_evidence.md)

# Question 31

## Situation

A developer needs to find currency rounding in a large legacy codebase while keeping the main conversation focused on findings for subsequent implementation.

Verification: **SUPPORTED** (100/100)

## Solution

Let Claude delegate the search to the built-in Explore subagent, which reads files separately and returns only a summary of its findings to the conversation.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- currency rounding

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- subagents
- read-only agent
- context

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Let Claude delegate the search to the built-in Explore subagent, which reads files separately and returns only a summary of its findings to the conversation. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Create custom subagents – Built-in subagents](https://code.claude.com/docs/en/sub-agents#built-in-subagents) (source: references)
- [Claude Code documentation: Best practices – Use subagents for investigation](https://code.claude.com/docs/en/best-practices#use-subagents-for-investigation) (source: references)
- [Claude Code documentation: Best practices – Explore first, then plan, then code](https://code.claude.com/docs/en/best-practices#explore-first-then-plan-then-code) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (75/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_031_evidence.json](Question_output/Question_031_045/Question_031/Question_031_evidence.json)
- [Question_031_takeaways.md](Question_output/Question_031_045/Question_031/Question_031_takeaways.md)
- [Question_031_evidence.md](Question_output/Question_031_045/Question_031/Question_031_evidence.md)

# Question 32

## Situation

A troubleshooting assistant’s top-ranked root cause sometimes changes for the same incident evidence, making it difficult to reliably compare two prompt revisions that looked better in a quick demo.

Verification: **SUPPORTED** (95/100)

## Solution

Run several trials per case for each revision using the same cases and trial counts, and compare their success rates and critical-failure rates.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- prompt revisions
- Outputs vary between runs

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Think in terms of success rates across trials rather than single results. | `ANTHROPIC_RECOMMENDATION` |
| Run several trials per case for each revision, and compare their success rates and critical-failure rates on the same set of cases. | `PRACTICAL_GUIDANCE` |
| Compare both revisions on the same cases and trial counts. | `PRACTICAL_GUIDANCE` |
| Reuse the same set for later revisions to make future comparisons cheap and consistent. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Anthropic Engineering: Demystifying evals for AI agents – How to think about non-determinism in evaluations for agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#how-to-think-about-non-determinism-in-evaluations-for-agents) (source: references)
- [Claude Platform documentation: Glossary – Temperature](https://platform.claude.com/docs/en/about-claude/glossary#temperature) (source: references)
- [Claude Platform documentation: Define success criteria and build evaluations – Build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#build-evaluations) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_032_evidence.json](Question_output/Question_031_045/Question_032/Question_032_evidence.json)
- [Question_032_takeaways.md](Question_output/Question_031_045/Question_032/Question_032_takeaways.md)
- [Question_032_evidence.md](Question_output/Question_031_045/Question_032/Question_032_evidence.md)

# Question 33

## Situation

A small application needs a fixed two-step process to extract invoice fields and check them against fixed business rules, while its developer is considering a full agent framework.

Verification: **SUPPORTED** (100/100)

## Solution

Call the Messages API directly to extract invoice fields with a defined output schema, then check fixed business rules in code, keeping the two-step sequence explicit and easy to debug.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- output schema
- business rules
- deterministic validation

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- persistent memory
- dynamic routing

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Call the Messages API directly for extraction with a defined output schema, then run the business-rule checks in code, keeping the two-step sequence explicit and easy to debug. | `PRACTICAL_GUIDANCE` |
| Find the simplest solution that works and add complexity only when needed. | `ANTHROPIC_RECOMMENDATION` |
| If the process later grows open-ended, add agentic pieces where they are justified. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Anthropic Engineering: Building Effective AI Agents – When (and when not) to use agents](https://www.anthropic.com/engineering/building-effective-agents#when-and-when-not-to-use-agents) (source: references)
- [Anthropic Engineering: Building Effective AI Agents – When and how to use frameworks](https://www.anthropic.com/engineering/building-effective-agents#when-and-how-to-use-frameworks) (source: references)
- [Claude Platform documentation: Structured outputs – How it works](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#how-it-works) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_033_evidence.json](Question_output/Question_031_045/Question_033/Question_033_evidence.json)
- [Question_033_takeaways.md](Question_output/Question_031_045/Question_033/Question_033_takeaways.md)
- [Question_033_evidence.md](Question_output/Question_031_045/Question_033/Question_033_evidence.md)

# Question 34

## Situation

A coding agent's custom edit_file and run_command tools receive malformed arguments and recover poorly from errors.

Verification: **SUPPORTED** (100/100)

## Solution

Use the Anthropic-schema text_editor and bash tools instead of custom equivalents, while the team still executes each operation and controls what each command and edit is allowed to do.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## CS Concepts

- custom schemas
- shell commands

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- Messages API
- text_editor
- bash

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use the Anthropic-schema text_editor and bash tools instead of custom equivalents while the team still executes each operation. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: How tool use works – Anthropic-schema tools (client-executed)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works#anthropic-schema-tools-client-executed) (source: references)
- [Claude Platform documentation: How tool use works – Where tools run](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works#where-tools-run) (source: references)
- [Claude Platform documentation: Code execution tool – Networking and security](<https://platform.claude.com/docs/en/agents-and-tools/tool-use/code-execution-tool#networking-and-security>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 2 supported, 4 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_034_evidence.json](Question_output/Question_031_045/Question_034/Question_034_evidence.json)
- [Question_034_takeaways.md](Question_output/Question_031_045/Question_034/Question_034_takeaways.md)
- [Question_034_evidence.md](Question_output/Question_031_045/Question_034/Question_034_evidence.md)

# Question 35

## Situation

A research assistant's billing report reads only top-level usage and assumes the requested model produced each response, causing invoice discrepancies when server-side fallback handles refusals.

Verification: **SUPPORTED** (100/100)

## Solution

Record each entry in usage.iterations at its own model's rates because top-level usage covers only the returned attempt, and log the response's model field and each fallback content block.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- usage.iterations array
- top-level usage
- model field

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- server-side fallback
- fallback content block

Verification: **SUPPORTED** (95/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Record each entry in usage.iterations at its own model's rates. | `DOCUMENTATION_BASED_PRACTICE` |
| Log the response's model field and each fallback content block. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Refusals and fallback – What the response contains](https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback#what-the-response-contains) (source: references)
- [Claude Platform documentation: Refusals and fallback – Billing and rate limits](https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback#billing-and-rate-limits) (source: references)
- [Claude Platform documentation: Refusals and fallback – Server-side fallback](https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback#server-side-fallback) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (95/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_035_evidence.json](Question_output/Question_031_045/Question_035/Question_035_evidence.json)
- [Question_035_takeaways.md](Question_output/Question_031_045/Question_035/Question_035_takeaways.md)
- [Question_035_evidence.md](Question_output/Question_031_045/Question_035/Question_035_evidence.md)

# Question 36

## Situation

A release-notes skill created in claude.ai settings appears in Claude Code sessions signed in with claude.ai but not for a teammate using an API key, while the whole team needs it in the repository.

Verification: **SUPPORTED** (100/100)

## Solution

Add the skill to the repository as a project skill in .claude/skills and commit it, so it loads for each teammate however they sign in.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- API key
- repository

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- project skill
- Skills synced from claude.ai

Verification: **SUPPORTED** (95/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Add the skill to the repository as a project skill in .claude/skills and commit it, so it loads for each teammate however they sign in | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Extend Claude with skills – Where synced skills load](https://code.claude.com/docs/en/skills#where-synced-skills-load) (source: references)
- [Claude Code documentation: Extend Claude with skills – Choose where skills load](https://code.claude.com/docs/en/skills#where-skills-live) (source: references)
- [Claude Code documentation: Extend Claude Code – Compare similar features](https://code.claude.com/docs/en/features-overview#compare-similar-features) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (95/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_036_evidence.json](Question_output/Question_031_045/Question_036/Question_036_evidence.json)
- [Question_036_takeaways.md](Question_output/Question_031_045/Question_036/Question_036_takeaways.md)
- [Question_036_evidence.md](Question_output/Question_031_045/Question_036/Question_036_evidence.md)

# Question 37

## Situation

A team-wide documentation-linting plugin slows one developer's sessions on an unrelated prototype, while teammates and the shared configuration must remain unaffected.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Choose Uninstall for the plugin and pick Disable for me to write false for that plugin in the local .claude/settings.local.json, leaving the shared file and teammates unaffected.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- .claude/settings.json
- .claude/settings.local.json

Verification: **UNSUPPORTED** (35/100)

## Agentic Engineering Concepts

- documentation-linting plugin
- Disable for me

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Choose Uninstall for the plugin and pick Disable for me. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Install and manage plugins – Uninstall a plugin the project enables](https://code.claude.com/docs/en/discover-plugins#uninstall-a-plugin-the-project-enables) (source: references)
- [Claude Code documentation: Settings files and precedence – Keep personal settings out of a repository](https://code.claude.com/docs/en/settings#keep-personal-settings-out-of-a-repository) (source: references)
- [Claude Code documentation: Install and manage plugins – See what an installed plugin adds to your sessions](https://code.claude.com/docs/en/discover-plugins#see-what-an-installed-plugin-adds-to-your-sessions) (source: references)

## Overall Verification

**FAIL** (35/100): Fields: 2 supported, 2 needing review, 1 unsupported/quotation-not-found; verification status: FAIL; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_037_evidence.json](Question_output/Question_031_045/Question_037/Question_037_evidence.json)
- [Question_037_takeaways.md](Question_output/Question_031_045/Question_037/Question_037_takeaways.md)
- [Question_037_evidence.md](Question_output/Question_031_045/Question_037/Question_037_evidence.md)

# Question 38

## Situation

A publishing team needs Claude to check image metadata before articles go live, but an available built-in tool lacks a required licensing-field check, and the team must maintain its chosen approach.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Compare supported extension options with a custom implementation, including the missing licensing check and ongoing maintenance costs, then choose the approach that satisfies the complete functional requirement.

Verification: **UNSUPPORTED** (60/100)

## CS Concepts

- image metadata
- testing

Verification: **SUPPORTED** (90/100)

## Agentic Engineering Concepts

- supported extension points
- clear, well-scoped tools

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Compare supported extension options with a custom implementation, including the missing licensing check and ongoing maintenance costs, and choose an approach that satisfies the complete functional requirement. | `PRACTICAL_GUIDANCE` |
| Verify the built-in tool's actual capabilities and supported extension points rather than assuming a near match is sufficient. | `PRACTICAL_GUIDANCE` |
| If an extension cannot implement the check reliably, consider a custom tool and include its definition, testing, and ongoing maintenance in the comparison. | `PRACTICAL_GUIDANCE` |
| Whichever option wins, present one clearly described capability to Claude. | `ANTHROPIC_RECOMMENDATION` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Extend Claude Code – Compare similar features](https://code.claude.com/docs/en/features-overview#compare-similar-features) (source: references)
- [Claude Platform documentation: Define tools – Best practices for tool definitions](https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools#best-practices-for-tool-definitions) (source: references)
- [Anthropic Engineering: Writing effective tools for AI agents—using AI agents](https://www.anthropic.com/engineering/writing-tools-for-agents) (source: references)

## Overall Verification

**FAIL** (60/100): Fields: 2 supported, 2 needing review, 1 unsupported/quotation-not-found; verification status: FAIL; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_038_evidence.json](Question_output/Question_031_045/Question_038/Question_038_evidence.json)
- [Question_038_takeaways.md](Question_output/Question_031_045/Question_038/Question_038_takeaways.md)
- [Question_038_evidence.md](Question_output/Question_031_045/Question_038/Question_038_evidence.md)

# Question 39

## Situation

A Claude learning platform categorizes learner questions and drafts tailored explanations, but teachers need to inspect the classification before drafting.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Use separate Claude calls for categorization and explanation, giving each stage focused instructions, a defined output contract, and its own acceptance checks, with the classification inspected before drafting.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- input and output contracts
- acceptance checks
- latency

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- prompt chaining

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use separate Claude calls for categorization and explanation, giving each stage focused instructions, a defined output contract, and its own acceptance checks. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Anthropic Engineering: Building effective agents – Workflow: Prompt chaining](https://www.anthropic.com/engineering/building-effective-agents#workflow-prompt-chaining) (source: references)
- [Claude Platform documentation: Prompting best practices – Chain complex prompts](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#chain-complex-prompts) (source: references)
- [Claude Platform documentation: Define success criteria and build evaluations – Build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#build-evaluations) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 3 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_039_evidence.json](Question_output/Question_031_045/Question_039/Question_039_evidence.json)
- [Question_039_takeaways.md](Question_output/Question_031_045/Question_039/Question_039_takeaways.md)
- [Question_039_evidence.md](Question_output/Question_031_045/Question_039/Question_039_evidence.md)

# Question 40

## Situation

A product-description prompt fails on conflicting or missing attributes, while twelve hand-written test cases are too few to assess revisions and expanding them by hand would take weeks.

Verification: **SUPPORTED** (95/100)

## Solution

Have Claude generate many edge cases from the twelve seed examples, including conflicting and missing attributes, review their expected outputs, and grade revisions with code.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- edge cases
- test cases
- expected outputs
- automated checks

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- prompt revision
- generate more test cases from a baseline set
- automated grading

Verification: **SUPPORTED** (90/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use more test cases with automated checks to assess prompt revisions. | `ANTHROPIC_RECOMMENDATION` |
| Use Claude to generate more test cases from a baseline set. | `ANTHROPIC_RECOMMENDATION` |
| Seed generation with the twelve examples and request conflicting and missing attributes. | `PRACTICAL_GUIDANCE` |
| Review the expected outputs to keep the test set trustworthy. | `PRACTICAL_GUIDANCE` |
| Compare each prompt revision on the same larger test set using automated grading. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Define success criteria and build evaluations – Eval design principles](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#eval-design-principles) (source: references)
- [Claude Platform documentation: Define success criteria and build evaluations – Example evals](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#example-evals) (source: references)
- [Anthropic Engineering: Demystifying evals for AI agents – Collect tasks for the initial eval dataset](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#collect-tasks-for-the-initial-eval-dataset) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (90/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_040_evidence.json](Question_output/Question_031_045/Question_040/Question_040_evidence.json)
- [Question_040_takeaways.md](Question_output/Question_031_045/Question_040/Question_040_takeaways.md)
- [Question_040_evidence.md](Question_output/Question_031_045/Question_040/Question_040_evidence.md)

# Question 41

## Situation

A Claude publishing application's token bill is growing faster than its traffic, but aggregate usage logging prevents engineers from identifying which feature is driving the increase.

Verification: **SUPPORTED** (100/100)

## Solution

Record token usage by feature so engineers can identify the main cost drivers and evaluate targeted changes using actual workload evidence.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- cache read and write tokens
- API key

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- None

Verification: **NEEDS_HUMAN_REVIEW** (0/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Record token usage by feature so engineers can identify the main cost drivers and evaluate targeted changes using actual workload evidence. | `PRACTICAL_GUIDANCE` |
| Give each feature its own API key to make attribution available at the organization level. | `PRACTICAL_GUIDANCE` |
| Test targeted changes for their effect on quality, latency, and cost. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Usage and Cost API – Filter usage by API keys and workspaces](https://platform.claude.com/docs/en/build-with-claude/usage-cost-api#filter-usage-by-api-keys-and-workspaces) (source: references)
- [Claude Platform documentation: Usage and Cost API – Usage API](https://platform.claude.com/docs/en/build-with-claude/usage-cost-api#usage-api) (source: references)
- [Claude Platform documentation: Prompt caching – Tracking cache performance](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#tracking-cache-performance) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (0/100): Fields: 3 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_041_evidence.json](Question_output/Question_031_045/Question_041/Question_041_evidence.json)
- [Question_041_takeaways.md](Question_output/Question_031_045/Question_041/Question_041_takeaways.md)
- [Question_041_evidence.md](Question_output/Question_031_045/Question_041/Question_041_evidence.md)

# Question 42

## Situation

A support assistant must assign each incoming ticket one of six routing labels, while the service must continue accepting tickets if a cloud region fails.

Verification: **SUPPORTED** (100/100)

## Solution

Treat ticket labeling as a functional requirement with label-accuracy acceptance tests, and regional failover as an infrastructure availability requirement verified with uptime and failover tests.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- functional requirement
- acceptance tests
- accuracy
- infrastructure availability requirement
- uptime
- failover tests

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- prompt evaluations

Verification: **UNSUPPORTED** (35/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Treat ticket labeling as a functional requirement with label-accuracy acceptance tests, and regional failover as an infrastructure availability requirement verified with uptime and failover tests. | `PRACTICAL_GUIDANCE` |
| Check whether representative tickets receive the expected labels against a measurable target, such as accuracy on a labeled ticket set. | `PRACTICAL_GUIDANCE` |
| Keep task-specific metrics such as accuracy separate from operational metrics such as uptime so each team has a requirement it can own and a test it can run. | `DOCUMENTATION_GUIDANCE_AND_ANTHROPIC_RECOMMENDATION` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Define success criteria and build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests) (source: explanation)
- [Claude Platform documentation: Define success criteria and build evaluations – Define your success criteria](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#define-your-success-criteria) (source: references)
- [Claude Platform documentation: Define success criteria and build evaluations – Common success criteria](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#common-success-criteria) (source: references)
- [Claude Platform documentation: Claude on Vertex AI – Global, multi-region, and regional endpoints](https://platform.claude.com/docs/en/build-with-claude/claude-on-vertex-ai#global-multi-region-and-regional-endpoints) (source: references)

## Overall Verification

**FAIL** (35/100): Fields: 3 supported, 1 needing review, 1 unsupported/quotation-not-found; verification status: FAIL; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_042_evidence.json](Question_output/Question_031_045/Question_042/Question_042_evidence.json)
- [Question_042_takeaways.md](Question_output/Question_031_045/Question_042/Question_042_takeaways.md)
- [Question_042_evidence.md](Question_output/Question_031_045/Question_042/Question_042_evidence.md)

# Question 43

## Situation

A report-writing assistant has a vague speed requirement, while reports take about thirty seconds to generate and users abandon the page if nothing appears within two seconds.

Verification: **SUPPORTED** (100/100)

## Solution

Set a time-to-first-token target of under two seconds using streaming responses so that text appears while the rest of the report is still generating, and a separate target for total completion time at a stated percentile, measuring both in production.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- total completion time
- percentile

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- streaming responses

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Set a time-to-first-token target of under two seconds, met by streaming responses so that text appears while the rest of the report is still generating. | `PRACTICAL_GUIDANCE` |
| Set a separate target for total completion time at a stated percentile, measured in production alongside the time-to-first-token target. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Reduce latency – How to measure latency](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-latency#how-to-measure-latency) (source: references)
- [Claude Platform documentation: Reduce latency – Stream responses](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-latency#3-leverage-streaming) (source: references)
- [Claude Platform documentation: Define success criteria and build evaluations – Define your success criteria](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#define-your-success-criteria) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_043_evidence.json](Question_output/Question_031_045/Question_043/Question_043_evidence.json)
- [Question_043_takeaways.md](Question_output/Question_031_045/Question_043/Question_043_takeaways.md)
- [Question_043_evidence.md](Question_output/Question_031_045/Question_043/Question_043_evidence.md)

# Question 44

## Situation

A form-processing app draws consistently shifted and scaled boxes on original 1920×1080 screenshots using Claude’s input-field coordinates.

Verification: **SUPPORTED** (100/100)

## Solution

Claude returns absolute pixel coordinates relative to the resized image it sees, so pre-resize the screenshot to the size Claude will use or rescale the returned coordinates to the original dimensions.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- absolute pixel coordinates
- resizing
- aspect-preserving size
- pads the image
- rescale the returned coordinates

Verification: **SUPPORTED** (90/100)

## Agentic Engineering Concepts

- None

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Pre-resize the image to the size Claude will use, or rescale the returned coordinates back to the original dimensions. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Vision coordinates – How Claude resizes and pads images](https://platform.claude.com/docs/en/build-with-claude/vision-coordinates#how-claude-resizes-and-pads-images) (source: references)
- [Claude Platform documentation: Vision coordinates – Resize your image before uploading](https://platform.claude.com/docs/en/build-with-claude/vision-coordinates#resize-your-image-before-uploading) (source: references)
- [Claude Platform documentation: Vision coordinates – Rescale coordinates when you cannot pre-resize](https://platform.claude.com/docs/en/build-with-claude/vision-coordinates#rescale-coordinates-when-you-cannot-pre-resize) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (90/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_044_evidence.json](Question_output/Question_031_045/Question_044/Question_044_evidence.json)
- [Question_044_takeaways.md](Question_output/Question_031_045/Question_044/Question_044_takeaways.md)
- [Question_044_evidence.md](Question_output/Question_031_045/Question_044/Question_044_evidence.md)

# Question 45

## Situation

A finance analyst suspects a billing error because billed output tokens are several times larger than the visible thinking and answer text combined.

Verification: **SUPPORTED** (100/100)

## Solution

Summarized thinking shows only a summary of Claude's reasoning, but billing covers all of the thinking tokens that Claude generated.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- Summarized thinking
- raw chain of thought

Verification: **SUPPORTED** (95/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use the usage figures in each response for accurate cost tracking. | `PRACTICAL_GUIDANCE` |
| Reconcile the invoice by comparing it with the output token counts in each response's usage field. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Building with thinking – Summarized thinking](https://platform.claude.com/docs/en/build-with-claude/thinking#summarized-thinking) (source: references)
- [Claude Platform documentation: Building with thinking – Controlling thinking display](https://platform.claude.com/docs/en/build-with-claude/thinking#controlling-thinking-display) (source: references)
- [Claude Platform documentation: Prompt caching – Tracking cache performance](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#tracking-cache-performance) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (95/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_045_evidence.json](Question_output/Question_031_045/Question_045/Question_045_evidence.json)
- [Question_045_takeaways.md](Question_output/Question_031_045/Question_045/Question_045_takeaways.md)
- [Question_045_evidence.md](Question_output/Question_031_045/Question_045/Question_045_evidence.md)

# Question 46

## Situation

A public writing assistant with forum posting tools faces users who deliberately craft messages to make it produce harmful posts.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Pre-screen each user message before it reaches the main conversation with a lightweight model such as Haiku, constrained by structured outputs to a simple verdict, and treat any refusal as harmful.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- structured outputs

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- jailbreak attempts
- harmlessness screen
- safety classifiers
- forum tools

Verification: **NEEDS_HUMAN_REVIEW** (80/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| For deliberate jailbreak attempts, use a harmlessness screen that pre-screens user input with a lightweight model such as Claude Haiku before it reaches the main conversation. | `ANTHROPIC_RECOMMENDATION` |
| Constrain the screen with structured outputs to a simple classification that code can act on. | `PRACTICAL_GUIDANCE` |
| Treat a screening refusal as a harmful verdict. | `DOCUMENTATION_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Mitigate jailbreaks and prompt injections – Jailbreaks and direct prompt injection](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks#jailbreaks-and-direct-prompt-injection) (source: references)
- [Claude Platform documentation: Mitigate jailbreaks and prompt injections – Continuous monitoring](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks#continuous-monitoring) (source: references)
- [Claude Platform documentation: Mitigate jailbreaks and prompt injections – Advanced: Chain safeguards](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks#advanced-chain-safeguards) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (80/100): Fields: 2 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_046_evidence.json](Question_output/Question_046_053/Question_046/Question_046_evidence.json)
- [Question_046_takeaways.md](Question_output/Question_046_053/Question_046/Question_046_takeaways.md)
- [Question_046_evidence.md](Question_output/Question_046_053/Question_046/Question_046_evidence.md)

# Question 47

## Situation

A development organization needs consistent code-review guidance across Claude Code and an API-based review bot, plus live issue-tracker access for multiple Claude applications.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Package the review procedure as a Skill and install it on each surface because custom Skills do not sync between Claude Code and the API on their own, and expose the issue tracker's read and update operations through one MCP server that each Claude application connects to for live data.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- read and update operations
- defined inputs
- contract

Verification: **SUPPORTED** (90/100)

## Agentic Engineering Concepts

- Skills
- custom Skills
- MCP server
- tools
- Access control

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Package the review procedure as a Skill and install it on each surface that needs it, as custom Skills do not sync between Claude Code and the API on their own | `PRACTICAL_GUIDANCE` |
| Expose the issue tracker's read and update operations through one MCP server that each Claude application connects to for live data | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Agent Skills – Cross-surface availability](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview#cross-surface-availability) (source: references)
- [Claude Platform documentation: Agent Skills – How Skills work](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview#how-skills-work) (source: references)
- [Model Context Protocol: Understanding MCP servers – Core server features](https://modelcontextprotocol.io/docs/learn/server-concepts#core-server-features) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 3 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_047_evidence.json](Question_output/Question_046_053/Question_047/Question_047_evidence.json)
- [Question_047_takeaways.md](Question_output/Question_046_053/Question_047/Question_047_takeaways.md)
- [Question_047_evidence.md](Question_output/Question_046_053/Question_047/Question_047_evidence.md)

# Question 48

## Situation

A consulting team needs consistent coding standards across nine repositories while keeping project-specific build commands and architecture notes, but duplicated standards have drifted apart.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Put common coding standards in a shared CLAUDE.md scope that reaches all nine repositories, or use @path imports from each project file, while keeping each repository’s build commands and architecture notes in its local CLAUDE.md.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## CS Concepts

- None

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- CLAUDE.md
- scopes
- @path imports

Verification: **SUPPORTED** (95/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Put common coding standards in a shared CLAUDE.md scope that reaches all nine repositories, and keep each project's build commands and architecture notes in its own local CLAUDE.md file. | `DOCUMENTATION_BASED_PRACTICE` |
| Alternatively, use @path imports from each project file to pull shared standards from a common location. | `DOCUMENTATION_BASED_PRACTICE` |
| Review the combined instructions for conflicts. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: How Claude remembers your project – Choose where to put CLAUDE.md files](https://code.claude.com/docs/en/memory#choose-where-to-put-claude-md-files) (source: references)
- [Claude Code documentation: How Claude remembers your project – Import additional files](https://code.claude.com/docs/en/memory#import-additional-files) (source: references)
- [Claude Code documentation: How Claude remembers your project – Manage CLAUDE.md for large teams](https://code.claude.com/docs/en/memory#manage-claude-md-for-large-teams) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 3 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_048_evidence.json](Question_output/Question_046_053/Question_048/Question_048_evidence.json)
- [Question_048_takeaways.md](Question_output/Question_046_053/Question_048/Question_048_takeaways.md)
- [Question_048_evidence.md](Question_output/Question_046_053/Question_048/Question_048_evidence.md)

# Question 49

## Situation

A logistics team needs to classify millions of short shipment-status messages daily under tight latency and budget constraints.

Verification: **SUPPORTED** (100/100)

## Solution

Start efficiency-first with a fast, low-cost model such as Haiku, test it against an evaluation set built from the use case, and upgrade only for a measured gap.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- classifier
- latency
- evaluation set

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- efficiency-first approach

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| For high-volume, straightforward tasks with tight latency requirements and cost sensitivity, begin with a fast, cost-effective model such as Claude Haiku 5.5, test the use case thoroughly, and upgrade only for specific capability gaps. | `ANTHROPIC_RECOMMENDATION` |
| Build a good evaluation set from actual prompts and data when deciding whether to change models. | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Choosing the right model – Option 1: Start efficiency-first](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model#option-1-start-efficiency-first) (source: references)
- [Claude Platform documentation: Choosing the right model – Decide whether to upgrade or change models](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model#decide-whether-to-upgrade-or-change-models) (source: references)
- [Claude Platform documentation: Choosing the right model – Establish key criteria](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model#establish-key-criteria) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (100/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_049_evidence.json](Question_output/Question_046_053/Question_049/Question_049_evidence.json)
- [Question_049_takeaways.md](Question_output/Question_046_053/Question_049/Question_049_takeaways.md)
- [Question_049_evidence.md](Question_output/Question_046_053/Question_049/Question_049_evidence.md)

# Question 50

## Situation

A research agent ignores a key instruction in about one run in five, and the team cannot tell exactly what text Claude receives on each request.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Inspect the exact prompts, tool definitions, and history the framework sends to Claude through tracing or debug logs, and simplify any abstraction layer that hides them.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- debug logs
- abstraction layer
- API

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- prompting
- tool parsing
- memory
- prompts
- tool definitions
- history
- tool results

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Inspect the exact prompts, tool definitions, and history the framework sends to Claude through tracing or debug logs, and simplify any abstraction layer that hides them. | `PRACTICAL_GUIDANCE` |
| Understand the underlying code and start with the API directly where possible. | `ANTHROPIC_RECOMMENDATION` |
| Once the real requests are visible, test a fix and confirm the instruction arrives intact. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Anthropic Engineering: Building effective agents – When and how to use frameworks](https://www.anthropic.com/engineering/building-effective-agents#when-and-how-to-use-frameworks) (source: references)
- [Anthropic Engineering: Building effective agents – Summary](https://www.anthropic.com/engineering/building-effective-agents#summary) (source: references)
- [Claude Platform documentation: Errors – Request ID](https://platform.claude.com/docs/en/api/errors#request-id) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 2 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_050_evidence.json](Question_output/Question_046_053/Question_050/Question_050_evidence.json)
- [Question_050_takeaways.md](Question_output/Question_046_053/Question_050/Question_050_takeaways.md)
- [Question_050_evidence.md](Question_output/Question_046_053/Question_050/Question_050_evidence.md)

# Question 51

## Situation

An engineering company must run its code-migration agent in its existing Kubernetes cluster with operations owning the runtime, while users need to resume interrupted migrations the next day.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Host the Claude Agent SDK in the company's Kubernetes cluster, with operations owning the runtime and one subprocess per session in its own container, and mirror transcripts to durable storage with a SessionStore adapter so migrations can be resumed by session ID the next day, even on a different pod.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- Kubernetes cluster
- private package mirrors
- custom observability sidecars
- internal identity controls
- subprocess
- container
- local disk
- durable storage
- restart or rescheduling

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- Claude Agent SDK
- transcripts
- SessionStore adapter
- resumed by session ID

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Host the Claude Agent SDK in the company's cluster, one subprocess per session in its own container. | `PRACTICAL_GUIDANCE` |
| Mirror transcripts to durable storage with a SessionStore adapter for resume. | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Hosting the Agent SDK – The subprocess model](https://code.claude.com/docs/en/agent-sdk/hosting#the-subprocess-model) (source: references)
- [Claude Code documentation: Hosting the Agent SDK – Session and state persistence](https://code.claude.com/docs/en/agent-sdk/hosting#session-and-state-persistence) (source: references)
- [Claude Code documentation: Persist sessions to external storage – Resume from the store](https://code.claude.com/docs/en/agent-sdk/session-storage#resume-from-the-store) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 3 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_051_evidence.json](Question_output/Question_046_053/Question_051/Question_051_evidence.json)
- [Question_051_takeaways.md](Question_output/Question_046_053/Question_051/Question_051_takeaways.md)
- [Question_051_evidence.md](Question_output/Question_046_053/Question_051/Question_051_evidence.md)

# Question 52

## Situation

Finance analysts who do not write code need Claude to read, compare, and summarize files in a shared folder on their laptops, using their existing app without a budget to build or host an application.

Verification: **SUPPORTED** (98/100)

## Solution

Configure the filesystem MCP server in Claude Desktop's config file, limit it to the shared folder, and have analysts work in the existing app and approve each action, with no application to build or host.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- JSON file

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- filesystem MCP server
- approve each action

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Configure the filesystem MCP server in Claude Desktop's config file, pointed at the folder, so analysts work in the app and approve each action. | `PRACTICAL_GUIDANCE` |
| Limit the server to the specific shared folder, keeping other files out of reach. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Model Context Protocol: Connect to local MCP servers – Installing the Filesystem Server](https://modelcontextprotocol.io/docs/develop/connect-local-servers#installing-the-filesystem-server) (source: references)
- [Model Context Protocol: Connect to local MCP servers – How Approval Works](https://modelcontextprotocol.io/docs/develop/connect-local-servers#how-approval-works) (source: references)
- [Claude Platform documentation: MCP connector – Limitations](https://platform.claude.com/docs/en/agents-and-tools/mcp-connector#limitations) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_052_evidence.json](Question_output/Question_046_053/Question_052/Question_052_evidence.json)
- [Question_052_takeaways.md](Question_output/Question_046_053/Question_052/Question_052_takeaways.md)
- [Question_052_evidence.md](Question_output/Question_046_053/Question_052/Question_052_evidence.md)

# Question 53

## Situation

A team needs an API-design checklist during endpoint development and a dependency audit of hundreds of files that returns a short report without filling the main conversation.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Package the API-design checklist as a Skill that loads into the current conversation when endpoint work makes it relevant, and run the dependency audit as a subagent with its own context window so only its summary report returns to the main conversation.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- Skills
- subagents
- context window
- main conversation
- summary report
- Skill's description

Verification: **SUPPORTED** (90/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Package the API-design checklist as a Skill so it loads into the current conversation when endpoint work makes it relevant. | `PRACTICAL_GUIDANCE` |
| Run the dependency audit as a subagent with its own context window so only its summary report returns to the main conversation. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Extend Claude Code – Compare similar features](https://code.claude.com/docs/en/features-overview#compare-similar-features) (source: references)
- [Claude Code documentation: Extend Claude Code – Understand how features load](https://code.claude.com/docs/en/features-overview#understand-how-features-load) (source: references)
- [Claude Code documentation: Extend Claude Code – Context cost by feature](https://code.claude.com/docs/en/features-overview#context-cost-by-feature) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_053_evidence.json](Question_output/Question_046_053/Question_053/Question_053_evidence.json)
- [Question_053_takeaways.md](Question_output/Question_046_053/Question_053/Question_053_takeaways.md)
- [Question_053_evidence.md](Question_output/Question_046_053/Question_053/Question_053_evidence.md)

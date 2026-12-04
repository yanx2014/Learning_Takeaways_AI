# Full complete takeaways — Full_Practice_Exam_3

# Question 1

## Situation

A shared conversation causes earlier client details to appear in another client's summary after the accountant switches accounts.

Verification: **SUPPORTED** (100/100)

## Solution

Give each client account its own conversation history, start a fresh message list when the accountant switches clients, and reload that client's saved history if they return to it.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- conversation history
- context

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- None

Verification: **NEEDS_HUMAN_REVIEW** (0/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Give each client account its own conversation history. | `DOCUMENTATION_BASED_PRACTICE` |
| Start a fresh message list when the accountant switches clients. | `DOCUMENTATION_BASED_PRACTICE` |
| Reload that client's saved history if they return to it. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Using the Messages API – Multiple conversational turns](https://platform.claude.com/docs/en/build-with-claude/working-with-messages#multiple-conversational-turns) (source: references)
- [Claude Platform documentation: Context windows – How the context window works](https://platform.claude.com/docs/en/build-with-claude/context-windows#how-the-context-window-works) (source: references)
- [Claude Platform documentation: Compaction – Choose how to compact](<https://platform.claude.com/docs/en/build-with-claude/compaction#choose-how-to-compact>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (0/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_001_evidence.json](Question_output/Question_001_015/Question_001/Question_001_evidence.json)
- [Question_001_takeaways.md](Question_output/Question_001_015/Question_001/Question_001_takeaways.md)
- [Question_001_evidence.md](Question_output/Question_001_015/Question_001/Question_001_evidence.md)

# Question 2

## Situation

A courier availability service times out several times a day, causing the scheduling assistant to sometimes incorrectly say no delivery is possible.

Verification: **SUPPORTED** (100/100)

## Solution

Define an explicit input schema, describe when Claude should call the tool, and return meaningful error results when the availability service fails.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- input schema
- timeout

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- custom tool
- tool descriptions
- tool_result
- is_error

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Define an explicit input schema, describe when Claude should call the tool, and return meaningful error results when the availability service fails. | `PRACTICAL_GUIDANCE` |
| Return a tool_result with is_error set to true and a clear message when the lookup fails. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Handle tool calls – Handling errors with is_error](https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls#handling-errors-with-is-error) (source: references)
- [Claude Platform documentation: Define tools – Best practices for tool definitions](https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools#best-practices-for-tool-definitions) (source: references)
- [Anthropic Engineering: Writing effective tools for AI agents—using AI agents – Returning meaningful context from your tools](https://www.anthropic.com/engineering/writing-tools-for-agents#returning-meaningful-context-from-your-tools) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_002_evidence.json](Question_output/Question_001_015/Question_002/Question_002_evidence.json)
- [Question_002_takeaways.md](Question_output/Question_001_015/Question_002/Question_002_takeaways.md)
- [Question_002_evidence.md](Question_output/Question_001_015/Question_002/Question_002_evidence.md)

# Question 3

## Situation

A support agent on Claude Sonnet handles routine tickets but some escalations require multi-step reasoning about conflicting policies.

Verification: **SUPPORTED** (100/100)

## Solution

Add the advisor tool with a higher-tier model so the Sonnet executor can consult it during hard escalations, then compare cost and escalation quality on the team's own evaluation set.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- advisor tool
- executor model
- higher-tier advisor
- tool calls
- multi-step reasoning

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Add a higher-tier advisor for a team already using Sonnet on complex work. | `ANTHROPIC_RECOMMENDATION` |
| Measure cost and escalation quality on the team's own evaluation set before rollout. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Advisor tool – When to use it](https://platform.claude.com/docs/en/agents-and-tools/tool-use/advisor-tool#when-to-use-it) (source: references)
- [Claude Platform documentation: Advisor tool – How it works](https://platform.claude.com/docs/en/agents-and-tools/tool-use/advisor-tool#how-it-works) (source: references)
- [Claude Platform documentation: Choosing the right model – Combine models](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model#combine-models) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_003_evidence.json](Question_output/Question_001_015/Question_003/Question_003_evidence.json)
- [Question_003_takeaways.md](Question_output/Question_001_015/Question_003/Question_003_takeaways.md)
- [Question_003_evidence.md](Question_output/Question_001_015/Question_003/Question_003_evidence.md)

# Question 4

## Situation

A travel agent built on the Claude Agent SDK reads untrusted hotel web pages and can change bookings through an internal API that needs an API key, while a page could hide text telling the agent to send stored credentials or traveler details to an outside address.

Verification: **SUPPORTED** (100/100)

## Solution

Route the agent's outbound requests through a proxy outside its security boundary that injects the API key, so the credential stays out of the agent's context, and have the proxy enforce an allowlist of permitted endpoints and log each request, so that data cannot be sent to destinations outside the approved list for the agent.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- internal API
- API key
- proxy
- allowlist of permitted endpoints
- audit trail

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- Claude Agent SDK
- untrusted content
- security boundary
- agent's context
- prompt-level defenses

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Route the agent's outbound requests through a proxy outside its security boundary that injects the API key, so the credential stays out of the agent's context | `ANTHROPIC_RECOMMENDATION` |
| Have the proxy enforce an allowlist of permitted endpoints and log each request, so that data cannot be sent to destinations outside the approved list for the agent | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Securely deploying AI agents – The proxy pattern](https://code.claude.com/docs/en/agent-sdk/secure-deployment#the-proxy-pattern) (source: references)
- [Claude Code documentation: Securely deploying AI agents – Security boundaries](https://code.claude.com/docs/en/agent-sdk/secure-deployment#security-boundaries) (source: references)
- [Claude Platform documentation: Mitigate jailbreaks and prompt injections – Indirect prompt injection](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks#indirect-prompt-injection) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (100/100): Fields: 6 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_004_evidence.json](Question_output/Question_001_015/Question_004/Question_004_evidence.json)
- [Question_004_takeaways.md](Question_output/Question_001_015/Question_004/Question_004_takeaways.md)
- [Question_004_evidence.md](Question_output/Question_001_015/Question_004/Question_004_evidence.md)

# Question 5

## Situation

A shared Claude API key across development, test, and production would prevent separate access and revocation boundaries.

Verification: **SUPPORTED** (100/100)

## Solution

Issue separate environment credentials and restrict workspace and secret access per environment so a leaked test credential cannot access production and its revocation leaves production workloads unaffected.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- credentials
- API keys
- secrets manager
- access controls

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- Workspaces

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use separate API keys for different purposes and environments. | `ANTHROPIC_RECOMMENDATION` |
| Restrict workspace and secret access per environment. | `PRACTICAL_GUIDANCE` |
| Let each workload read only its own credential. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Help Center: API Key Best Practices – Use separate keys for different purposes](https://support.claude.com/en/articles/9767949-api-key-best-practices-keeping-your-keys-safe-and-secure#h_84bf246403) (source: references)
- [Claude Platform documentation: Workspaces – How workspaces work](https://platform.claude.com/docs/en/manage-claude/workspaces#how-workspaces-work) (source: references)
- [Claude Platform documentation: Workspaces – Workspace roles and permissions](https://platform.claude.com/docs/en/manage-claude/workspaces#workspace-roles-and-permissions) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_005_evidence.json](Question_output/Question_001_015/Question_005/Question_005_evidence.json)
- [Question_005_takeaways.md](Question_output/Question_001_015/Question_005/Question_005_takeaways.md)
- [Question_005_evidence.md](Question_output/Question_001_015/Question_005/Question_005_evidence.md)

# Question 6

## Situation

An event organizer's Claude assistant handles ordinary attendee inquiries reliably but struggles with increasingly common accessibility requests.

Verification: **SUPPORTED** (100/100)

## Solution

Refine the prompt for accessibility inquiries, evaluate the revised behavior across relevant categories, and continue iterating on the results.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- regression

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- capability evals
- regression evals

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use the evaluation evidence to refine the instructions for accessibility inquiries. | `PRACTICAL_GUIDANCE` |
| Use an accessibility set to measure the gain and an ordinary-attendee set to catch any regression. | `PRACTICAL_GUIDANCE` |
| Continue iterating based on the measured results. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Anthropic Engineering: Demystifying evals for AI agents – Capability vs. regression evals](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#capability-vs-regression-evals) (source: references)
- [Claude Platform documentation: Define success criteria and build evaluations – Build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#build-evaluations) (source: references)
- [Claude Platform documentation: Define success criteria and build evaluations – Eval design principles](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#eval-design-principles) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_006_evidence.json](Question_output/Question_001_015/Question_006/Question_006_evidence.json)
- [Question_006_takeaways.md](Question_output/Question_001_015/Question_006/Question_006_takeaways.md)
- [Question_006_evidence.md](Question_output/Question_001_015/Question_006/Question_006_evidence.md)

# Question 7

## Situation

A Claude Agent SDK release-coordination run scanning 60 microservices for dependency risks spawned dozens of subagents, including nested subagents, and cost several times the expected amount.

Verification: **SUPPORTED** (100/100)

## Solution

Set the subagent concurrency and depth limits through the env option, and set a spend cap for the whole query that also counts the subagents' costs, preserving parallel scans up to the concurrency limit.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- dependency risks
- environment variables

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- Claude Agent SDK
- subagents
- spend limit
- nesting depth
- concurrent subagents
- total spend
- concurrency limit
- query option
- API requests
- env option

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Set the subagent concurrency and depth limits through the env option. | `PRACTICAL_GUIDANCE` |
| Set a spend cap for the whole query that also counts the subagents' costs. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Subagents in the SDK – Cap subagent depth, concurrency, and spend](https://code.claude.com/docs/en/agent-sdk/subagents#cap-subagent-depth-concurrency-and-spend) (source: references)
- [Claude Code documentation: How the agent loop works – Turns and budget](https://code.claude.com/docs/en/agent-sdk/agent-loop#turns-and-budget) (source: references)
- [Claude Code documentation: Subagents in the SDK – Benefits of using subagents](https://code.claude.com/docs/en/agent-sdk/subagents#benefits-of-using-subagents) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (90/100): Fields: 6 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_007_evidence.json](Question_output/Question_001_015/Question_007/Question_007_evidence.json)
- [Question_007_takeaways.md](Question_output/Question_001_015/Question_007/Question_007_takeaways.md)
- [Question_007_evidence.md](Question_output/Question_001_015/Question_007/Question_007_evidence.md)

# Question 8

## Situation

A compliance service cannot send an entire 850-page policy manual with each customer case, and the pages that get through incur high token costs.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Split the manual into chapters, upload each chapter once through the Files API, and send only the chapters relevant to each case, staying within the per-request page limit.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- request payloads

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- None

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Split the manual into chapters, upload each chapter once through the Files API, and send only the chapters relevant to each case, staying within the per-request page limit. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: PDF support – Check PDF requirements](https://platform.claude.com/docs/en/build-with-claude/pdf-support#check-pdf-requirements) (source: references)
- [Claude Platform documentation: PDF support – Estimate your costs](https://platform.claude.com/docs/en/build-with-claude/pdf-support#estimate-your-costs) (source: references)
- [Claude Platform documentation: Files API – How the Files API works](https://platform.claude.com/docs/en/build-with-claude/files#how-the-files-api-works) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_008_evidence.json](Question_output/Question_001_015/Question_008/Question_008_evidence.json)
- [Question_008_takeaways.md](Question_output/Question_001_015/Question_008/Question_008_takeaways.md)
- [Question_008_evidence.md](Question_output/Question_001_015/Question_008/Question_008_evidence.md)

# Question 9

## Situation

A Python analytics job treats null and absent response fields alike because it only checks whether their values are None.

Verification: **SUPPORTED** (100/100)

## Solution

When a value is None, check whether its field name is in the response model's model_fields_set: present means the field was null, and absent means it was missing.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- Python
- Pydantic models
- optional field

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- response models

Verification: **NEEDS_HUMAN_REVIEW** (75/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| When a value is None, check whether the field name is in the response's model_fields_set to distinguish null from missing. | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Python SDK – Handling null vs missing fields](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/python#handling-null-vs-missing-fields) (source: references)
- [Claude Platform documentation: Python SDK – Response models](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/python#response-models) (source: references)
- [Claude Platform documentation: Python SDK – Type system](<https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/python#type-system>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (75/100): Fields: 3 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_009_evidence.json](Question_output/Question_001_015/Question_009/Question_009_evidence.json)
- [Question_009_takeaways.md](Question_output/Question_001_015/Question_009/Question_009_takeaways.md)
- [Question_009_evidence.md](Question_output/Question_001_015/Question_009/Question_009_evidence.md)

# Question 10

## Situation

Repeated Claude calls with identical request content, generation parameters, and a pinned model ID can quote or paraphrase the same maintenance-handbook paragraph.

Verification: **SUPPORTED** (100/100)

## Solution

Explain that Claude generates output tokens probabilistically, so wording variation alone does not establish a request-construction defect, and if exact quotations are required, specify that requirement in the prompt and evaluate it explicitly.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- output tokens
- probability distribution

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- request construction
- variation between runs
- trials
- prompt

Verification: **NEEDS_HUMAN_REVIEW** (82/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Specify an exact-quotation requirement in the prompt when exact quotations are needed. | `PRACTICAL_GUIDANCE` |
| Evaluate the exact-quotation requirement explicitly. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Anthropic Engineering: Demystifying evals for AI agents – How to think about non-determinism in evaluations for agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#how-to-think-about-non-determinism-in-evaluations-for-agents) (source: references)
- [Claude Platform documentation: Prompting best practices – Be clear and direct](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#be-clear-and-direct) (source: references)
- [Claude Platform documentation: Model deprecations – API parameter deprecations](<https://platform.claude.com/docs/en/about-claude/model-deprecations#api-parameter-deprecations>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (82/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_010_evidence.json](Question_output/Question_001_015/Question_010/Question_010_evidence.json)
- [Question_010_takeaways.md](Question_output/Question_001_015/Question_010/Question_010_takeaways.md)
- [Question_010_evidence.md](Question_output/Question_001_015/Question_010/Question_010_evidence.md)

# Question 11

## Situation

A museum's cataloging service experiences 429 errors during weekend import bursts, and immediate retries also fail.

Verification: **SUPPORTED** (100/100)

## Solution

Identify the applicable request and token limits, regulate peak traffic within those limits, and apply exponential backoff that honors retry-after when throttling occurs.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## CS Concepts

- requests per minute
- input tokens per minute
- output tokens per minute
- concurrency
- acceleration limits
- exponential backoff
- retry-after

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- None

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Identify the request and token limits that apply. | `DOCUMENTATION_BASED_PRACTICE` |
| Regulate peak traffic within those limits. | `DOCUMENTATION_BASED_PRACTICE` |
| Apply exponential backoff that honors retry-after when throttling occurs. | `DOCUMENTATION_BASED_PRACTICE` |
| Check configured limits. | `PRACTICAL_GUIDANCE` |
| Control concurrency during imports. | `PRACTICAL_GUIDANCE` |
| Ramp traffic up gradually. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Rate limits – Rate limits](https://platform.claude.com/docs/en/api/rate-limits#rate-limits) (source: references)
- [Claude Platform documentation: Rate limits – About rate limits](https://platform.claude.com/docs/en/api/rate-limits#about-rate-limits) (source: references)
- [Claude Platform documentation: Rate limits – Response headers](https://platform.claude.com/docs/en/api/rate-limits#response-headers) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_011_evidence.json](Question_output/Question_001_015/Question_011/Question_011_evidence.json)
- [Question_011_takeaways.md](Question_output/Question_001_015/Question_011/Question_011_takeaways.md)
- [Question_011_evidence.md](Question_output/Question_001_015/Question_011/Question_011_evidence.md)

# Question 12

## Situation

Some reports end abruptly while the response handler treats every non-error response as finished.

Verification: **SUPPORTED** (100/100)

## Solution

Check stop_reason for model_context_window_exceeded and max_tokens, treat both as incomplete, and reduce or split the document when input plus output approaches the context window.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- max_tokens
- stop_reason
- truncation

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- context window

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (0/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Check stop_reason for model_context_window_exceeded and max_tokens and treat both as incomplete. | `DOCUMENTATION_BASED_PRACTICE` |
| Reduce or split the document when input approaches the window. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Stop reasons and fallback – model_context_window_exceeded](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons#model-context-window-exceeded) (source: references)
- [Claude Platform documentation: Context windows – Context window overflow behavior](https://platform.claude.com/docs/en/build-with-claude/context-windows#context-window-overflow-behavior) (source: references)
- [Claude Platform documentation: Token counting – How to count message tokens](<https://platform.claude.com/docs/en/build-with-claude/token-counting#how-to-count-message-tokens>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (0/100): Fields: 3 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_012_evidence.json](Question_output/Question_001_015/Question_012/Question_012_evidence.json)
- [Question_012_takeaways.md](Question_output/Question_001_015/Question_012/Question_012_takeaways.md)
- [Question_012_evidence.md](Question_output/Question_001_015/Question_012/Question_012_evidence.md)

# Question 13

## Situation

A healthcare summarization service puts patient diagnoses and medication names in per-request structured-output schema enum values and names uploaded files after each patient.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Use one generic schema with no patient-specific values, send patient details only in message content where PHI protections apply, and give uploaded files non-identifying names.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- JSON schemas
- enum
- const
- pattern
- grammars

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- structured outputs

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use one generic schema with no patient-specific values. | `DOCUMENTATION_GUIDANCE` |
| Send patient details only in message content where PHI protections apply. | `DOCUMENTATION_GUIDANCE` |
| Give uploaded files non-identifying names. | `PRACTICAL_GUIDANCE` |
| Do not include PHI in schema definitions, including enum, const, and pattern values. | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: API and data retention – PHI handling guidelines](https://platform.claude.com/docs/en/manage-claude/api-and-data-retention#phi-handling-guidelines) (source: references)
- [Claude Platform documentation: API and data retention – What HIPAA readiness covers](https://platform.claude.com/docs/en/manage-claude/api-and-data-retention#what-hipaa-readiness-covers) (source: references)
- [Claude Platform documentation: Structured outputs – Grammar compilation and caching](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#grammar-compilation-and-caching) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_013_evidence.json](Question_output/Question_001_015/Question_013/Question_013_evidence.json)
- [Question_013_takeaways.md](Question_output/Question_001_015/Question_013/Question_013_takeaways.md)
- [Question_013_evidence.md](Question_output/Question_001_015/Question_013/Question_013_evidence.md)

# Question 14

## Situation

Overnight batch jobs with unconfirmed owners still depend on an older Claude gateway that is being retired.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Use the gateway logs to inventory the remaining callers and their owners, publish a deprecation date with a migration path, and monitor traffic to the old endpoint until it reaches zero.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- gateway logs
- dependencies
- deprecation date
- system life cycle

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- None

Verification: **NEEDS_HUMAN_REVIEW** (0/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use the gateway logs to inventory the remaining callers and their owners. | `PRACTICAL_GUIDANCE` |
| Publish a deprecation date with a clear migration path. | `PRACTICAL_GUIDANCE` |
| Monitor traffic to the old endpoint until it reaches zero. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Model deprecations – Best practices](https://platform.claude.com/docs/en/about-claude/model-deprecations#best-practices) (source: references)
- [Claude Platform documentation: Model deprecations – Auditing model usage](https://platform.claude.com/docs/en/about-claude/model-deprecations#auditing-model-usage) (source: references)
- [Anthropic Engineering: Demystifying evals for AI agents – Capability vs. regression evals](<https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#capability-vs-regression-evals>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (0/100): Fields: 2 supported, 4 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_014_evidence.json](Question_output/Question_001_015/Question_014/Question_014_evidence.json)
- [Question_014_takeaways.md](Question_output/Question_001_015/Question_014/Question_014_takeaways.md)
- [Question_014_evidence.md](Question_output/Question_001_015/Question_014/Question_014_evidence.md)

# Question 15

## Situation

A travel company's support assistant drifts to English when customers paste English booking confirmations or switch languages mid-chat, despite the app knowing their chosen language.

Verification: **SUPPORTED** (100/100)

## Solution

State the chosen language explicitly in the system prompt, interpolating the customer's selection instead of relying on Claude to infer it.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- inference

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- system prompt
- response language

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| State the target language explicitly in production applications. | `DOCUMENTATION_GUIDANCE_AND_ANTHROPIC_RECOMMENDATION` |
| Interpolate the user's runtime language choice into the system prompt rather than relying on inference from the user's message. | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Multilingual support – Set the response language](https://platform.claude.com/docs/en/build-with-claude/multilingual-support#set-the-response-language) (source: references)
- [Claude Platform documentation: Multilingual support – Best practices](https://platform.claude.com/docs/en/build-with-claude/multilingual-support#best-practices) (source: references)
- [Claude Platform documentation: Multilingual support – Overview](<https://platform.claude.com/docs/en/build-with-claude/multilingual-support#overview>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_015_evidence.json](Question_output/Question_001_015/Question_015/Question_015_evidence.json)
- [Question_015_takeaways.md](Question_output/Question_001_015/Question_015/Question_015_takeaways.md)
- [Question_015_evidence.md](Question_output/Question_001_015/Question_015/Question_015_evidence.md)

# Question 16

## Situation

A team needs shared Claude Code configuration changes to remain traceable, reviewable, and aligned with application releases.

Verification: **SUPPORTED** (100/100)

## Solution

Version shared CLAUDE.md and project settings in .claude/settings.json with application source, and review configuration updates through the same pull request process as code changes.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- source control
- pull requests
- reproducibility

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- CLAUDE.md
- .claude/settings.json
- .claude/settings.local.json
- permission rules
- approved model

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Version shared CLAUDE.md and project settings with application source, and review configuration updates through the same pull request process as code changes. | `DOCUMENTATION_BASED_PRACTICE` |
| Keep personal preferences in .claude/settings.local.json outside the repository. | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Settings files and precedence – Share settings with your team](https://code.claude.com/docs/en/settings#share-settings-with-your-team) (source: references)
- [Claude Code documentation: Settings files and precedence – Keep personal settings out of a repository](https://code.claude.com/docs/en/settings#keep-personal-settings-out-of-a-repository) (source: references)
- [Claude Code documentation: How Claude remembers your project – Set up a project CLAUDE.md](https://code.claude.com/docs/en/memory#set-up-a-project-claude-md) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (90/100): Fields: 6 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_016_evidence.json](Question_output/Question_016_030/Question_016/Question_016_evidence.json)
- [Question_016_takeaways.md](Question_output/Question_016_030/Question_016/Question_016_takeaways.md)
- [Question_016_evidence.md](Question_output/Question_016_030/Question_016/Question_016_evidence.md)

# Question 17

## Situation

A platform team needs every developer's Claude Code sessions in one repository to use its internal deployment MCP server with personal tokens that are neither committed nor shared.

Verification: **SUPPORTED** (100/100)

## Solution

Add the server with project scope in a committed, shared repository-root .mcp.json, and reference each developer's personal token through environment variable expansion such as ${DEPLOY_TOKEN}.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- version control
- environment variable expansion

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- MCP servers
- project scope

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Add the server with project scope so its configuration is stored in a .mcp.json file at the repository root that is committed and shared with the team. | `DOCUMENTATION_BASED_PRACTICE` |
| Reference each developer's token in .mcp.json through environment variable expansion such as ${DEPLOY_TOKEN}, so each person supplies their own value. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Connect Claude Code to tools via MCP – Project scope](https://code.claude.com/docs/en/mcp#project-scope) (source: references)
- [Claude Code documentation: Connect Claude Code to tools via MCP – Environment variable expansion in .mcp.json](https://code.claude.com/docs/en/mcp#environment-variable-expansion-in-mcp-json) (source: references)
- [Claude Code documentation: Connect Claude Code to tools via MCP – Local scope](<https://code.claude.com/docs/en/mcp#local-scope>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_017_evidence.json](Question_output/Question_016_030/Question_017/Question_017_evidence.json)
- [Question_017_takeaways.md](Question_output/Question_016_030/Question_017/Question_017_takeaways.md)
- [Question_017_evidence.md](Question_output/Question_016_030/Question_017/Question_017_evidence.md)

# Question 18

## Situation

Eight TypeScript services use separate hand-written HTTP helpers that handle a new content block type inconsistently and require eight fixes.

Verification: **SUPPORTED** (100/100)

## Solution

Replace the helpers with one shared module built on the official TypeScript SDK and its typed responses, pinned to a tested SDK version that is upgraded deliberately.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- TypeScript
- type definitions
- request parameters
- response fields
- semantic versioning
- backward-incompatible changes
- schema

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- structured outputs
- content block type

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (75/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Replace the helpers with one shared module built on the official TypeScript SDK and its typed responses, pinned to a tested SDK version that is upgraded deliberately. | `DOCUMENTATION_BASED_PRACTICE` |
| Where a service needs responses that match its own schema, use structured outputs. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Structured outputs – Why use structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#why-use-structured-outputs) (source: explanation)
- [Claude Platform documentation: TypeScript SDK – Request and response types](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/typescript#request-and-response-types) (source: references)
- [Claude Platform documentation: TypeScript SDK – Semantic versioning](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/typescript#semantic-versioning) (source: references)
- [Claude Platform documentation: Using the Messages API – Basic request and response](<https://platform.claude.com/docs/en/build-with-claude/working-with-messages#basic-request-and-response>) (source: references)

## Overall Verification

**FAIL** (65/100): Fields: 3 supported, 2 needing review, 1 unsupported/quotation-not-found; verification status: FAIL; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_018_evidence.json](Question_output/Question_016_030/Question_018/Question_018_evidence.json)
- [Question_018_takeaways.md](Question_output/Question_016_030/Question_018/Question_018_takeaways.md)
- [Question_018_evidence.md](Question_output/Question_016_030/Question_018/Question_018_evidence.md)

# Question 19

## Situation

A TypeScript SDK service must route all Claude API traffic through the company's outbound proxy, configured explicitly in the client, on Node.js and later Bun.

Verification: **SUPPORTED** (100/100)

## Solution

Pass fetchOptions to the Anthropic client with an undici ProxyAgent as the dispatcher on Node.js, and use the proxy fetch option on Bun.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- TypeScript SDK
- outbound proxy
- fetchOptions
- undici ProxyAgent
- dispatcher
- Node.js
- Bun
- proxy fetch option

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- None

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Pass fetchOptions to the Anthropic client with an undici ProxyAgent as the dispatcher on Node.js, and use the proxy fetch option on Bun. | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: TypeScript SDK – Configuring proxies](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/typescript#configuring-proxies) (source: references)
- [Claude Platform documentation: TypeScript SDK – Fetch options](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/typescript#fetch-options) (source: references)
- [Claude Platform documentation: TypeScript SDK – Customizing the fetch client](<https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/typescript#customizing-the-fetch-client>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_019_evidence.json](Question_output/Question_016_030/Question_019/Question_019_evidence.json)
- [Question_019_takeaways.md](Question_output/Question_016_030/Question_019/Question_019_takeaways.md)
- [Question_019_evidence.md](Question_output/Question_016_030/Question_019/Question_019_evidence.md)

# Question 20

## Situation

A Messages API pull-request review bot ignores repository CLAUDE.md conventions that Claude Code follows.

Verification: **SUPPORTED** (100/100)

## Solution

Load the conventions from CLAUDE.md in the bot's code, send them in the request's system field, and test the bot's reviews against sample diffs.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- Messages API
- system field

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- CLAUDE.md
- mid-conversation system message

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Load the conventions from CLAUDE.md in the bot's code and send them in the request's system field, then test the bot's reviews against sample diffs. | `PRACTICAL_GUIDANCE` |
| If an instruction applies only partway through a review, use a mid-conversation system message after a user turn. | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Mid-conversation system messages – When to use a mid-conversation system message](https://platform.claude.com/docs/en/build-with-claude/mid-conversation-system-messages#when-to-use-a-mid-conversation-system-message) (source: explanation)
- [Claude Code documentation: How Claude remembers your project – CLAUDE.md files](https://code.claude.com/docs/en/memory#claude-md-files) (source: references)
- [Claude Platform documentation: Using the Messages API – System role in messages](https://platform.claude.com/docs/en/build-with-claude/working-with-messages#system-role-in-messages) (source: references)
- [Claude Platform documentation: Prompting best practices – Give Claude a role](<https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#give-claude-a-role>) (source: references)

## Overall Verification

**FAIL** (65/100): Fields: 3 supported, 2 needing review, 1 unsupported/quotation-not-found; verification status: FAIL; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_020_evidence.json](Question_output/Question_016_030/Question_020/Question_020_evidence.json)
- [Question_020_takeaways.md](Question_output/Question_016_030/Question_020/Question_020_takeaways.md)
- [Question_020_evidence.md](Question_output/Question_016_030/Question_020/Question_020_evidence.md)

# Question 21

## Situation

A 650-line root CLAUDE.md loads all conventions into every session despite SQL migrations, Python data jobs, and YAML deployment files being interleaved across six service directories.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Keep universal project guidance in the root CLAUDE.md and create centrally maintained .claude/rules/ files with YAML paths frontmatter and extension-based patterns so each convention loads only when Claude reads, writes, or edits a matching file.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- SQL
- Python
- YAML
- file types
- extension-based patterns

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- CLAUDE.md
- .claude/rules/
- YAML paths frontmatter
- path-scoped rule
- context

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Create .claude/rules/ files with YAML paths frontmatter so Claude loads each convention only for matching file types. | `DOCUMENTATION_GUIDANCE` |
| Use extension-based patterns so one centrally maintained rule applies wherever a matching file appears. | `DOCUMENTATION_BASED_PRACTICE` |
| Keep universal project guidance in the root CLAUDE.md. | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: How Claude remembers your project – Path-specific rules](https://code.claude.com/docs/en/memory#path-specific-rules) (source: references)
- [Claude Code documentation: How Claude remembers your project – Choose where to put CLAUDE.md files](https://code.claude.com/docs/en/memory#choose-where-to-put-claude-md-files) (source: references)
- [Claude Code documentation: How Claude remembers your project – Import additional files](<https://code.claude.com/docs/en/memory#import-additional-files>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 2 supported, 4 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_021_evidence.json](Question_output/Question_016_030/Question_021/Question_021_evidence.json)
- [Question_021_takeaways.md](Question_output/Question_016_030/Question_021/Question_021_takeaways.md)
- [Question_021_evidence.md](Question_output/Question_016_030/Question_021/Question_021_evidence.md)

# Question 22

## Situation

A library agent needs repeated model-driven catalog and reservation actions that retain state without a custom execution harness.

Verification: **SUPPORTED** (100/100)

## Solution

Define custom tools with a name, description, input schema, and handler, register them through an in-process MCP server, and let the Claude Agent SDK harness manage repeated execution, tool dispatch, permissions, and sessions while handlers provide catalog and reservation logic.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- input schema
- handler
- state

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- agent loop
- tool dispatch
- permissions
- sessions
- in-process MCP server

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Register tools through the SDK and let its built-in harness manage repeated execution, tool dispatch, and conversation state. | `DOCUMENTATION_BASED_PRACTICE` |
| Add custom infrastructure only for a demonstrated need. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Code documentation: Agent SDK overview – Capabilities](https://code.claude.com/docs/en/agent-sdk/overview#capabilities) (source: references)
- [Claude Code documentation: Give Claude custom tools – Create a custom tool](https://code.claude.com/docs/en/agent-sdk/custom-tools#create-a-custom-tool) (source: references)
- [Claude Code documentation: Work with sessions – Automatic session management](https://code.claude.com/docs/en/agent-sdk/sessions#automatic-session-management) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_022_evidence.json](Question_output/Question_016_030/Question_022/Question_022_evidence.json)
- [Question_022_takeaways.md](Question_output/Question_016_030/Question_022/Question_022_takeaways.md)
- [Question_022_evidence.md](Question_output/Question_016_030/Question_022/Question_022_evidence.md)

# Question 23

## Situation

A support agent with about seventy vaguely defined tools from several MCP servers consumes tens of thousands of tokens per request and often selects the wrong tool for customer, order, and shipment lookups.

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Solution

Give each tool a distinct, action-oriented name and a detailed description, and enable tool search with defer_loading so only relevant tools load.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Verification: **NEEDS_HUMAN_REVIEW** (0/100)

## Agentic Engineering Concepts

- MCP servers
- tool selection
- tool search
- defer_loading

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Replace generic names like lookup and lookup2 with names and descriptions that say what each tool does and when to use it. | `PRACTICAL_GUIDANCE` |
| Use tool search for about seventy tools consuming tens of thousands of tokens. | `ANTHROPIC_RECOMMENDATION` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Tool search tool – When to use tool search](https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool#when-to-use-tool-search) (source: references)
- [Claude Platform documentation: Tool search tool – Deferred tool loading](https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool#deferred-tool-loading) (source: references)
- [Anthropic Engineering: Writing effective tools for AI agents—using AI agents](https://www.anthropic.com/engineering/writing-tools-for-agents) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (0/100): Fields: 3 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_023_evidence.json](Question_output/Question_016_030/Question_023/Question_023_evidence.json)
- [Question_023_takeaways.md](Question_output/Question_016_030/Question_023/Question_023_takeaways.md)
- [Question_023_evidence.md](Question_output/Question_016_030/Question_023/Question_023_evidence.md)

# Question 24

## Situation

An Agent SDK supplier research service returns free-form reports that break database parsing when wording changes, and some runs produce no usable data.

Verification: **SUPPORTED** (100/100)

## Solution

Set outputFormat with a JSON schema, read structured_output from the result message, and treat error_max_structured_output_retries and a success result without structured_output as failures.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- JSON schema
- typed data
- parsing

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- structured outputs
- outputFormat
- structured_output
- error_max_structured_output_retries

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Set outputFormat with a JSON schema, read structured_output from the result message, and treat error_max_structured_output_retries as a failure. | `PRACTICAL_GUIDANCE` |
| Treat a success result with no structured_output value as a failure. | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Structured outputs in the SDK – Output format configuration](https://code.claude.com/docs/en/agent-sdk/structured-outputs#output-format-configuration) (source: references)
- [Claude Code documentation: Structured outputs in the SDK – Error handling](https://code.claude.com/docs/en/agent-sdk/structured-outputs#error-handling) (source: references)
- [Claude Code documentation: Structured outputs in the SDK – Why structured outputs?](https://code.claude.com/docs/en/agent-sdk/structured-outputs#why-structured-outputs) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_024_evidence.json](Question_output/Question_016_030/Question_024/Question_024_evidence.json)
- [Question_024_takeaways.md](Question_output/Question_016_030/Question_024/Question_024_takeaways.md)
- [Question_024_evidence.md](Question_output/Question_016_030/Question_024/Question_024_evidence.md)

# Question 25

## Situation

A claims service sees near-zero cache reads because a timestamp near the start of its repeated prompt changes on every request.

Verification: **SUPPORTED** (100/100)

## Solution

Move the timestamp and customer facts after the stable policy, tools, and rules so the reusable prefix stays byte-for-byte identical, place a cache breakpoint after the stable content, and confirm cache_read_input_tokens rises on repeated requests.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- Caching

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- cache breakpoint
- cache_read_input_tokens
- prompt prefix

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Move the timestamp and customer facts after the stable policy, tools, and rules, so that the reusable prefix stays byte-for-byte identical across requests. | `DOCUMENTATION_BASED_PRACTICE` |
| Place a cache breakpoint after the stable content, then confirm cache_read_input_tokens rises on repeated requests in the usage data. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Prompt caching – What invalidates the cache](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#what-invalidates-the-cache) (source: references)
- [Claude Platform documentation: Prompt caching – Structuring your prompt](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#structuring-your-prompt) (source: references)
- [Claude Platform documentation: Prompt caching – Tracking cache performance](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#tracking-cache-performance) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (100/100): Fields: 6 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_025_evidence.json](Question_output/Question_016_030/Question_025/Question_025_evidence.json)
- [Question_025_takeaways.md](Question_output/Question_016_030/Question_025/Question_025_takeaways.md)
- [Question_025_evidence.md](Question_output/Question_016_030/Question_025/Question_025_evidence.md)

# Question 26

## Situation

Developers spend many turns correcting results from short Claude Code requests for small tasks.

Verification: **SUPPORTED** (100/100)

## Solution

Scope each task by naming the file, scenario, and testing preferences, such as a specific edge case and no mocks, and point Claude to an existing implementation in the codebase as the pattern to follow.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- edge case
- mocks
- git history

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Agentic Engineering Concepts

- scoping the task
- referencing existing patterns

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Scope each task by naming the file, the scenario to cover, and any testing preferences, such as a specific edge case and no mocks. | `DOCUMENTATION_GUIDANCE` |
| Point Claude to an existing implementation in the codebase as the pattern to follow, such as a similar widget on the same page. | `DOCUMENTATION_GUIDANCE` |
| Point Claude to sources, such as a file's git history, for questions about why code looks the way it does. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Best practices for Claude Code – Provide specific context in your prompts](https://code.claude.com/docs/en/best-practices#provide-specific-context-in-your-prompts) (source: references)
- [Claude Code documentation: Best practices for Claude Code – Communicate effectively](https://code.claude.com/docs/en/best-practices#communicate-effectively) (source: references)
- [Claude Code documentation: Best practices for Claude Code – Avoid common failure patterns](<https://code.claude.com/docs/en/best-practices#avoid-common-failure-patterns>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_026_evidence.json](Question_output/Question_016_030/Question_026/Question_026_evidence.json)
- [Question_026_takeaways.md](Question_output/Question_016_030/Question_026/Question_026_takeaways.md)
- [Question_026_evidence.md](Question_output/Question_016_030/Question_026/Question_026_evidence.md)

# Question 27

## Situation

A production API key bundled in a mobile application can be extracted and used to send requests from anywhere.

Verification: **SUPPORTED** (100/100)

## Solution

Revoke the exposed key, move Claude calls to a backend that authenticates users and holds a new key in managed secrets, and have the app call that backend.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## CS Concepts

- API key
- backend
- authenticates users
- managed secrets
- rate limits

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- None

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Do not distribute an API key to user devices. | `PRACTICAL_GUIDANCE` |
| Revoke the exposed key right away. | `PRACTICAL_GUIDANCE` |
| Move Claude calls to a backend that authenticates users and holds a new key in managed secrets, and have the app call that backend. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Help Center: API Key Best Practices – Never share your API key](https://support.claude.com/en/articles/9767949-api-key-best-practices-keeping-your-keys-safe-and-secure#h_0a553c3465) (source: references)
- [Claude Help Center: API Key Best Practices – Securely Handling API Keys with environment Variables and Secrets](https://support.claude.com/en/articles/9767949-api-key-best-practices-keeping-your-keys-safe-and-secure#h_83ebfce234) (source: references)
- [Claude Help Center: What should I do if I suspect my API key has been compromised?](https://support.claude.com/en/articles/8384961-what-should-i-do-if-i-suspect-my-api-key-has-been-compromised) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 3 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_027_evidence.json](Question_output/Question_016_030/Question_027/Question_027_evidence.json)
- [Question_027_takeaways.md](Question_output/Question_016_030/Question_027/Question_027_takeaways.md)
- [Question_027_evidence.md](Question_output/Question_016_030/Question_027/Question_027_evidence.md)

# Question 28

## Situation

Finance sees Opus spending spike on some days despite similar request counts and token totals.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Group usage by speed and model in the Usage and Cost API and check usage.speed in responses to determine whether premium-priced fast mode explains the spikes.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- API
- usage.speed

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- fast mode

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Group usage by speed and model and check usage.speed in responses to determine whether fast-mode traffic explains the spikes. | `DOCUMENTATION_BASED_PRACTICE` |
| If fast mode explains the spikes, limit it to demos that genuinely need it. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Fast mode – Checking which speed was used](https://platform.claude.com/docs/en/build-with-claude/fast-mode#checking-which-speed-was-used) (source: references)
- [Claude Platform documentation: Usage and Cost API – Fast mode](https://platform.claude.com/docs/en/manage-claude/usage-cost-api#fast-mode) (source: references)
- [Claude Platform documentation: Pricing – Fast mode pricing](https://platform.claude.com/docs/en/about-claude/pricing#fast-mode-pricing) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_028_evidence.json](Question_output/Question_016_030/Question_028/Question_028_evidence.json)
- [Question_028_takeaways.md](Question_output/Question_016_030/Question_028/Question_028_takeaways.md)
- [Question_028_evidence.md](Question_output/Question_016_030/Question_028/Question_028_evidence.md)

# Question 29

## Situation

A developer needs to fix an urgent production bug in parallel with a Claude Code refactor without colliding file edits and return to the refactor by name.

Verification: **SUPPORTED** (100/100)

## Solution

Name the refactor session, then start a second, isolated session with claude --worktree for the bug fix on its own separate branch.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- Git worktrees
- branch
- checkout

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- isolated parallel session
- context
- Naming the refactor session

Verification: **SUPPORTED** (90/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Name the refactor session, then start a second, isolated session with claude --worktree for the bug fix, working on its own separate branch | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Common workflows – Run parallel sessions with worktrees](https://code.claude.com/docs/en/common-workflows#run-parallel-sessions-with-worktrees) (source: references)
- [Claude Code documentation: Manage sessions – Name your sessions](https://code.claude.com/docs/en/sessions#name-your-sessions) (source: references)
- [Claude Code documentation: Manage sessions – Resume by session ID or name](https://code.claude.com/docs/en/sessions#resume-by-session-id-or-name) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (90/100): Fields: 6 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_029_evidence.json](Question_output/Question_016_030/Question_029/Question_029_evidence.json)
- [Question_029_takeaways.md](Question_output/Question_016_030/Question_029/Question_029_takeaways.md)
- [Question_029_evidence.md](Question_output/Question_016_030/Question_029/Question_029_evidence.md)

# Question 30

## Situation

A contract-review assistant retrieves external clauses that may contain text aimed at the model, while approvals must reflect the signed-in employee's authorization.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Enforce the employee's identity and approval scope inside the MCP server using the authenticated session instead of any value the model supplies, and return retrieved clauses as tool results naming their source repository while keeping the review policy and tool rules in trusted instructions.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- authenticated session
- access controls
- Authorization

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- MCP server
- tool results
- trusted instructions

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Enforce the employee's identity and approval scope inside the MCP server using the authenticated session instead of any value the model supplies. | `DOCUMENTATION_GUIDANCE` |
| Return retrieved clauses as tool results that name their source repository, keeping the review policy and tool rules in trusted instructions. | `ANTHROPIC_RECOMMENDATION` |

Verification: **SUPPORTED** (100/100)

## Links

- [Model Context Protocol: Tools – Security considerations](https://modelcontextprotocol.io/specification/2025-11-25/server/tools#security-considerations) (source: references)
- [Claude Platform documentation: Mitigate jailbreaks and prompt injections – Indirect prompt injection](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks#indirect-prompt-injection) (source: references)
- [Model Context Protocol: Understanding Authorization in MCP](https://modelcontextprotocol.io/docs/tutorials/security/authorization) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 3 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_030_evidence.json](Question_output/Question_016_030/Question_030/Question_030_evidence.json)
- [Question_030_takeaways.md](Question_output/Question_016_030/Question_030/Question_030_takeaways.md)
- [Question_030_evidence.md](Question_output/Question_016_030/Question_030/Question_030_evidence.md)

# Question 31

## Situation

The application keeps resending raw records after a finding is logged, filling the context while auditors still need the full record trail.

Verification: **SUPPORTED** (100/100)

## Solution

Prune tool outputs whose role has ended while retaining findings and evidence that later audit steps still need.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## CS Concepts

- context

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- tool outputs
- Context editing
- log_finding

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Prune tool outputs whose role has ended while retaining findings and evidence that later audit steps still need. | `PRACTICAL_GUIDANCE` |
| Keep the complete record trail in the application's own audit store, outside the model's context. | `PRACTICAL_GUIDANCE` |
| Test full reviews to confirm that continuity survives. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Context editing – Tool result clearing](https://platform.claude.com/docs/en/build-with-claude/context-editing#tool-result-clearing) (source: references)
- [Claude Platform documentation: Context editing – Configuration options for tool result clearing](https://platform.claude.com/docs/en/build-with-claude/context-editing#configuration-options-for-tool-result-clearing) (source: references)
- [Claude Platform documentation: Context editing – Context editing and prompt caching](<https://platform.claude.com/docs/en/build-with-claude/context-editing#context-editing-and-prompt-caching>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 3 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_031_evidence.json](Question_output/Question_031_045/Question_031/Question_031_evidence.json)
- [Question_031_takeaways.md](Question_output/Question_031_045/Question_031/Question_031_takeaways.md)
- [Question_031_evidence.md](Question_output/Question_031_045/Question_031/Question_031_evidence.md)

# Question 32

## Situation

Malformed shipment records with unexpected fields, missing required values, or incompatible types can crash the Python routing worker.

Verification: **SUPPORTED** (100/100)

## Solution

Parse responses defensively, validate required fields and types, and route invalid records through controlled recovery before downstream workers consume them.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- defensive parsing
- required fields
- types
- schema
- bounded retry

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- Structured outputs
- stop_reason
- max_tokens

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Parse responses defensively, validate required fields and types, and route invalid records through controlled recovery before downstream workers consume them. | `PRACTICAL_GUIDANCE` |
| Check stop_reason first, then validate. | `DOCUMENTATION_BASED_PRACTICE` |
| Route invalid records to a bounded retry or a recorded failure path with enough context to diagnose them. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Structured outputs – Invalid outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#invalid-outputs) (source: references)
- [Claude Platform documentation: Handling stop reasons – Always check stop_reason](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons#always-check-stop-reason) (source: references)
- [Claude Platform documentation: Handling stop reasons – Handle truncated responses gracefully](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons#handle-truncated-responses-gracefully) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_032_evidence.json](Question_output/Question_031_045/Question_032/Question_032_evidence.json)
- [Question_032_takeaways.md](Question_output/Question_031_045/Question_032/Question_032_takeaways.md)
- [Question_032_evidence.md](Question_output/Question_031_045/Question_032/Question_032_evidence.md)

# Question 33

## Situation

A single commit changes authentication, logging, and database access together, making an integration test failure hard to isolate and preventing a revert that preserves the desired logging improvements.

Verification: **SUPPORTED** (100/100)

## Solution

Ask Claude Code to redo the work as separate commits, with one behavior-preserving change per concern and focused tests, so failures can be isolated and each change reverted on its own.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- authentication
- logging
- database access
- integration test
- bisecting
- behavior-preserving change
- focused tests

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- success criteria

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Redo the work as separate commits, with one behavior-preserving change per concern and focused tests. | `PRACTICAL_GUIDANCE` |
| Use focused tests as concrete success criteria for each step. | `ANTHROPIC_RECOMMENDATION` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Define success criteria and build evaluations – Define your success criteria](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#define-your-success-criteria) (source: explanation)
- [Claude Code documentation: Best practices – Give Claude a way to verify its work](<https://code.claude.com/docs/en/best-practices#give-claude-a-way-to-verify-its-work>) (source: references)
- [Claude Code documentation: Common workflows – Refactor code](<https://code.claude.com/docs/en/common-workflows#refactor-code>) (source: references)
- [Claude Code documentation: Best practices – Rewind with checkpoints](<https://code.claude.com/docs/en/best-practices#rewind-with-checkpoints>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_033_evidence.json](Question_output/Question_031_045/Question_033/Question_033_evidence.json)
- [Question_033_takeaways.md](Question_output/Question_031_045/Question_033/Question_033_takeaways.md)
- [Question_033_evidence.md](Question_output/Question_031_045/Question_033/Question_033_evidence.md)

# Question 34

## Situation

A developer spends several minutes describing code locations and retyping excerpts from a 2,000-line error log, leaving Claude with incomplete details.

Verification: **SUPPORTED** (100/100)

## Solution

Reference the relevant files with @ and pipe the full error log into Claude Code instead of retyping excerpts.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- error log

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- claude -p
- @

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Provide rich content instead of describing it. | `DOCUMENTATION_GUIDANCE_AND_ANTHROPIC_RECOMMENDATION` |
| Reference relevant files with @. | `PRACTICAL_GUIDANCE` |
| Pipe the full error log into Claude Code. | `PRACTICAL_GUIDANCE` |
| Paste images, give documentation URLs, and let Claude fetch context itself with its tools. | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Best practices for Claude Code – Provide rich content](https://code.claude.com/docs/en/best-practices#provide-rich-content) (source: references)
- [Claude Code documentation: Run Claude Code programmatically – Pipe data through Claude](https://code.claude.com/docs/en/headless#pipe-data-through-claude) (source: references)
- [Claude Code documentation: Common workflows – Fix bugs efficiently](<https://code.claude.com/docs/en/common-workflows#fix-bugs-efficiently>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_034_evidence.json](Question_output/Question_031_045/Question_034/Question_034_evidence.json)
- [Question_034_takeaways.md](Question_output/Question_031_045/Question_034/Question_034_takeaways.md)
- [Question_034_evidence.md](Question_output/Question_031_045/Question_034/Question_034_evidence.md)

# Question 35

## Situation

A compliance research assistant must cite each claim about current regulations using only official regulator websites, but testing found citations to unacceptable blogs and news sites.

Verification: **SUPPORTED** (100/100)

## Solution

Use the server-side web search tool with allowed_domains set to the regulator sites so search results and citations in each answer come only from those official sources.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- domain filtering

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- server-side web search tool
- Citations

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use the server-side web search tool with allowed_domains set to the regulator sites so search results and citations come only from official sources. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Web search tool – Domain filtering](https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool#domain-filtering) (source: references)
- [Claude Platform documentation: Web search tool – Citations](https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool#citations) (source: references)
- [Claude Platform documentation: Web search tool – How web search works](<https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool#how-web-search-works>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_035_evidence.json](Question_output/Question_031_045/Question_035/Question_035_evidence.json)
- [Question_035_takeaways.md](Question_output/Question_031_045/Question_035/Question_035_takeaways.md)
- [Question_035_evidence.md](Question_output/Question_031_045/Question_035/Question_035_evidence.md)

# Question 36

## Situation

A municipal permit assistant must process applicant data on US-based infrastructure with auditable evidence for each request.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Set inference_geo to us on each Messages request and record the inference_geo value reported in each response's usage object as per-request audit evidence.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- usage object
- code review

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- None

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Require inference_geo set to us on each Messages request. | `DOCUMENTATION_BASED_PRACTICE` |
| Record the inference_geo value reported in each response's usage object as audit evidence for that request. | `DOCUMENTATION_BASED_PRACTICE` |
| Check the parameter in code review so a missing setting is caught before deployment. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Data residency – Inference geo](https://platform.claude.com/docs/en/build-with-claude/data-residency#inference-geo) (source: references)
- [Claude Platform documentation: Data residency – Response](https://platform.claude.com/docs/en/build-with-claude/data-residency#response) (source: references)
- [Claude Platform documentation: Data residency – Workspace geo](<https://platform.claude.com/docs/en/build-with-claude/data-residency#workspace-geo>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 3 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_036_evidence.json](Question_output/Question_031_045/Question_036/Question_036_evidence.json)
- [Question_036_takeaways.md](Question_output/Question_031_045/Question_036/Question_036_takeaways.md)
- [Question_036_evidence.md](Question_output/Question_031_045/Question_036/Question_036_evidence.md)

# Question 37

## Situation

Despite a valid schema and clear descriptions, Claude often nests packages wrongly or formats dates inconsistently for the create_shipment tool.

Verification: **SUPPORTED** (100/100)

## Solution

Add an input_examples array to the tool definition with complete examples showing correct nesting, optional fields, and date formats, each valid against the tool's input_schema to avoid a 400 error.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- nested objects
- optional parameters
- format-sensitive inputs

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- input_examples
- input_schema

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use two or three varied examples to cover common shapes. | `DOCUMENTATION_BASED_PRACTICE` |
| Validate examples against the schema before deploying them. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Define tools – Providing tool use examples](https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools#providing-tool-use-examples) (source: references)
- [Claude Platform documentation: Define tools – Requirements and limitations](https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools#requirements-and-limitations) (source: references)
- [Claude Platform documentation: Define tools – Best practices for tool definitions](<https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools#best-practices-for-tool-definitions>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_037_evidence.json](Question_output/Question_031_045/Question_037/Question_037_evidence.json)
- [Question_037_takeaways.md](Question_output/Question_031_045/Question_037/Question_037_takeaways.md)
- [Question_037_evidence.md](Question_output/Question_031_045/Question_037/Question_037_evidence.md)

# Question 38

## Situation

Claude's tool calls sometimes omit count or send zero, causing the executor to fail despite TypeScript reporting no type errors.

Verification: **SUPPORTED** (100/100)

## Solution

Define the tool's input_schema with count as a required integer, for example through a Zod schema in the SDK's tool helpers, and check in the executor that count is at least 1.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- Zod schema
- TypeScript types
- compile time
- required integer
- validation errors

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- input_schema
- tool helpers
- executor

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Define the tool's input_schema with count as a required integer, for example through a Zod schema in the SDK's tool helpers, and check in the executor that count is at least 1. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: TypeScript SDK – Tool helpers](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/typescript#tool-helpers) (source: references)
- [Claude Platform documentation: Define tools – Specifying client tools](https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools#specifying-client-tools) (source: references)
- [Claude Platform documentation: Strict tool use – How it works](https://platform.claude.com/docs/en/agents-and-tools/tool-use/strict-tool-use#how-it-works) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_038_evidence.json](Question_output/Question_031_045/Question_038/Question_038_evidence.json)
- [Question_038_takeaways.md](Question_output/Question_031_045/Question_038/Question_038_takeaways.md)
- [Question_038_evidence.md](Question_output/Question_031_045/Question_038/Question_038_evidence.md)

# Question 39

## Situation

A team marked all 10,000 document reviews as lost when a canceled Message Batch entered processing_status canceling.

Verification: **SUPPORTED** (100/100)

## Solution

Poll until processing_status is ended, then read the results, as canceled batches can include results for requests that finished before cancellation.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- polling
- partial results

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- Message Batch
- request_counts

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use the same polling technique as for a normal batch to wait until cancellation is finalized. | `DOCUMENTATION_GUIDANCE` |
| Keep the succeeded results and resubmit only the canceled ones once the budget freeze lifts. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Batch processing – Canceling a Message Batch](https://platform.claude.com/docs/en/build-with-claude/batch-processing#canceling-a-message-batch) (source: references)
- [Claude Platform documentation: Batch processing – Tracking your batch](https://platform.claude.com/docs/en/build-with-claude/batch-processing#tracking-your-batch) (source: references)
- [Claude Platform documentation: Batch processing – Retrieving batch results](https://platform.claude.com/docs/en/build-with-claude/batch-processing#retrieving-batch-results) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_039_evidence.json](Question_output/Question_031_045/Question_039/Question_039_evidence.json)
- [Question_039_takeaways.md](Question_output/Question_031_045/Question_039/Question_039_takeaways.md)
- [Question_039_evidence.md](Question_output/Question_031_045/Question_039/Question_039_evidence.md)

# Question 40

## Situation

Claude Code sessions in a repository have become slower to start and use more context after several plugins were installed, and the team does not know which plugins are still used.

Verification: **SUPPORTED** (100/100)

## Solution

Run claude plugin details for each plugin to measure its per-session token cost, and use the Not used recently list in /plugin to turn off unused plugins.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- tokens
- context

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- plugins
- skills
- agents
- MCP servers

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Run claude plugin details for each plugin to see the tokens it adds to each session. | `DOCUMENTATION_BASED_PRACTICE` |
| Use the Not used recently list in /plugin to turn off unused plugins. | `DOCUMENTATION_BASED_PRACTICE` |
| Repeat the checks periodically to keep plugin cost under control as new plugins are added. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Install and manage plugins – See what an installed plugin adds to your sessions](https://code.claude.com/docs/en/discover-plugins#see-what-an-installed-plugin-adds-to-your-sessions) (source: references)
- [Claude Code documentation: Install and manage plugins – Find plugins you no longer use](https://code.claude.com/docs/en/discover-plugins#find-plugins-you-no-longer-use) (source: references)
- [Claude Code documentation: Extend Claude Code – Understand how features load](<https://code.claude.com/docs/en/features-overview#understand-how-features-load>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_040_evidence.json](Question_output/Question_031_045/Question_040/Question_040_evidence.json)
- [Question_040_takeaways.md](Question_output/Question_031_045/Question_040/Question_040_takeaways.md)
- [Question_040_evidence.md](Question_output/Question_031_045/Question_040/Question_040_evidence.md)

# Question 41

## Situation

After an upgrade, a support assistant's requests using an "Answer:" prefill fail with a 400 error, preventing its direct, preamble-free replies.

Verification: **SUPPORTED** (95/100)

## Solution

Drop the prefill and, in the system prompt, ask Claude to answer directly without any preamble or pleasantries, starting with the substance.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- 400 error

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Agentic Engineering Concepts

- prefilled assistant responses
- system prompt

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Drop the prefill. | `DOCUMENTATION_GUIDANCE_AND_ANTHROPIC_RECOMMENDATION` |
| In the system prompt, ask Claude to answer directly without any preamble or pleasantries, starting with the substance. | `DOCUMENTATION_GUIDANCE_AND_ANTHROPIC_RECOMMENDATION` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Prompting best practices – Migrating away from prefilled responses](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#migrating-away-from-prefilled-responses) (source: references)
- [Claude Platform documentation: Claude API errors – Prefill not supported](https://platform.claude.com/docs/en/api/errors#prefill-not-supported) (source: references)
- [Claude Platform documentation: Prompting best practices – Communication style and verbosity](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#communication-style-and-verbosity) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_041_evidence.json](Question_output/Question_031_045/Question_041/Question_041_evidence.json)
- [Question_041_takeaways.md](Question_output/Question_031_045/Question_041/Question_041_takeaways.md)
- [Question_041_evidence.md](Question_output/Question_031_045/Question_041/Question_041_evidence.md)

# Question 42

## Situation

A procurement agent can compare supplier proposals and draft recommendations, but purchase orders require manager sign-off that can take hours without keeping a process open.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Give the agent only the tools needed to read proposals, draft recommendations, and request a purchase order, leaving contract-signing tools out of its configuration, and have a PreToolUse hook return defer for the purchase-order tool, record the pending call, and resume the session after the manager approves in the portal.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- PreToolUse hook
- non-interactive runs
- stop_reason tool_deferred

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Give the agent only the tools needed to read proposals, draft recommendations, and request a purchase order, leaving contract-signing tools out of its configuration. | `PRACTICAL_GUIDANCE` |
| Have a PreToolUse hook return defer for the purchase-order tool, record the pending call, and resume the session after the manager approves in the portal. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Hooks reference – Defer a tool call for later](https://code.claude.com/docs/en/hooks#defer-a-tool-call-for-later) (source: references)
- [Claude Code documentation: Intercept and control agent behavior with hooks – Outputs](https://code.claude.com/docs/en/agent-sdk/hooks#outputs) (source: references)
- [Claude Code documentation: Securely deploying AI agents – Least privilege](https://code.claude.com/docs/en/agent-sdk/secure-deployment#least-privilege) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 3 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_042_evidence.json](Question_output/Question_031_045/Question_042/Question_042_evidence.json)
- [Question_042_takeaways.md](Question_output/Question_031_045/Question_042/Question_042_takeaways.md)
- [Question_042_evidence.md](Question_output/Question_031_045/Question_042/Question_042_evidence.md)

# Question 43

## Situation

A market-research agent runs across container replacements, while analysts need to continue investigations and base recommendations only on verified findings with sources.

Verification: **SUPPORTED** (100/100)

## Solution

Configure a SessionStore adapter to mirror transcripts to durable storage and resume each investigation by its session ID after a deploy, while storing verified findings and their source metadata in an external database and loading only the records needed for a recommendation.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- durable storage
- external database
- session ID

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- SessionStore adapter
- session transcripts
- verified findings
- source metadata

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Configure a SessionStore adapter that mirrors transcripts to durable storage, and resume each investigation by its session ID after a deploy has replaced the container. | `PRACTICAL_GUIDANCE` |
| Store verified findings and their source metadata in an external database, and load only the records needed when a recommendation is produced. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Persist sessions to external storage – The SessionStore interface](https://code.claude.com/docs/en/agent-sdk/session-storage#the-sessionstore-interface) (source: references)
- [Claude Code documentation: Persist sessions to external storage – Resume from the store](https://code.claude.com/docs/en/agent-sdk/session-storage#resume-from-the-store) (source: references)
- [Claude Code documentation: Hosting the Agent SDK – Session and state persistence](https://code.claude.com/docs/en/agent-sdk/hosting#session-and-state-persistence) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_043_evidence.json](Question_output/Question_031_045/Question_043/Question_043_evidence.json)
- [Question_043_takeaways.md](Question_output/Question_031_045/Question_043/Question_043_takeaways.md)
- [Question_043_evidence.md](Question_output/Question_031_045/Question_043/Question_043_evidence.md)

# Question 44

## Situation

A developer needs to verify that a local MCP server lists engineering document resources and a document-conversion tool correctly and handles bad inputs before connecting team Claude clients.

Verification: **SUPPORTED** (100/100)

## Solution

Run the server over the stdio transport and connect the MCP Inspector, then list resources and tools and call the conversion tool with valid and invalid inputs.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- stdio transport
- input validation

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- MCP server
- resources
- tools
- MCP Inspector

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Run the server over the stdio transport and connect the MCP Inspector, then list resources and tools and call the conversion tool with valid and invalid inputs. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Model Context Protocol: MCP Inspector – Quickstart](https://modelcontextprotocol.io/docs/tools/inspector#quickstart) (source: references)
- [Claude Code documentation: Connect Claude Code to tools via MCP – Option 3: Add a local stdio server](https://code.claude.com/docs/en/mcp#option-3-add-a-local-stdio-server) (source: references)
- [Model Context Protocol: Tools – Security considerations](https://modelcontextprotocol.io/specification/2025-11-25/server/tools#security-considerations) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (80/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_044_evidence.json](Question_output/Question_031_045/Question_044/Question_044_evidence.json)
- [Question_044_takeaways.md](Question_output/Question_031_045/Question_044/Question_044_takeaways.md)
- [Question_044_evidence.md](Question_output/Question_031_045/Question_044/Question_044_evidence.md)

# Question 45

## Situation

Company policy requires the agent runtime, its shell, and its working files to stay inside the company's Azure subscription, while engineers prefer an Anthropic-hosted runtime.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Self-host the agent runtime and working files in the company's Azure subscription, automate provisioning and routine maintenance to reduce overhead, and use the approved Claude endpoint for inference.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- subprocess
- shell
- working directory
- local disk
- container
- inference

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- agent runtime
- Agent SDK
- session transcripts
- agent harness

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Self-host the agent runtime and working files in the company's Azure subscription, automate provisioning and routine maintenance to reduce overhead, and use the approved Claude endpoint for inference | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Hosting the Agent SDK – The subprocess model](https://code.claude.com/docs/en/agent-sdk/hosting#the-subprocess-model) (source: references)
- [Claude Code documentation: Hosting the Agent SDK – Provision the container](https://code.claude.com/docs/en/agent-sdk/hosting#provision-the-container) (source: references)
- [Claude Code documentation: Hosting the Agent SDK – Auth and secrets](<https://code.claude.com/docs/en/agent-sdk/hosting#auth-and-secrets>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_045_evidence.json](Question_output/Question_031_045/Question_045/Question_045_evidence.json)
- [Question_045_takeaways.md](Question_output/Question_031_045/Question_045/Question_045_takeaways.md)
- [Question_045_evidence.md](Question_output/Question_031_045/Question_045/Question_045_evidence.md)

# Question 46

## Situation

A long Claude Code session refactoring a payments module is near its context limit, while the team needs to retain the current objective, accepted design decisions, and one unresolved test failure.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Run /compact with focus instructions naming the current objective, accepted design decisions, and the one failing test, and record the accepted design decisions in the project CLAUDE.md or a committed notes file.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- context
- summary

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- /compact
- CLAUDE.md

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Run /compact with focus instructions that name the current objective, the accepted design decisions, and the one failing test the summary must keep. | `DOCUMENTATION_BASED_PRACTICE` |
| Record the accepted design decisions in the project CLAUDE.md or a committed notes file. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Manage sessions – Manage context within a session](https://code.claude.com/docs/en/sessions#manage-context-within-a-session) (source: references)
- [Claude Code documentation: How Claude remembers your project – Instructions seem lost after /compact](https://code.claude.com/docs/en/memory#instructions-seem-lost-after-/compact) (source: references)
- [Claude Code documentation: Best practices – Manage context aggressively](https://code.claude.com/docs/en/best-practices#manage-context-aggressively) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_046_evidence.json](Question_output/Question_046_053/Question_046/Question_046_evidence.json)
- [Question_046_takeaways.md](Question_output/Question_046_053/Question_046/Question_046_takeaways.md)
- [Question_046_evidence.md](Question_output/Question_046_053/Question_046/Question_046_evidence.md)

# Question 47

## Situation

After starting Claude Code at the monorepo root, a developer sees only the root CLAUDE.md under /context Memory files and concludes the packages/billing CLAUDE.md is broken.

Verification: **SUPPORTED** (100/100)

## Solution

Ask Claude to read a file in packages/billing and look for the Loaded line with its path, because subdirectory CLAUDE.md files load on demand rather than at launch.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Verification: **NEEDS_HUMAN_REVIEW** (0/100)

## Agentic Engineering Concepts

- CLAUDE.md
- Memory files
- /context

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Create the CLAUDE.md file from the shell, then ask Claude to read a file in that subdirectory and look for the Loaded line. | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: How Claude remembers your project – Troubleshoot memory issues](https://code.claude.com/docs/en/memory#troubleshoot-memory-issues) (source: references)
- [Claude Code documentation: How Claude remembers your project – How CLAUDE.md files load](https://code.claude.com/docs/en/memory#how-claude-md-files-load) (source: references)
- [Claude Code documentation: How Claude remembers your project – Choose where to put CLAUDE.md files](<https://code.claude.com/docs/en/memory#choose-where-to-put-claude-md-files>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (0/100): Fields: 3 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_047_evidence.json](Question_output/Question_046_053/Question_047/Question_047_evidence.json)
- [Question_047_takeaways.md](Question_output/Question_046_053/Question_047/Question_047_takeaways.md)
- [Question_047_evidence.md](Question_output/Question_046_053/Question_047/Question_047_evidence.md)

# Question 48

## Situation

Worker subagents produce contradictory sections and missing citations because each decides independently when its work is done.

Verification: **SUPPORTED** (100/100)

## Solution

The manager agent should define each subtask's explicit scope, expected output format, and completion criteria in its prompt, then check returned sections against each other and the citation rules before synthesis and send failing sections back with specific feedback.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- manager agent
- worker subagents
- subtasks
- evaluator-optimizer pattern

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Include scope, output format, and completion criteria in each delegation. | `DOCUMENTATION_BASED_PRACTICE` |
| Check returned sections for consistency and compliance with citation rules before synthesis. | `PRACTICAL_GUIDANCE` |
| Send a failing section back with specific feedback. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Subagents in the SDK – What subagents inherit](https://code.claude.com/docs/en/agent-sdk/subagents#what-subagents-inherit) (source: references)
- [Anthropic Engineering: Building Effective AI Agents – Workflow: Evaluator-optimizer](https://www.anthropic.com/engineering/building-effective-agents#workflow-evaluator-optimizer) (source: references)
- [Claude Code documentation: Subagents in the SDK – Cap subagent depth, concurrency, and spend](<https://code.claude.com/docs/en/agent-sdk/subagents#cap-subagent-depth-concurrency-and-spend>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_048_evidence.json](Question_output/Question_046_053/Question_048/Question_048_evidence.json)
- [Question_048_takeaways.md](Question_output/Question_046_053/Question_048/Question_048_takeaways.md)
- [Question_048_evidence.md](Question_output/Question_046_053/Question_048/Question_048_evidence.md)

# Question 49

## Situation

A benefits agency must migrate a stable Claude extraction service to Claude in Amazon Bedrock without risking regressions that could affect thousands of applications.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Before cutover, check each feature against Bedrock's supported-feature list and redesign around gaps in structured outputs, the Files API, and the Message Batches API; run the existing evaluation set against the Bedrock deployment using the platform's model ID and compare quality before moving traffic.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- structured outputs

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- evaluation set

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Check each feature the service uses against Bedrock's supported-feature list and redesign around gaps. | `DOCUMENTATION_BASED_PRACTICE` |
| Validate JSON in code and send documents inline as examples of redesigning around gaps. | `PRACTICAL_GUIDANCE` |
| Run the existing evaluation set against the Bedrock deployment with the platform's model ID and compare quality before moving traffic. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Claude in Amazon Bedrock – Features not supported](https://platform.claude.com/docs/en/build-with-claude/claude-in-amazon-bedrock#features-not-supported) (source: references)
- [Claude Platform documentation: Claude in Amazon Bedrock – Supported models](https://platform.claude.com/docs/en/build-with-claude/claude-in-amazon-bedrock#supported-models) (source: references)
- [Claude Platform documentation: Define success criteria and build evaluations – Build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#build-evaluations) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_049_evidence.json](Question_output/Question_046_053/Question_049/Question_049_evidence.json)
- [Question_049_takeaways.md](Question_output/Question_046_053/Question_049/Question_049_takeaways.md)
- [Question_049_evidence.md](Question_output/Question_046_053/Question_049/Question_049_evidence.md)

# Question 50

## Situation

An Agent SDK coding assistant handles file and shell tools less carefully after its coding standards are passed as a custom systemPrompt string.

Verification: **SUPPORTED** (100/100)

## Solution

Use the claude_code system prompt preset and add the coding standards in its append field, keeping the default guidance.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- claude_code system prompt preset
- append
- tool guidance
- safety instructions
- systemPrompt
- system prompt
- file and shell tools

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use the claude_code system prompt preset with append for a coding tool that needs product-specific rules such as coding standards. | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Modifying system prompts – Decide on a starting point](https://code.claude.com/docs/en/agent-sdk/modifying-system-prompts#decide-on-a-starting-point) (source: references)
- [Claude Code documentation: Modifying system prompts – Append to the claude_code preset](https://code.claude.com/docs/en/agent-sdk/modifying-system-prompts#append-to-the-claude_code-preset) (source: references)
- [Claude Code documentation: Modifying system prompts – Custom system prompts](https://code.claude.com/docs/en/agent-sdk/modifying-system-prompts#custom-system-prompts) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_050_evidence.json](Question_output/Question_046_053/Question_050/Question_050_evidence.json)
- [Question_050_takeaways.md](Question_output/Question_046_053/Question_050/Question_050_takeaways.md)
- [Question_050_evidence.md](Question_output/Question_046_053/Question_050/Question_050_evidence.md)

# Question 51

## Situation

A developer attributes differing Claude answers to the official TypeScript SDK while the team debugs serialization and retries.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Enable the SDK's debug logging to capture its exact request, compare it field by field with the REST request, and test truly identical requests over several runs.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- system field
- TypeScript SDK
- REST request
- API
- serialization
- retries
- parameters

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- debug logging

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Enable the SDK's debug logging to capture the exact request it sends, compare it field by field with the REST request, and test with requests that are truly identical. | `PRACTICAL_GUIDANCE` |
| Test truly identical requests over several runs since outputs vary. | `PRACTICAL_GUIDANCE` |
| If identical requests behave the same, keep the SDK and focus on serialization logic. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: TypeScript SDK – Logging](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/typescript#logging) (source: references)
- [Claude Platform documentation: API overview – Authentication](<https://platform.claude.com/docs/en/api/overview#authentication>) (source: references)
- [Claude Platform documentation: Glossary – Temperature](<https://platform.claude.com/docs/en/about-claude/glossary#temperature>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 2 supported, 4 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_051_evidence.json](Question_output/Question_046_053/Question_051/Question_051_evidence.json)
- [Question_051_takeaways.md](Question_output/Question_046_053/Question_051/Question_051_takeaways.md)
- [Question_051_evidence.md](Question_output/Question_046_053/Question_051/Question_051_evidence.md)

# Question 52

## Situation

A case-management service sends only the latest user message and loses earlier case facts after server restarts, although cases can run for weeks.

Verification: **NEEDS_HUMAN_REVIEW** (75/100)

## Solution

Persist each case's turns in durable storage, rebuild the ordered user and assistant messages for each request, and keep separate cases in separate histories.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- durable storage
- server restart

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- Messages API
- stateless
- conversation
- context window
- compaction

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Persist each case's turns in durable storage, rebuild the ordered user and assistant messages for each request, and keep separate cases in separate histories. | `DOCUMENTATION_BASED_PRACTICE` |
| For cases that run for weeks, the application can later add compaction to keep long histories within the context window. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Using the Messages API – Basic request and response](https://platform.claude.com/docs/en/build-with-claude/working-with-messages#basic-request-and-response) (source: explanation)
- [Claude Platform documentation: Using the Messages API – Multiple conversational turns](https://platform.claude.com/docs/en/build-with-claude/working-with-messages#multiple-conversational-turns) (source: references)
- [Claude Platform documentation: Context windows – How the context window works](https://platform.claude.com/docs/en/build-with-claude/context-windows#how-the-context-window-works) (source: references)
- [Claude Platform documentation: Compaction – Choose how to compact](https://platform.claude.com/docs/en/build-with-claude/compaction#choose-how-to-compact) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (75/100): Fields: 2 supported, 4 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_052_evidence.json](Question_output/Question_046_053/Question_052/Question_052_evidence.json)
- [Question_052_takeaways.md](Question_output/Question_046_053/Question_052/Question_052_takeaways.md)
- [Question_052_evidence.md](Question_output/Question_046_053/Question_052/Question_052_evidence.md)

# Question 53

## Situation

A financial assistant invents figures in filing summaries used for client recommendations, and advisors need to verify every figure against the source.

Verification: **NEEDS_HUMAN_REVIEW** (80/100)

## Solution

Have Claude extract direct quotes from the filing before summarizing, enable citations so each figure links to its passage, and let Claude say when data is missing.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- citations

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- hallucinations
- extract direct quotes

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Ask Claude to extract word-for-word quotes first for long documents. | `ANTHROPIC_RECOMMENDATION` |
| Explicitly permit Claude to admit when information is missing. | `PRACTICAL_GUIDANCE` |
| Enable citations so each figure links to its passage. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Reduce hallucinations – Basic hallucination minimization strategies](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations#basic-hallucination-minimization-strategies) (source: references)
- [Claude Platform documentation: Citations – How citations work](https://platform.claude.com/docs/en/build-with-claude/citations#how-citations-work) (source: references)
- [Claude Platform documentation: Prompting best practices – Long context prompting](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#long-context-prompting) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (80/100): Fields: 3 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_053_evidence.json](Question_output/Question_046_053/Question_053/Question_053_evidence.json)
- [Question_053_takeaways.md](Question_output/Question_046_053/Question_053/Question_053_takeaways.md)
- [Question_053_evidence.md](Question_output/Question_046_053/Question_053/Question_053_evidence.md)

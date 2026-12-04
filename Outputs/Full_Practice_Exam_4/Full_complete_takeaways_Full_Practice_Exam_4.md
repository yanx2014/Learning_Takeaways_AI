# Full complete takeaways — Full_Practice_Exam_4

# Question 1

## Situation

A Python service pinned to an older anthropic SDK cannot pass a new optional request parameter to its create method, and its scheduled SDK upgrade is three weeks away.

Verification: **SUPPORTED** (100/100)

## Solution

Pass the parameter through extra_body with trusted values in a test environment, and move it to the named argument after the upgrade.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- optional request parameter
- unexpected keyword argument
- typed responses
- retries
- timeouts

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- None

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Pass the parameter through extra_body with trusted values in a test environment, and move it to the named argument after the upgrade. | `PRACTICAL_GUIDANCE` |
| Use extra_ parameters only with trusted input data. | `DOCUMENTATION_GUIDANCE` |
| Keep the call inside the SDK to preserve its retries, timeouts, and typed responses. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Python SDK – Undocumented request params](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/python#undocumented-request-params) (source: references)
- [Claude Platform documentation: Python SDK – Making custom/undocumented requests](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/python#making-custom-undocumented-requests) (source: references)
- [Claude Platform documentation: Python SDK – Semantic versioning](<https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/python#semantic-versioning>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (80/100): Fields: 3 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_001_evidence.json](Question_output/Question_001_015/Question_001/Question_001_evidence.json)
- [Question_001_takeaways.md](Question_output/Question_001_015/Question_001/Question_001_takeaways.md)
- [Question_001_evidence.md](Question_output/Question_001_015/Question_001/Question_001_evidence.md)

# Question 2

## Situation

A database migration assistant must resolve schema differences found when testing a generated script against a disposable copy.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Use an evaluator-optimizer loop to propose the migration script, evaluate the resulting schema against the target, and revise using specific differences until it passes or reaches a retry limit.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## CS Concepts

- database migration
- schema
- retry limit

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- evaluator-optimizer loop
- iterative refinement

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use an evaluator-optimizer workflow when evaluation criteria are clear and iterative refinement adds measurable value. | `ANTHROPIC_RECOMMENDATION` |
| Use a retry limit so a migration that cannot converge stops for human review. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Anthropic Engineering: Building effective agents – Workflow: Evaluator-optimizer](https://www.anthropic.com/engineering/building-effective-agents#workflow-evaluator-optimizer) (source: references)
- [Anthropic Engineering: Building effective agents – Agents](<https://www.anthropic.com/engineering/building-effective-agents#agents>) (source: references)
- [Anthropic Engineering: Building effective agents – Workflow: Prompt chaining](<https://www.anthropic.com/engineering/building-effective-agents#workflow-prompt-chaining>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_002_evidence.json](Question_output/Question_001_015/Question_002/Question_002_evidence.json)
- [Question_002_takeaways.md](Question_output/Question_001_015/Question_002/Question_002_takeaways.md)
- [Question_002_evidence.md](Question_output/Question_001_015/Question_002/Question_002_evidence.md)

# Question 3

## Situation

An infrastructure team needs engineers to review a proposed Terraform network change before edits while continuing implementation in the same session without per-file prompts.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Start the query in plan mode, then after engineers approve the plan call setPermissionMode with acceptEdits so later file edits in the same session are approved without prompting.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Historical verification of previous classification: Verification: **UNSUPPORTED** (40/100)

## Agentic Engineering Concepts

- Claude Agent SDK
- plan mode
- setPermissionMode
- acceptEdits
- canUseTool callback
- permission mode

Verification: **SUPPORTED** (95/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use plan mode to let people approve Claude's proposed approach before anything is modified. | `ANTHROPIC_RECOMMENDATION` |
| Start restrictive and loosen permissions as trust builds, such as switching to acceptEdits after reviewing Claude's initial approach. | `DOCUMENTATION_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Code documentation: Configure permissions – Plan mode (plan)](https://code.claude.com/docs/en/agent-sdk/permissions#plan-mode-plan) (source: references)
- [Claude Code documentation: Configure permissions – Set permission mode](https://code.claude.com/docs/en/agent-sdk/permissions#set-permission-mode) (source: references)
- [Claude Code documentation: Configure permissions – Available modes](https://code.claude.com/docs/en/agent-sdk/permissions#available-modes) (source: references)


## Overall Verification

**FAIL** (40/100): Fields: 3 supported, 2 needing review, 1 unsupported/quotation-not-found; verification status: FAIL; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_003_evidence.json](Question_output/Question_001_015/Question_003/Question_003_evidence.json)
- [Question_003_takeaways.md](Question_output/Question_001_015/Question_003/Question_003_takeaways.md)
- [Question_003_evidence.md](Question_output/Question_001_015/Question_003/Question_003_evidence.md)

# Question 4

## Situation

An incorrect approach led Claude to edit eight files and a shell script to rewrite two generated files.

Verification: **NEEDS_HUMAN_REVIEW** (75/100)

## Solution

Use /rewind to restore code and conversation to the checkpoint before those prompts, then restore the script's two files with git, as rewind does not track Bash.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- version control

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- checkpointing

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use /rewind to restore code and conversation to the checkpoint before those prompts, then restore the script's two files with git. | `PRACTICAL_GUIDANCE` |
| Use Git for permanent history. | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Checkpointing – Rewind and summarize](https://code.claude.com/docs/en/checkpointing#rewind-and-summarize) (source: references)
- [Claude Code documentation: Checkpointing – Bash command changes not tracked](https://code.claude.com/docs/en/checkpointing#bash-command-changes-not-tracked) (source: references)
- [Claude Code documentation: Checkpointing – Not a replacement for version control](https://code.claude.com/docs/en/checkpointing#not-a-replacement-for-version-control) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (75/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_004_evidence.json](Question_output/Question_001_015/Question_004/Question_004_evidence.json)
- [Question_004_takeaways.md](Question_output/Question_001_015/Question_004/Question_004_takeaways.md)
- [Question_004_evidence.md](Question_output/Question_001_015/Question_004/Question_004_evidence.md)

# Question 5

## Situation

Whole-manual processing supports cross-chapter links but can misplace later citations, while chapter-by-chapter processing improves precision but misses links, and the owner has not ranked these needs.

Verification: **SUPPORTED** (100/100)

## Solution

Define priorities and acceptance criteria for cross-chapter reasoning and citation precision, including minimums neither approach may break, choose a fitting document strategy, and validate it on representative manuals.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- citation precision

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- cross-chapter reasoning
- Long-context techniques
- document strategy
- acceptance criteria

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Set acceptance criteria for cross-chapter reasoning and citation precision, including minimums neither approach may break. | `PRACTICAL_GUIDANCE` |
| Consider long-context techniques, such as placing the document first and asking Claude to quote relevant passages, or the citations feature to improve whole-manual precision. | `DOCUMENTATION_BASED_PRACTICE` |
| Validate the chosen strategy on representative manuals. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Define success criteria and build evaluations – Define your success criteria](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#define-your-success-criteria) (source: references)
- [Claude Platform documentation: Prompting best practices – Long context prompting](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#long-context-prompting) (source: references)
- [Claude Platform documentation: Citations – How citations work](https://platform.claude.com/docs/en/build-with-claude/citations#how-citations-work) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_005_evidence.json](Question_output/Question_001_015/Question_005/Question_005_evidence.json)
- [Question_005_takeaways.md](Question_output/Question_001_015/Question_005/Question_005_takeaways.md)
- [Question_005_evidence.md](Question_output/Question_001_015/Question_005/Question_005_evidence.md)

# Question 6

## Situation

Release reviewers rejected an invoice-extraction service requirement as untestable.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Use a labeled set covering all twelve supplier layouts and a minimum field-level accuracy release gate, and enforce a 95th-percentile end-to-end latency limit measured at 30 requests per minute over a defined test window.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## CS Concepts

- labeled set
- release gate
- regressions
- field-level accuracy
- 95th-percentile end-to-end latency

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- None

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Build a labeled set covering all twelve supplier layouts, score each required field against its label, and set a minimum field-level accuracy that the service must meet before release. | `DOCUMENTATION_BASED_PRACTICE` |
| State a 95th-percentile end-to-end latency limit measured at 30 requests per minute over a defined test window, and fail the release when that measured limit is exceeded. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Define success criteria and build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/eval-tool) (source: explanation)
- [Claude Platform documentation: Reducing latency](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-latency) (source: explanation)
- [Claude Platform documentation: Define success criteria and build evaluations – Define your success criteria](<https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#define-your-success-criteria>) (source: references)
- [Claude Platform documentation: Reducing latency – How to measure latency](<https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-latency#how-to-measure-latency>) (source: references)
- [Claude Platform documentation: Define success criteria and build evaluations – Eval design principles](<https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#eval-design-principles>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 2 supported, 4 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_006_evidence.json](Question_output/Question_001_015/Question_006/Question_006_evidence.json)
- [Question_006_takeaways.md](Question_output/Question_001_015/Question_006/Question_006_takeaways.md)
- [Question_006_evidence.md](Question_output/Question_001_015/Question_006/Question_006_evidence.md)

# Question 7

## Situation

Multi-step inventory tasks stop halfway when a subsequent lookup never runs.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Keep looping while stop_reason is tool_use, appending Claude's assistant turn and a user message with the tool results each time, and stop on end_turn or another stop reason.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- while loop
- maximum-iteration guard

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- Messages API
- client tools
- stop_reason
- tool_use
- tool_result
- end_turn
- SDK tool runner
- running message list

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Keep looping while stop_reason is tool_use, appending Claude's assistant turn and a user message with the tool results each time, and stop on end_turn or another stop reason. | `DOCUMENTATION_GUIDANCE` |
| Keep a running message list so each turn sees the full history. | `DOCUMENTATION_BASED_PRACTICE` |
| Use a maximum-iteration guard to prevent runaway loops. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: How tool use works – The agentic loop (client tools)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works#the-agentic-loop-client-tools) (source: references)
- [Claude Platform documentation: Build a tool-using agent – Ring 2: The agentic loop](https://platform.claude.com/docs/en/agents-and-tools/tool-use/build-a-tool-using-agent#ring-2-the-agentic-loop) (source: references)
- [Claude Platform documentation: Handling stop reasons – tool_use](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons#tool-use) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_007_evidence.json](Question_output/Question_001_015/Question_007/Question_007_evidence.json)
- [Question_007_takeaways.md](Question_output/Question_001_015/Question_007/Question_007_takeaways.md)
- [Question_007_evidence.md](Question_output/Question_001_015/Question_007/Question_007_evidence.md)

# Question 8

## Situation

Checking stock across 200 warehouses fills Claude's context with unneeded data and incurs a model round trip per call.

Verification: **SUPPORTED** (100/100)

## Solution

Enable programmatic tool calling by setting get_stock's allowed_callers to code execution, so Claude's code loops over warehouses and returns only those below the reorder threshold.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- filter
- aggregate

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Agentic Engineering Concepts

- programmatic tool calling
- allowed_callers
- model round trip
- fan-out

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use programmatic tool calling for fan-out across many items and large results that can be filtered. | `ANTHROPIC_RECOMMENDATION` |
| Set get_stock's allowed_callers to the code execution tool so Claude calls it from code. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Programmatic tool calling – How programmatic tool calling works](https://platform.claude.com/docs/en/agents-and-tools/tool-use/programmatic-tool-calling#how-programmatic-tool-calling-works) (source: references)
- [Claude Platform documentation: Programmatic tool calling – When to use programmatic calling](https://platform.claude.com/docs/en/agents-and-tools/tool-use/programmatic-tool-calling#when-to-use-programmatic-calling) (source: references)
- [Claude Platform documentation: Programmatic tool calling – The allowed_callers field](https://platform.claude.com/docs/en/agents-and-tools/tool-use/programmatic-tool-calling#the-allowed-callers-field) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 3 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_008_evidence.json](Question_output/Question_001_015/Question_008/Question_008_evidence.json)
- [Question_008_takeaways.md](Question_output/Question_001_015/Question_008/Question_008_takeaways.md)
- [Question_008_evidence.md](Question_output/Question_001_015/Question_008/Question_008_evidence.md)

# Question 9

## Situation

An external tracker issue could instruct Claude Code to upload the developer's AWS credentials or GitHub token to an outside server.

Verification: **SUPPORTED** (100/100)

## Solution

Enable the Bash sandbox with network access limited to an allowlist of approved domains, and add sandbox credentials entries with mode deny for the AWS credentials file and GITHUB_TOKEN.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- network isolation
- environment variables

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- MCP
- Bash sandbox
- sandbox credentials

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Enable the Bash sandbox and limit network access to an allowlist of approved domains. | `DOCUMENTATION_BASED_PRACTICE` |
| Add sandbox credentials entries with mode deny for the AWS credentials file and GITHUB_TOKEN. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Configure the sandboxed Bash tool – What the sandbox restricts](https://code.claude.com/docs/en/sandboxing#what-the-sandbox-restricts) (source: references)
- [Claude Code documentation: Configure the sandboxed Bash tool – Protect credentials](https://code.claude.com/docs/en/sandboxing#protect-credentials) (source: references)
- [Claude Code documentation: Configure the sandboxed Bash tool – Network isolation](https://code.claude.com/docs/en/sandboxing#network-isolation) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_009_evidence.json](Question_output/Question_001_015/Question_009/Question_009_evidence.json)
- [Question_009_takeaways.md](Question_output/Question_001_015/Question_009/Question_009_takeaways.md)
- [Question_009_evidence.md](Question_output/Question_001_015/Question_009/Question_009_evidence.md)

# Question 10

## Situation

About 2% of repeated byte-identical ticket-classification requests to one pinned Claude model snapshot return different labels.

Verification: **SUPPORTED** (100/100)

## Solution

Each token is sampled from a probability distribution, so identical requests can still diverge; measure label consistency on an evaluation set, then add labeled examples of borderline tickets to the prompt.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- probability distribution
- sampling
- deterministic

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- constrained output format
- evaluation set
- label consistency
- labeled examples

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Measure how often labels disagree across a representative evaluation set and which ticket types cause it. | `PRACTICAL_GUIDANCE` |
| Use clear label definitions, labeled examples of borderline tickets, and a constrained output format in the prompt. | `DOCUMENTATION_BASED_PRACTICE` |
| Re-measure on the same set to determine whether the change worked. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Increase output consistency](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/increase-consistency) (source: explanation)
- [Claude Platform documentation: Glossary – Temperature](<https://platform.claude.com/docs/en/about-claude/glossary#temperature>) (source: references)
- [Claude Platform documentation: Increase output consistency – Constrain with examples](<https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/increase-consistency#constrain-with-examples>) (source: references)
- [Claude Platform documentation: Using the Messages API – Multiple conversational turns](<https://platform.claude.com/docs/en/build-with-claude/working-with-messages#multiple-conversational-turns>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_010_evidence.json](Question_output/Question_001_015/Question_010/Question_010_evidence.json)
- [Question_010_takeaways.md](Question_output/Question_001_015/Question_010/Question_010_takeaways.md)
- [Question_010_evidence.md](Question_output/Question_001_015/Question_010/Question_010_evidence.md)

# Question 11

## Situation

An engineering organization needs twenty teams to share one approved Claude Code setup and receive updates without copying files by hand.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Package the release skill, two subagents, repository hooks, and MCP server connection as one plugin in a marketplace hosted in a private git repository, then have teams add the marketplace and install the plugin by name using existing git credentials, with updates through marketplace updates or auto-update.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- git repository
- versioned releases

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- Claude Code
- plugin
- skills
- subagents
- hooks
- MCP servers

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Package the components as one plugin, publish it in a marketplace hosted in a private git repository, and have teams add that marketplace and install it | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Plugins – Decide whether you need a plugin](https://code.claude.com/docs/en/plugins#decide-whether-you-need-a-plugin) (source: references)
- [Claude Code documentation: Create a marketplace – Host your marketplace](https://code.claude.com/docs/en/plugin-marketplaces#host-your-marketplace) (source: references)
- [Claude Code documentation: Discover and install plugins – Add a private marketplace](https://code.claude.com/docs/en/discover-plugins#add-a-private-marketplace) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_011_evidence.json](Question_output/Question_001_015/Question_011/Question_011_evidence.json)
- [Question_011_takeaways.md](Question_output/Question_001_015/Question_011/Question_011_takeaways.md)
- [Question_011_evidence.md](Question_output/Question_001_015/Question_011/Question_011_evidence.md)

# Question 12

## Situation

Long pages are saved truncated when the application executes a cut-off tool_use input from a max_tokens response.

Verification: **SUPPORTED** (100/100)

## Solution

Check stop_reason before running tools, treat a final tool_use block in a max_tokens response as incomplete, and retry the request with a higher max_tokens value before running the finished call.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- max_tokens
- stop_reason

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- tool_use
- save_page

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Check stop_reason on every response before running tools, and treat a final tool_use block in a max_tokens response as incomplete rather than executing it. | `ANTHROPIC_RECOMMENDATION` |
| Retry the request with a higher max_tokens value to get the full tool use, then run the complete call. | `DOCUMENTATION_GUIDANCE` |
| For tools with large inputs such as full pages, set max_tokens with enough headroom from the start to make truncation rare. | `PRACTICAL_GUIDANCE` |
| Stream the response when using large max_tokens values on long outputs. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Handling stop reasons – max_tokens](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons#max-tokens) (source: references)
- [Claude Platform documentation: Handling stop reasons – Always check stop_reason](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons#always-check-stop-reason) (source: references)
- [Claude Platform documentation: Handling stop reasons – Handling tool use workflows](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons#handling-tool-use-workflows) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_012_evidence.json](Question_output/Question_001_015/Question_012/Question_012_evidence.json)
- [Question_012_takeaways.md](Question_output/Question_001_015/Question_012/Question_012_takeaways.md)
- [Question_012_evidence.md](Question_output/Question_001_015/Question_012/Question_012_evidence.md)

# Question 13

## Situation

Prohibited identifiers and phrases have reached visitors through automatically published exhibition notes.

Verification: **SUPPORTED** (100/100)

## Solution

Apply deterministic policy checks to generated notes and block prohibited text before visitors receive any response.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- keyword filters
- regular expressions
- text processing

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- None

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Apply deterministic policy checks to generated notes and block prohibited text before visitors receive any response. | `PRACTICAL_GUIDANCE` |
| Maintain and test the checks as the restricted list changes. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Reduce prompt leak – Strategies to reduce prompt leak](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-prompt-leak#strategies-to-reduce-prompt-leak) (source: references)
- [Claude Platform documentation: Mitigate jailbreaks and prompt injections – Continuous monitoring](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks#continuous-monitoring) (source: references)
- [Claude Platform documentation: Mitigate jailbreaks and prompt injections – Advanced: Chain safeguards](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks#advanced-chain-safeguards) (source: references)


## Overall Verification

**FAIL** (55/100): Fields: 5 supported, 0 needing review, 1 unsupported/quotation-not-found; verification status: FAIL; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_013_evidence.json](Question_output/Question_001_015/Question_013/Question_013_evidence.json)
- [Question_013_takeaways.md](Question_output/Question_001_015/Question_013/Question_013_takeaways.md)
- [Question_013_evidence.md](Question_output/Question_001_015/Question_013/Question_013_evidence.md)

# Question 14

## Situation

A team wants Claude to respond to @claude mentions in pull request comments through its GitHub workflows without exposing the API key in the repository.

Verification: **SUPPORTED** (100/100)

## Solution

Run /install-github-app, or add the claude-code-action workflow manually, with the API key stored as a GitHub secret and the workflow triggered by @claude comments.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- GitHub workflows
- GitHub Secrets

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- Claude Code GitHub Actions
- interactive mode
- @claude trigger phrase

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Run /install-github-app, or add the claude-code-action workflow manually, with the API key stored as a GitHub secret and the workflow triggered by @claude comments. | `PRACTICAL_GUIDANCE` |
| Store API keys as GitHub Secrets and reference them in workflows, never in the repository. | `DOCUMENTATION_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Code documentation: Claude Code GitHub Actions – Quick setup](https://code.claude.com/docs/en/github-actions#quick-setup) (source: references)
- [Claude Code documentation: Claude Code GitHub Actions – Interactive and automation modes](https://code.claude.com/docs/en/github-actions#interactive-and-automation-modes) (source: references)
- [Claude Code documentation: Claude Code GitHub Actions – Protect your credentials](https://code.claude.com/docs/en/github-actions#protect-your-credentials) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_014_evidence.json](Question_output/Question_001_015/Question_014/Question_014_evidence.json)
- [Question_014_takeaways.md](Question_output/Question_001_015/Question_014/Question_014_takeaways.md)
- [Question_014_evidence.md](Question_output/Question_001_015/Question_014/Question_014_evidence.md)

# Question 15

## Situation

A Messages API backend needs Claude to access only two read-only tools on a remote MCP server running over Streamable HTTP behind OAuth, without the team implementing an MCP client.

Verification: **SUPPORTED** (100/100)

## Solution

Add the server to the request's mcp_servers with its HTTPS URL and an OAuth token the service obtains and refreshes, and use an mcp_toolset that defaults to disabled and enables only the two tools.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- HTTPS
- OAuth
- allowlist
- Streamable HTTP

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- Messages API
- MCP connector
- MCP client
- mcp_servers
- authorization_token
- mcp_toolset

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Add the server to the request's mcp_servers with its HTTPS URL and an OAuth token the service obtains and refreshes. | `DOCUMENTATION_BASED_PRACTICE` |
| Use an mcp_toolset that sets the default to disabled and enables only the two read-only tools. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: MCP connector – MCP server configuration](https://platform.claude.com/docs/en/agents-and-tools/mcp-connector#mcp-server-configuration) (source: references)
- [Claude Platform documentation: MCP connector – Allowlist: enable only specific tools](https://platform.claude.com/docs/en/agents-and-tools/mcp-connector#allowlist-enable-only-specific-tools) (source: references)
- [Claude Platform documentation: MCP connector – Limitations](https://platform.claude.com/docs/en/agents-and-tools/mcp-connector#limitations) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 3 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_015_evidence.json](Question_output/Question_001_015/Question_015/Question_015_evidence.json)
- [Question_015_takeaways.md](Question_output/Question_001_015/Question_015/Question_015_takeaways.md)
- [Question_015_evidence.md](Question_output/Question_001_015/Question_015/Question_015_evidence.md)

# Question 16

## Situation

A Claude route-planning service pages at the same severity for successfully retried API errors and outages that stop dispatchers working.

Verification: **SUPPORTED** (100/100)

## Solution

Classify failures by operational impact and recoverability, route urgent incidents to on-call paging, and retain lower-severity events in diagnostic logs for later investigation and trend review.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- API error
- 429
- 529
- rate limit
- backoff
- 400 invalid request

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- None

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Combine error type with retry outcome and dispatcher impact to determine each event's response. | `PRACTICAL_GUIDANCE` |
| Review escalation rules as the service changes. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Errors – HTTP errors](https://platform.claude.com/docs/en/api/errors#http-errors) (source: references)
- [Claude Platform documentation: Errors – SDK error types](https://platform.claude.com/docs/en/api/errors#sdk-error-types) (source: references)
- [Claude Platform documentation: Python SDK – Retries](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/python#retries) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_016_evidence.json](Question_output/Question_016_030/Question_016/Question_016_evidence.json)
- [Question_016_takeaways.md](Question_output/Question_016_030/Question_016/Question_016_takeaways.md)
- [Question_016_evidence.md](Question_output/Question_016_030/Question_016/Question_016_evidence.md)

# Question 17

## Situation

Reports confuse which inspection photo shows each transformer defect, and fine gauge labels become illegible after processing.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Introduce each photo with a short text label such as Image 1 and Image 2, ask Claude to refer to those labels when describing each defect, and crop each photo to the relevant gauge or component and resize it within the model's resolution limit before sending.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- downscaling
- maximum native image resolution

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- None

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Introduce each image with a short text label, such as Image 1 and Image 2, so prompts and follow-up turns can refer to them by name. | `ANTHROPIC_RECOMMENDATION` |
| Ask Claude to cite those labels in its findings to make each defect traceable to a specific photo. | `PRACTICAL_GUIDANCE` |
| Crop each photo to the relevant gauge or component and resize it within the model's resolution limit before sending. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Vision – Multiple images](https://platform.claude.com/docs/en/build-with-claude/vision#multiple-images) (source: references)
- [Claude Platform documentation: Vision – Image quality guidance](https://platform.claude.com/docs/en/build-with-claude/vision#image-quality-guidance) (source: references)
- [Claude Platform documentation: Vision – Resolution and token cost](https://platform.claude.com/docs/en/build-with-claude/vision#evaluate-image-size) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_017_evidence.json](Question_output/Question_016_030/Question_017/Question_017_evidence.json)
- [Question_017_takeaways.md](Question_output/Question_016_030/Question_017/Question_017_takeaways.md)
- [Question_017_evidence.md](Question_output/Question_016_030/Question_017/Question_017_evidence.md)

# Question 18

## Situation

A nightly Python audit job reads only the first page of Message Batches, so its report omits batches beyond the limit of 20.

Verification: **SUPPORTED** (100/100)

## Solution

Iterate over the list call with a for loop using the SDK's auto-pagination, or follow has_next_page() and get_next_page() to fetch further pages and include every batch.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- pagination

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- None

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Iterate over the list call with a for loop using the SDK's auto-pagination, or follow has_next_page() and get_next_page(). | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Python SDK – Auto-pagination](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/python#auto-pagination) (source: references)
- [Claude Platform documentation: Python SDK – Message batches](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/python#message-batches) (source: references)
- [Claude Platform documentation: TypeScript SDK – Auto-pagination](<https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/typescript#auto-pagination>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_018_evidence.json](Question_output/Question_016_030/Question_018/Question_018_evidence.json)
- [Question_018_takeaways.md](Question_output/Question_016_030/Question_018/Question_018_takeaways.md)
- [Question_018_evidence.md](Question_output/Question_016_030/Question_018/Question_018_evidence.md)

# Question 19

## Situation

A lost payment-provider response caused a retried charge_card tool call to charge a customer twice, although charges must take effect at most once.

Verification: **SUPPORTED** (100/100)

## Solution

Generate an idempotency key for each intended charge, store its outcome durably, and have retries reuse the key so the stored result is returned.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- idempotency key
- idempotent operations
- unique client request identifier
- retries

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- charge_card tool

Verification: **UNSUPPORTED** (70/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Generate an idempotency key for each intended charge, store its outcome durably, and have retries reuse the key so the stored result is returned. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Amazon Builders' Library: Making retries safe with idempotent APIs](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/) (source: references)
- [Claude Code documentation: Give Claude custom tools – Add tool annotations](<https://code.claude.com/docs/en/agent-sdk/custom-tools#add-tool-annotations>) (source: references)
- [Claude Platform documentation: Python SDK – Retries](<https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/python#retries>) (source: references)

## Overall Verification

**FAIL** (70/100): Fields: 4 supported, 1 needing review, 1 unsupported/quotation-not-found; verification status: FAIL; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_019_evidence.json](Question_output/Question_016_030/Question_019/Question_019_evidence.json)
- [Question_019_takeaways.md](Question_output/Question_016_030/Question_019/Question_019_takeaways.md)
- [Question_019_evidence.md](Question_output/Question_016_030/Question_019/Question_019_evidence.md)

# Question 20

## Situation

Four specialist agents repeat tool calls, exhaust token budgets, and return conflicting figures that the coordinator publishes unchecked.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Strengthen the coordinator to enforce tool and token limits, validate handoff schemas and conflicting claims, and define explicit responsibilities and acceptance rules between specialists before releasing their combined brief.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- delegation
- tool and token limits
- task boundaries
- acceptance rules
- subagent depth
- token budgets
- handoff schemas
- concurrency
- spend

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Give each subagent an objective, an output format, guidance on tools and sources, and clear task boundaries. | `ANTHROPIC_RECOMMENDATION` |
| Enforce tool and token limits, validate each handoff's structure, and compare figures for the same period before anything is published. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Anthropic Engineering: How we built our multi-agent research system – Prompt engineering and evaluations for research agents](https://www.anthropic.com/engineering/multi-agent-research-system#prompt-engineering-and-evaluations-for-research-agents) (source: references)
- [Claude Code documentation: Subagents in the SDK – Cap subagent depth, concurrency, and spend](https://code.claude.com/docs/en/agent-sdk/subagents#cap-subagent-depth-concurrency-and-spend) (source: references)
- [Anthropic Engineering: How we built our multi-agent research system – Production reliability and engineering challenges](<https://www.anthropic.com/engineering/multi-agent-research-system#production-reliability-and-engineering-challenges>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 2 supported, 4 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_020_evidence.json](Question_output/Question_016_030/Question_020/Question_020_evidence.json)
- [Question_020_takeaways.md](Question_output/Question_016_030/Question_020/Question_020_takeaways.md)
- [Question_020_evidence.md](Question_output/Question_016_030/Question_020/Question_020_evidence.md)

# Question 21

## Situation

A warehouse application’s downstream parser requires one raw JSON object per shipment with fixed fields and compatible value types.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Without structured outputs, specify required fields and value types in an explicit JSON schema and require Claude to return only an object matching it.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- JSON
- JSON schema
- value types

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- structured outputs
- output contract

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Specify the required fields and value types in an explicit JSON schema and require only an object matching it. | `DOCUMENTATION_BASED_PRACTICE` |
| Be specific about format and constraints, and say what to do rather than what not to do. | `ANTHROPIC_RECOMMENDATION` |
| Validate each response before use. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Prompting best practices – Control the format of responses](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#control-the-format-of-responses) (source: references)
- [Claude Platform documentation: Prompting best practices – Be clear and direct](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#be-clear-and-direct) (source: references)
- [Claude Platform documentation: Structured outputs – Why use structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#why-use-structured-outputs) (source: references)


## Overall Verification

**FAIL** (70/100): Fields: 3 supported, 2 needing review, 1 unsupported/quotation-not-found; verification status: FAIL; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_021_evidence.json](Question_output/Question_016_030/Question_021/Question_021_evidence.json)
- [Question_021_takeaways.md](Question_output/Question_016_030/Question_021/Question_021_takeaways.md)
- [Question_021_evidence.md](Question_output/Question_016_030/Question_021/Question_021_evidence.md)

# Question 22

## Situation

A Claude assistant accurately extracts maintenance actions from routine equipment notes but mishandles abbreviations and interrupted sentences.

Verification: **SUPPORTED** (100/100)

## Solution

Add the six unusual notes and their reviewed extractions alongside the three routine examples inside example tags, then re-run evaluations on both routine and unusual notes.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- extraction
- evaluations
- regressions

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- Few-shot demonstrations
- example tags
- edge cases

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Include both sides of each reviewed example. | `DOCUMENTATION_BASED_PRACTICE` |
| Use relevant and diverse examples covering edge cases, wrapped in example tags. | `ANTHROPIC_RECOMMENDATION` |
| Keep the routine examples alongside the new ones. | `DOCUMENTATION_BASED_PRACTICE` |
| Re-run evaluations on both routine and unusual notes. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Prompting best practices – Use examples effectively](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#use-examples-effectively) (source: references)
- [Claude Platform documentation: Define success criteria and build evaluations – Eval design principles](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#eval-design-principles) (source: references)
- [Claude Platform documentation: Prompting best practices – Structure prompts with XML tags](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#structure-prompts-with-xml-tags) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_022_evidence.json](Question_output/Question_016_030/Question_022/Question_022_evidence.json)
- [Question_022_takeaways.md](Question_output/Question_016_030/Question_022/Question_022_takeaways.md)
- [Question_022_evidence.md](Question_output/Question_016_030/Question_022/Question_022_evidence.md)

# Question 23

## Situation

A publisher must extract catalog fields from 18,000 archived book descriptions independently every Sunday, with cost as the main concern and results needed by Monday morning.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Submit the catalog requests through the Message Batches API for asynchronous processing at batch pricing, handle each request's result or expiration, match results by custom_id, and resubmit expired or retryable failures.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- asynchronous processing
- custom_id

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- bulk extraction

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Submit the catalog requests through the Message Batches API for asynchronous processing at batch pricing, and handle each request's result or expiration. | `DOCUMENTATION_BASED_PRACTICE` |
| Match results by custom_id and resubmit any expired or retryable failures. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Batch processing – How the Message Batches API works](https://platform.claude.com/docs/en/build-with-claude/batch-processing#how-the-message-batches-api-works) (source: references)
- [Claude Platform documentation: Batch processing – Pricing](https://platform.claude.com/docs/en/build-with-claude/batch-processing#pricing) (source: references)
- [Claude Platform documentation: Batch processing – Retrieving batch results](https://platform.claude.com/docs/en/build-with-claude/batch-processing#retrieving-batch-results) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_023_evidence.json](Question_output/Question_016_030/Question_023/Question_023_evidence.json)
- [Question_023_takeaways.md](Question_output/Question_016_030/Question_023/Question_023_takeaways.md)
- [Question_023_evidence.md](Question_output/Question_016_030/Question_023/Question_023_evidence.md)

# Question 24

## Situation

An analysis service's requests are rejected because its manual extended thinking budget exceeds max_tokens, and estimates based on visible answer text understate its bill.

Verification: **SUPPORTED** (100/100)

## Solution

Set budget_tokens to at least 1,024 and below max_tokens, leaving room for the final answer text, and include current-turn thinking tokens billed as output tokens in cost estimates.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- context window
- output tokens

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Agentic Engineering Concepts

- manual extended thinking
- budget_tokens
- thinking tokens
- max_tokens

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Set max_tokens above budget_tokens, leaving room for the final response, or lower budget_tokens below max_tokens. | `DOCUMENTATION_GUIDANCE` |
| Include current-turn thinking tokens in cost estimates. | `PRACTICAL_GUIDANCE` |
| Use usage data from each response for forecasting. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Extended thinking – Budget rules and tuning](https://platform.claude.com/docs/en/build-with-claude/extended-thinking#budget-rules-and-tuning) (source: references)
- [Claude Platform documentation: Building with thinking – Thinking and the context window](https://platform.claude.com/docs/en/build-with-claude/thinking#thinking-and-the-context-window) (source: references)
- [Claude Platform documentation: Building with thinking – How thinking works](https://platform.claude.com/docs/en/build-with-claude/thinking#how-thinking-works) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_024_evidence.json](Question_output/Question_016_030/Question_024/Question_024_evidence.json)
- [Question_024_takeaways.md](Question_output/Question_016_030/Question_024/Question_024_takeaways.md)
- [Question_024_evidence.md](Question_output/Question_016_030/Question_024/Question_024_evidence.md)

# Question 25

## Situation

A hardcoded table of model token limits and supported server tools becomes outdated when new models are released, causing rejected requests.

Verification: **SUPPORTED** (100/100)

## Solution

Query the Models API at run time and read each model's max_input_tokens, max_tokens, and capabilities object, including server_tools support, to determine which features to enable.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- token limits
- model IDs

Verification: **NEEDS_HUMAN_REVIEW** (75/100)

## Agentic Engineering Concepts

- Models API
- capabilities object
- server_tools
- web search
- code execution

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Query the Models API and read each model's max_input_tokens, max_tokens, and capabilities object to decide which features to enable. | `DOCUMENTATION_GUIDANCE` |
| Read fields like line from the API rather than inferring them from model IDs. | `ANTHROPIC_RECOMMENDATION` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Models overview – Using the Models API](https://platform.claude.com/docs/en/about-claude/models/overview#using-the-models-api) (source: references)
- [Claude Platform documentation: Models overview – Compare models](<https://platform.claude.com/docs/en/about-claude/models/overview#latest-models-comparison>) (source: references)
- [Claude Platform documentation: Choosing the right model – Establish key criteria](<https://platform.claude.com/docs/en/about-claude/models/choosing-a-model#establish-key-criteria>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (75/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_025_evidence.json](Question_output/Question_016_030/Question_025/Question_025_evidence.json)
- [Question_025_takeaways.md](Question_output/Question_016_030/Question_025/Question_025_takeaways.md)
- [Question_025_evidence.md](Question_output/Question_016_030/Question_025/Question_025_evidence.md)

# Question 26

## Situation

A central inventory service must serve Claude clients across offices over a network, authenticate users through the corporate identity provider, and work with standard HTTP infrastructure.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Deploy the server with the Streamable HTTP transport on a single MCP endpoint, protect it with the MCP OAuth authorization flow, and validate Origin headers.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- HTTP POST and GET
- OAuth-based flow
- DNS rebinding attacks

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- MCP
- MCP endpoint
- MCP OAuth authorization flow

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Deploy the server with the Streamable HTTP transport on a single MCP endpoint. | `DOCUMENTATION_BASED_PRACTICE` |
| Protect it with the MCP OAuth authorization flow. | `DOCUMENTATION_BASED_PRACTICE` |
| Validate Origin headers. | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Model Context Protocol: Transports – Streamable HTTP](https://modelcontextprotocol.io/specification/2025-11-25/basic/transports#streamable-http) (source: references)
- [Model Context Protocol: Authorization – Overview](https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization#overview) (source: references)
- [Model Context Protocol: Authorization – Authorization Server Discovery](https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization#authorization-server-discovery) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 2 supported, 4 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_026_evidence.json](Question_output/Question_016_030/Question_026/Question_026_evidence.json)
- [Question_026_takeaways.md](Question_output/Question_016_030/Question_026/Question_026_takeaways.md)
- [Question_026_evidence.md](Question_output/Question_016_030/Question_026/Question_026_evidence.md)

# Question 27

## Situation

A design platform's MCP server needs a template choice, project title, and sometimes a third-party asset service API key while create_project is running, but Claude knows none of them when calling the tool.

Verification: **UNSUPPORTED** (70/100)

## Solution

Use form mode elicitation with a requested schema for the template choice and project title while the tool is running, and use URL mode elicitation to send the user to a secure HTTPS page to enter the API key for storage bound to their identity.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- API key
- schema
- HTTPS

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- MCP server
- create_project
- form mode elicitation
- URL mode elicitation
- model context
- MCP client

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use form mode elicitation with a requested schema to ask the user for the template choice and the project title while the tool is running. | `DOCUMENTATION_GUIDANCE` |
| Use URL mode elicitation to send the user to a secure HTTPS page where they enter the API key, which the server then stores bound to their identity. | `DOCUMENTATION_GUIDANCE` |
| Servers must not use form mode for sensitive information such as passwords, API keys, or access tokens, and must use URL mode instead. | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Model Context Protocol: Elicitation – User Interaction Model](https://modelcontextprotocol.io/specification/2025-11-25/client/elicitation#user-interaction-model) (source: references)
- [Model Context Protocol: Elicitation – URL Mode Elicitation for Sensitive Data](https://modelcontextprotocol.io/specification/2025-11-25/client/elicitation#url-mode-elicitation-for-sensitive-data) (source: references)
- [Model Context Protocol: Elicitation – Form Mode Security](https://modelcontextprotocol.io/specification/2025-11-25/client/elicitation#form-mode-security) (source: references)


## Overall Verification

**FAIL** (70/100): Fields: 3 supported, 2 needing review, 1 unsupported/quotation-not-found; verification status: FAIL; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_027_evidence.json](Question_output/Question_016_030/Question_027/Question_027_evidence.json)
- [Question_027_takeaways.md](Question_output/Question_016_030/Question_027/Question_027_takeaways.md)
- [Question_027_evidence.md](Question_output/Question_016_030/Question_027/Question_027_evidence.md)

# Question 28

## Situation

A claims service on Claude Opus 5.5 receives 400 errors before generation and needs reasoning followed by a schema-conformant approve_claim call.

Verification: **SUPPORTED** (100/100)

## Solution

Remove temperature, set tool_choice to auto, enable strict tool use on approve_claim, and prompt Claude when to call the tool after reasoning.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- schema-conformant

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- tool_choice
- strict tool use
- Forced tool use

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Remove the temperature setting. | `DOCUMENTATION_BASED_PRACTICE` |
| Steer behavior that depended on low temperature through the prompt and validate it in code. | `PRACTICAL_GUIDANCE` |
| Use tool_choice auto with strict tool use or structured outputs. | `DOCUMENTATION_GUIDANCE` |
| State in the prompt when Claude should call approve_claim after reasoning. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Building with thinking – Sampling parameters](https://platform.claude.com/docs/en/build-with-claude/thinking#sampling-parameters) (source: references)
- [Claude Platform documentation: Building with thinking – Response prefill and forced tool use](https://platform.claude.com/docs/en/build-with-claude/thinking#response-prefill-and-forced-tool-use) (source: references)
- [Claude Platform documentation: Errors – Forced tool use not supported](https://platform.claude.com/docs/en/api/errors#forced-tool-use-not-supported) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_028_evidence.json](Question_output/Question_016_030/Question_028/Question_028_evidence.json)
- [Question_028_takeaways.md](Question_output/Question_016_030/Question_028/Question_028_takeaways.md)
- [Question_028_evidence.md](Question_output/Question_016_030/Question_028/Question_028_evidence.md)

# Question 29

## Situation

Every request from a Claude summarization service fails with HTTP 400 invalid_request_error and a workspace API usage limits message.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Treat the failures as a workspace spend limit and have an administrator raise or remove the limit from the Console's Billing page.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- HTTP 400
- invalid_request_error
- malformed requests

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- None

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Raise or remove the workspace spend limit from the Billing page to restore access sooner. | `DOCUMENTATION_GUIDANCE` |
| Read the error type and message before changing code. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Rate limits – Setting your own spend limit](https://platform.claude.com/docs/en/api/rate-limits#setting-your-own-spend-limit) (source: references)
- [Claude Platform documentation: Errors – HTTP errors](https://platform.claude.com/docs/en/api/errors#http-errors) (source: references)
- [Claude Platform documentation: Rate limits – Reaching your spend cap](https://platform.claude.com/docs/en/api/rate-limits#reaching-your-spend-cap) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_029_evidence.json](Question_output/Question_016_030/Question_029/Question_029_evidence.json)
- [Question_029_takeaways.md](Question_output/Question_016_030/Question_029/Question_029_takeaways.md)
- [Question_029_evidence.md](Question_output/Question_016_030/Question_029/Question_029_evidence.md)

# Question 30

## Situation

Tariff page fetches fail with url_not_allowed errors, and long pages consume much of the context when they load.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Include the tariff page URLs in the user message, as web fetch only fetches URLs already seen in user messages or tool results, and set max_content_tokens to cap long pages.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- URLs
- truncating long pages

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- server-side web fetch tool
- user messages
- client tool results
- system prompt
- max_content_tokens
- context

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Include the tariff page URLs in the user message. | `DOCUMENTATION_GUIDANCE` |
| Set max_content_tokens to cap long pages. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Web fetch tool – URL validation](https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-fetch-tool#url-validation) (source: references)
- [Claude Platform documentation: Web fetch tool – Content limits](https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-fetch-tool#content-limits) (source: references)
- [Claude Platform documentation: Web fetch tool – Max uses](<https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-fetch-tool#max-uses>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 2 supported, 4 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_030_evidence.json](Question_output/Question_016_030/Question_030/Question_030_evidence.json)
- [Question_030_takeaways.md](Question_output/Question_016_030/Question_030/Question_030_takeaways.md)
- [Question_030_evidence.md](Question_output/Question_016_030/Question_030/Question_030_evidence.md)

# Question 31

## Situation

A release skill must run only when explicitly commanded, while a dependency-audit skill's extensive file exploration must stay out of the main conversation context.

Verification: **SUPPORTED** (100/100)

## Solution

Set disable-model-invocation to true in the release skill's frontmatter and add context: fork to the audit skill's frontmatter so it runs in a separate subagent that neither sees nor fills the main conversation history.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- frontmatter

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (0/100)

## Agentic Engineering Concepts

- skills
- subagent
- conversation history
- main context

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Set disable-model-invocation to true for workflows with side effects or timing a person should control. | `DOCUMENTATION_GUIDANCE` |
| Ensure the audit skill's instructions stand on their own. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Extend Claude with skills – Control who invokes a skill](https://code.claude.com/docs/en/skills#control-who-invokes-a-skill) (source: references)
- [Claude Code documentation: Extend Claude with skills – Run skills in a subagent](https://code.claude.com/docs/en/skills#run-skills-in-a-subagent) (source: references)
- [Claude Code documentation: Extend Claude with skills – Frontmatter reference](https://code.claude.com/docs/en/skills#frontmatter-reference) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (0/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_031_evidence.json](Question_output/Question_031_045/Question_031/Question_031_evidence.json)
- [Question_031_takeaways.md](Question_output/Question_031_045/Question_031/Question_031_takeaways.md)
- [Question_031_evidence.md](Question_output/Question_031_045/Question_031/Question_031_evidence.md)

# Question 32

## Situation

Conflicting rules cause Claude to omit explanations for failed checks or write long all-pass reports.

Verification: **SUPPORTED** (100/100)

## Solution

Rewrite the rules as one conditional instruction: a single line for each passed check, and a detailed explanation only for checks that failed, explaining why.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- conditional instruction

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- output and its constraints

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Be clear and direct and specific about the desired output and its constraints. | `ANTHROPIC_RECOMMENDATION` |
| Explain why the format matters so Claude can apply it consistently. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Prompting best practices – Be clear and direct](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#be-clear-and-direct) (source: references)
- [Claude Platform documentation: Prompting best practices – Add context to improve performance](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#add-context-to-improve-performance) (source: references)
- [Claude Platform documentation: Prompting best practices – Communication style and verbosity](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#communication-style-and-verbosity) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 3 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_032_evidence.json](Question_output/Question_031_045/Question_032/Question_032_evidence.json)
- [Question_032_takeaways.md](Question_output/Question_031_045/Question_032/Question_032_takeaways.md)
- [Question_032_evidence.md](Question_output/Question_031_045/Question_032/Question_032_evidence.md)

# Question 33

## Situation

Claude Code can write secrets copied from logs to configuration files before a PostToolUse secret scanner runs.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Use a PreToolUse hook on Write and Edit to scan proposed content and block matches with exit code 2 and a reason on stderr, or a deny decision.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- exit code 2
- stderr
- JSON

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- PostToolUse
- PreToolUse
- Write
- Edit
- permissionDecision
- permissionDecisionReason

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Move the scanner to a PreToolUse hook on Write and Edit that checks the proposed content and blocks matches by exiting with code 2 and a reason on stderr, or with a deny decision. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Hooks reference – Exit code 2 behavior per event](https://code.claude.com/docs/en/hooks#exit-code-2-behavior-per-event) (source: references)
- [Claude Code documentation: Hooks reference – PreToolUse decision control](https://code.claude.com/docs/en/hooks#pretooluse-decision-control) (source: references)
- [Claude Code documentation: Hooks reference – PostToolUse decision control](https://code.claude.com/docs/en/hooks#posttooluse-decision-control) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 2 supported, 4 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_033_evidence.json](Question_output/Question_031_045/Question_033/Question_033_evidence.json)
- [Question_033_takeaways.md](Question_output/Question_031_045/Question_033/Question_033_takeaways.md)
- [Question_033_evidence.md](Question_output/Question_031_045/Question_033/Question_033_evidence.md)

# Question 34

## Situation

A support-desk app using the Claude Agent SDK needs screenshots, follow-up details during a run, and interruption within the same continuing session.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Switch to streaming input mode, passing an async generator of messages to query, to support images, queued messages, and interrupts in a persistent session.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- async generator

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- streaming input mode
- persistent, interactive session
- conversation context across turns

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use streaming input mode. | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Streaming Input – Streaming Input Mode (Recommended)](https://code.claude.com/docs/en/agent-sdk/streaming-vs-single-mode#streaming-input-mode-recommended) (source: references)
- [Claude Code documentation: Streaming Input – Limitations](<https://code.claude.com/docs/en/agent-sdk/streaming-vs-single-mode#limitations>) (source: references)
- [Claude Code documentation: Streaming Input – When to Use Single Message Input](<https://code.claude.com/docs/en/agent-sdk/streaming-vs-single-mode#when-to-use-single-message-input>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_034_evidence.json](Question_output/Question_031_045/Question_034/Question_034_evidence.json)
- [Question_034_takeaways.md](Question_output/Question_031_045/Question_034/Question_034_takeaways.md)
- [Question_034_evidence.md](Question_output/Question_031_045/Question_034/Question_034_evidence.md)

# Question 35

## Situation

A coding agent migrating a large application across fresh context windows repeats work and can leave broken code for later sessions.

Verification: **SUPPORTED** (100/100)

## Solution

Have the agent work on one feature at a time, commit to git with descriptive messages, and update a progress file that the next session reads first.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- git

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- long-running agents
- progress file
- context window

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Work on one feature at a time, commit to git with descriptive messages, and update a progress file that the next session reads first. | `ANTHROPIC_RECOMMENDATION` |
| Review progress notes, tests, and git logs at the start of each fresh context window. | `DOCUMENTATION_GUIDANCE_AND_ANTHROPIC_RECOMMENDATION` |
| Commit after each feature. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Anthropic Engineering: Effective harnesses for long-running agents – Incremental progress](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents#incremental-progress) (source: references)
- [Anthropic Engineering: Effective harnesses for long-running agents – Getting up to speed](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents#getting-up-to-speed) (source: references)
- [Claude Platform documentation: Prompting best practices – Workflows across multiple context windows](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#workflows-across-multiple-context-windows) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_035_evidence.json](Question_output/Question_031_045/Question_035/Question_035_evidence.json)
- [Question_035_takeaways.md](Question_output/Question_031_045/Question_035/Question_035_takeaways.md)
- [Question_035_evidence.md](Question_output/Question_031_045/Question_035/Question_035_evidence.md)

# Question 36

## Situation

A security team's single Claude review pass sometimes misses vulnerabilities that a second reading catches.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Use parallelization by voting: run several independent reviews of the same change with different prompts, then flag the change based on how many reviews report a problem.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- Parallelization by voting

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Tune the vote threshold to balance missed issues against false positives. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Anthropic Engineering: Building effective agents – Workflow: Parallelization](https://www.anthropic.com/engineering/building-effective-agents#workflow-parallelization) (source: references)
- [Anthropic Engineering: Building effective agents – Workflow: Routing](<https://www.anthropic.com/engineering/building-effective-agents#workflow-routing>) (source: references)
- [Anthropic Engineering: Building effective agents – Combining and customizing these patterns](<https://www.anthropic.com/engineering/building-effective-agents#combining-and-customizing-these-patterns>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_036_evidence.json](Question_output/Question_031_045/Question_036/Question_036_evidence.json)
- [Question_036_takeaways.md](Question_output/Question_031_045/Question_036/Question_036_takeaways.md)
- [Question_036_evidence.md](Question_output/Question_031_045/Question_036/Question_036_evidence.md)

# Question 37

## Situation

A medical application under Zero Data Retention repeatedly analyzes the same small PDF during short clinician sessions.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Send the PDF inline as a base64 document block in each Messages request, which is ZDR-eligible, and keep the Files API out of this workflow.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- base64

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- Prompt caching

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Send the PDF inline as a base64 document block in each Messages request and keep the Files API out of this workflow. | `DOCUMENTATION_BASED_PRACTICE` |
| Use prompt caching to reduce repeated processing cost if it becomes significant. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: API and data retention – Feature eligibility](https://platform.claude.com/docs/en/manage-claude/api-and-data-retention#feature-eligibility) (source: references)
- [Claude Platform documentation: Files API – File lifecycle](https://platform.claude.com/docs/en/build-with-claude/files#data-retention) (source: references)
- [Claude Platform documentation: PDF support – Option 2: Base64-encoded PDF document](https://platform.claude.com/docs/en/build-with-claude/pdf-support#option-2-base64-encoded-pdf-document) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_037_evidence.json](Question_output/Question_031_045/Question_037/Question_037_evidence.json)
- [Question_037_takeaways.md](Question_output/Question_031_045/Question_037/Question_037_takeaways.md)
- [Question_037_evidence.md](Question_output/Question_031_045/Question_037/Question_037_evidence.md)

# Question 38

## Situation

A claims workflow's same-conversation confirmation repeatedly agrees with a draft coverage decision despite missed policy exceptions.

Verification: **SUPPORTED** (100/100)

## Solution

Run a separate review call with the policy, the draft, and a checklist of exceptions, asking for any unsupported conclusions.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Verification: **NEEDS_HUMAN_REVIEW** (0/100)

## Agentic Engineering Concepts

- evaluator-optimizer pattern
- iterative refinement

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Run a separate review call with the policy, the draft, and a checklist of exceptions, asking for any unsupported conclusions. | `PRACTICAL_GUIDANCE` |
| Use a checklist of known exceptions to make the review concrete and testable against cases already found. | `PRACTICAL_GUIDANCE` |
| Separate drafting from review so each prompt can be tuned on its own. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Anthropic Engineering: Building effective agents – Workflow: Evaluator-optimizer](https://www.anthropic.com/engineering/building-effective-agents#workflow-evaluator-optimizer) (source: references)
- [Claude Platform documentation: Reduce hallucinations – Advanced techniques](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations#advanced-techniques) (source: references)
- [Claude Platform documentation: Prompting best practices – Chain complex prompts](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#chain-complex-prompts) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (0/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_038_evidence.json](Question_output/Question_031_045/Question_038/Question_038_evidence.json)
- [Question_038_takeaways.md](Question_output/Question_031_045/Question_038/Question_038_takeaways.md)
- [Question_038_evidence.md](Question_output/Question_031_045/Question_038/Question_038_evidence.md)

# Question 39

## Situation

A multi-tenant agent uses a shared long-lived service token with access to all accounts and forwards it to the downstream ledger API.

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Solution

Use OAuth to issue each employee short-lived tokens scoped to needed finance actions and bound to the MCP server as audience, stop passing client tokens through, and obtain server credentials for the ledger API.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- OAuth
- least privilege
- audience claim
- confused deputy problem

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- MCP authorization
- Token passthrough

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use OAuth to issue each employee short-lived tokens scoped to needed finance actions and bound to the MCP server as audience, and stop passing tokens through. | `DOCUMENTATION_BASED_PRACTICE` |
| Request scopes with least privilege. | `DOCUMENTATION_GUIDANCE` |
| Verify that tokens were issued for the server using the audience claim. | `PRACTICAL_GUIDANCE` |
| Obtain server credentials for the ledger API. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Model Context Protocol: Authorization – Access Token Privilege Restriction](https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization#access-token-privilege-restriction) (source: references)
- [Model Context Protocol: Authorization – Token Theft](https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization#token-theft) (source: references)
- [Model Context Protocol: Authorization – Scope Selection Strategy](https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization#scope-selection-strategy) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 3 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_039_evidence.json](Question_output/Question_031_045/Question_039/Question_039_evidence.json)
- [Question_039_takeaways.md](Question_output/Question_031_045/Question_039/Question_039_takeaways.md)
- [Question_039_evidence.md](Question_output/Question_031_045/Question_039/Question_039_evidence.md)

# Question 40

## Situation

A Python service rebuilds Claude's assistant turn from only text and tool_use blocks, causing follow-up requests to fail with a 400 invalid_request_error.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Send the assistant turn back exactly as received, including each thinking and redacted_thinking block, followed by the user message with the tool results.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- Python
- 400 invalid_request_error

Verification: **UNSUPPORTED** (70/100)

## Agentic Engineering Concepts

- client tools
- tool_use blocks
- thinking blocks
- redacted_thinking blocks
- tool results

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Pass thinking blocks back complete and unmodified with the tool_use blocks they accompanied. | `DOCUMENTATION_BASED_PRACTICE` |
| Applications that filter blocks by type should keep both thinking types. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Errors – Thinking blocks cannot be modified](https://platform.claude.com/docs/en/api/errors#thinking-blocks-cannot-be-modified) (source: references)
- [Claude Platform documentation: Building with thinking – Preserving thinking blocks](https://platform.claude.com/docs/en/build-with-claude/thinking#preserving-thinking-blocks) (source: references)
- [Claude Platform documentation: Building with thinking – Thinking with tool use](https://platform.claude.com/docs/en/build-with-claude/thinking#thinking-with-tool-use) (source: references)


## Overall Verification

**FAIL** (70/100): Fields: 3 supported, 2 needing review, 1 unsupported/quotation-not-found; verification status: FAIL; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_040_evidence.json](Question_output/Question_031_045/Question_040/Question_040_evidence.json)
- [Question_040_takeaways.md](Question_output/Question_031_045/Question_040/Question_040_takeaways.md)
- [Question_040_evidence.md](Question_output/Question_031_045/Question_040/Question_040_evidence.md)

# Question 41

## Situation

A support assistant returns accurate answers from plain-text knowledge-base articles, but reviewers cannot trace each claim to its source URL.

Verification: **SUPPORTED** (98/100)

## Solution

Return each article from search_kb as a search_result block with its URL as source, a title, and text content, with citations enabled for each result.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- plain text
- URL
- array of text content

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Agentic Engineering Concepts

- search_kb
- tool results
- search_result
- retrieval-augmented applications
- citations
- search_result_location

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Return each article from search_kb as a search_result block with its URL as source, a title, and text content, with citations enabled for those results. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Search results – Method 1: Search results from tool calls](https://platform.claude.com/docs/en/build-with-claude/search-results#method-1-search-results-from-tool-calls) (source: references)
- [Claude Platform documentation: Search results – Citation control](https://platform.claude.com/docs/en/build-with-claude/search-results#citation-control) (source: references)
- [Claude Platform documentation: Search results – Claude's response with citations](https://platform.claude.com/docs/en/build-with-claude/search-results#claudes-response-with-citations) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_041_evidence.json](Question_output/Question_031_045/Question_041/Question_041_evidence.json)
- [Question_041_takeaways.md](Question_output/Question_031_045/Question_041/Question_041_takeaways.md)
- [Question_041_evidence.md](Question_output/Question_031_045/Question_041/Question_041_evidence.md)

# Question 42

## Situation

An analyst wants Claude to explore an alternative root-cause hypothesis from the current point while keeping the original line of investigation available to resume later.

Verification: **SUPPORTED** (100/100)

## Solution

Resume the saved session with fork_session enabled, capture the fork's new session ID from the result message, store it alongside the original, and resume either ID later as needed.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- session ID
- file checkpointing

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Agentic Engineering Concepts

- Claude Agent SDK
- fork_session
- Forking

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use file checkpointing if file edits also need to be reverted. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Work with sessions – Fork to explore alternatives](https://code.claude.com/docs/en/agent-sdk/sessions#fork-to-explore-alternatives) (source: references)
- [Claude Code documentation: Work with sessions – Resume by ID](https://code.claude.com/docs/en/agent-sdk/sessions#resume-by-id) (source: references)
- [Claude Code documentation: Work with sessions – Continue, resume, and fork](https://code.claude.com/docs/en/agent-sdk/sessions#continue-resume-and-fork) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_042_evidence.json](Question_output/Question_031_045/Question_042/Question_042_evidence.json)
- [Question_042_takeaways.md](Question_output/Question_031_045/Question_042/Question_042_takeaways.md)
- [Question_042_evidence.md](Question_output/Question_031_045/Question_042/Question_042_evidence.md)

# Question 43

## Situation

A fraud-review service experiences slow first-request response starts after deployments and quiet periods despite caching its 40,000-token system prompt and tool definitions.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

At startup and at intervals within the cache TTL, send a request with max_tokens set to 0 and an explicit cache breakpoint on the last block shared with later requests in the system prompt and tool definitions.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- Cache pre-warming
- cache TTL
- cache-miss penalty

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- None

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| At startup and at intervals within the cache TTL, send a request with max_tokens set to 0 and an explicit cache breakpoint on the shared system prompt and tool definitions. | `DOCUMENTATION_BASED_PRACTICE` |
| Place the breakpoint on the last block shared with later requests, rather than on the placeholder user message. | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Prompt caching – How it works](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#how-it-works) (source: references)
- [Claude Platform documentation: Prompt caching – Limitations](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#limitations) (source: references)
- [Claude Platform documentation: Prompt caching – Typical usage pattern](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#typical-usage-pattern) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (75/100): Fields: 3 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_043_evidence.json](Question_output/Question_031_045/Question_043/Question_043_evidence.json)
- [Question_043_takeaways.md](Question_output/Question_031_045/Question_043/Question_043_takeaways.md)
- [Question_043_evidence.md](Question_output/Question_031_045/Question_043/Question_043_evidence.md)

# Question 44

## Situation

After an operations agent’s model was upgraded based on public coding benchmarks without task-specific tests, some valid business requests called different tools and two refunds entered the wrong workflow.

Verification: **SUPPORTED** (100/100)

## Solution

Before promotion, run a task-specific evaluation of tool selection and argument accuracy on representative requests for both models and compare failures.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- public coding benchmarks
- edge-case handling

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Agentic Engineering Concepts

- tool selection
- argument accuracy
- task-specific evaluation

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Create benchmark tests specific to the use case, test with actual prompts and data, and compare accuracy and edge-case handling across models. | `ANTHROPIC_RECOMMENDATION` |
| Evaluate representative requests with expected tool choices and arguments for both the current and candidate model. | `DOCUMENTATION_BASED_PRACTICE` |
| Use a staged rollout after the evaluation as a further check against surprises in production. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Choosing the right model – Decide whether to upgrade or change models](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model#decide-whether-to-upgrade-or-change-models) (source: references)
- [Claude Platform documentation: Define success criteria and build evaluations – Build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#build-evaluations) (source: references)
- [Anthropic Engineering: Writing effective tools for AI agents—using AI agents](https://www.anthropic.com/engineering/writing-tools-for-agents) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 3 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_044_evidence.json](Question_output/Question_031_045/Question_044/Question_044_evidence.json)
- [Question_044_takeaways.md](Question_output/Question_031_045/Question_044/Question_044_takeaways.md)
- [Question_044_evidence.md](Question_output/Question_031_045/Question_044/Question_044_evidence.md)

# Question 45

## Situation

Cache reads on the conversation history are much lower than expected when tool_choice changes during a long conversation despite stable tool definitions and system prompt.

Verification: **SUPPORTED** (100/100)

## Solution

Keep tool_choice constant across the conversation and steer tool use through prompt guidance in the messages, as changing tool_choice invalidates cached message blocks.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- cache
- cache hits

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- tool_choice
- tool definitions
- system prompt
- prompt guidance

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Keep tool_choice constant across the conversation and steer tool use through prompt guidance in the messages. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Prompt caching – What invalidates the cache](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#what-invalidates-the-cache) (source: references)
- [Claude Platform documentation: Prompt caching – Structuring your prompt](<https://platform.claude.com/docs/en/build-with-claude/prompt-caching#structuring-your-prompt>) (source: references)
- [Claude Platform documentation: Prompt caching – Tracking cache performance](<https://platform.claude.com/docs/en/build-with-claude/prompt-caching#tracking-cache-performance>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_045_evidence.json](Question_output/Question_031_045/Question_045/Question_045_evidence.json)
- [Question_045_takeaways.md](Question_output/Question_031_045/Question_045/Question_045_takeaways.md)
- [Question_045_evidence.md](Question_output/Question_031_045/Question_045/Question_045_evidence.md)

# Question 46

## Situation

Pricing an order requires the customer's account tier from lookup_customer, so requesting both tools at once produces wrong order results.

Verification: **SUPPORTED** (100/100)

## Solution

Set disable_parallel_tool_use to true inside the tool_choice object so Claude calls at most one tool per response and sees each result first.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- tool_choice
- disable_parallel_tool_use
- Parallel tool use
- Sequencing dependent calls

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Set disable_parallel_tool_use to true inside the tool_choice object. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Parallel tool use – Disable parallel tool use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/parallel-tool-use#disable-parallel-tool-use) (source: references)
- [Claude Platform documentation: Parallel tool use – At most one tool call](https://platform.claude.com/docs/en/agents-and-tools/tool-use/parallel-tool-use#at-most-one-tool-call) (source: references)
- [Claude Platform documentation: Parallel tool use – Execution semantics](<https://platform.claude.com/docs/en/agents-and-tools/tool-use/parallel-tool-use#execution-semantics>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_046_evidence.json](Question_output/Question_046_053/Question_046/Question_046_evidence.json)
- [Question_046_takeaways.md](Question_output/Question_046_053/Question_046/Question_046_takeaways.md)
- [Question_046_evidence.md](Question_output/Question_046_053/Question_046/Question_046_evidence.md)

# Question 47

## Situation

A streaming-media service needs twelve topic labels for about two million short programme descriptions weekly, with responses within a second and cost per classification a concern.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Choose a smaller, faster Claude model that meets classification-quality checks and the workload's end-to-end latency and per-request cost targets at the expected weekly volume.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- classification-quality checks
- labeled sample
- classification
- end-to-end latency

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- None

Historical verification of previous classification: Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| If the smaller model meets the quality bar at the required latency and cost, choose it; otherwise, compare larger models or adjust effort. | `PRACTICAL_GUIDANCE` |
| Make the decision for the specific workload rather than assuming smaller always wins. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Links

- [Claude Platform documentation: Choosing the right model – Option 1: Start efficiency-first](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model#option-1-start-efficiency-first) (source: references)
- [Claude Platform documentation: Choosing the right model – Model selection matrix](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model#model-selection-matrix) (source: references)
- [Claude Platform documentation: Define success criteria and build evaluations – Define your success criteria](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#define-your-success-criteria) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 3 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_047_evidence.json](Question_output/Question_046_053/Question_047/Question_047_evidence.json)
- [Question_047_takeaways.md](Question_output/Question_046_053/Question_047/Question_047_takeaways.md)
- [Question_047_evidence.md](Question_output/Question_046_053/Question_047/Question_047_evidence.md)

# Question 48

## Situation

A producer fills an unbounded asyncio queue faster than a slow browser connection drains it, causing memory growth and streams to continue after users close the page.

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Solution

Use a bounded asyncio.Queue so the producer waits when it is full, and close the Claude stream when the browser disconnects.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- backpressure
- asyncio.Queue
- unbounded queue

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- stream

Verification: **UNSUPPORTED** (65/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use a bounded asyncio.Queue so the producer waits when it is full. | `DOCUMENTATION_BASED_PRACTICE` |
| Close the Claude stream when the browser disconnects. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Python documentation: asyncio Queues](https://docs.python.org/3/library/asyncio-queue.html) (source: references)
- [Claude Platform documentation: Python SDK – Streaming helpers](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/python#streaming-helpers) (source: references)
- [Claude Platform documentation: Streaming messages – Streaming with SDKs](https://platform.claude.com/docs/en/build-with-claude/streaming#streaming-with-sdks) (source: references)


## Overall Verification

**FAIL** (65/100): Fields: 3 supported, 2 needing review, 1 unsupported/quotation-not-found; verification status: FAIL; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_048_evidence.json](Question_output/Question_046_053/Question_048/Question_048_evidence.json)
- [Question_048_takeaways.md](Question_output/Question_046_053/Question_048/Question_048_takeaways.md)
- [Question_048_evidence.md](Question_output/Question_046_053/Question_048/Question_048_evidence.md)

# Question 49

## Situation

During a traffic surge, 529 overloaded errors and SDK retries filled worker threads and slowed the checkout page.

Verification: **SUPPORTED** (100/100)

## Solution

Wrap the Claude call in a circuit breaker that opens after repeated overload errors, lower max_retries on this interactive path, and show a fallback while the breaker is open.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- circuit breaker
- exponential backoff
- worker threads

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- max_retries
- fallback

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Wrap the Claude call in a circuit breaker that opens after repeated overload errors. | `PRACTICAL_GUIDANCE` |
| Lower max_retries on this interactive path. | `PRACTICAL_GUIDANCE` |
| Show a fallback while the breaker is open. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Errors – HTTP errors](https://platform.claude.com/docs/en/api/errors#http-errors) (source: references)
- [Claude Platform documentation: TypeScript SDK – Retries](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/typescript#retries) (source: references)
- [Claude Platform documentation: Batch processing – How the Message Batches API works](<https://platform.claude.com/docs/en/build-with-claude/batch-processing#how-the-message-batches-api-works>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_049_evidence.json](Question_output/Question_046_053/Question_049/Question_049_evidence.json)
- [Question_049_takeaways.md](Question_output/Question_046_053/Question_049/Question_049_takeaways.md)
- [Question_049_evidence.md](Question_output/Question_046_053/Question_049/Question_049_evidence.md)

# Question 50

## Situation

A team building semantic search over 200,000 product manuals plans to generate manual-chunk embeddings through a Claude API endpoint.

Verification: **SUPPORTED** (100/100)

## Solution

Use a dedicated embeddings provider such as Voyage AI to embed manual chunks, retrieve the most relevant passages for each question, and send those passages to Claude to answer.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## CS Concepts

- semantic search
- vector embeddings
- similarity search

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- None

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use a dedicated embeddings provider such as Voyage AI for the vectors and send retrieved passages to Claude. | `PRACTICAL_GUIDANCE` |
| Assess several vendors. | `DOCUMENTATION_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Embeddings – How to get embeddings with Anthropic](https://platform.claude.com/docs/en/build-with-claude/embeddings#how-to-get-embeddings-with-anthropic) (source: references)
- [Claude Platform documentation: Embeddings – Getting started with Voyage AI](https://platform.claude.com/docs/en/build-with-claude/embeddings#getting-started-with-voyage-ai) (source: references)
- [Claude Platform documentation: Embeddings – Before implementing embeddings](https://platform.claude.com/docs/en/build-with-claude/embeddings#before-implementing-embeddings) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 3 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_050_evidence.json](Question_output/Question_046_053/Question_050/Question_050_evidence.json)
- [Question_050_takeaways.md](Question_output/Question_046_053/Question_050/Question_050_takeaways.md)
- [Question_050_evidence.md](Question_output/Question_046_053/Question_050/Question_050_evidence.md)

# Question 51

## Situation

A warehouse agent sometimes reordered items when it should only have checked stock, and its developer proposes trimming tool definitions to save tokens.

Verification: **SUPPORTED** (100/100)

## Solution

Explain that descriptions tell Claude when and how to use each tool, clarifying preconditions and distinctions that a recognizable warehouse-tool name alone may not convey.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- preconditions
- access rules

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- tool description
- selection criteria

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use at least three to four sentences covering what the tool does, when to use it and when not to, and its caveats. | `ANTHROPIC_RECOMMENDATION` |
| If token cost matters, tighten wording without removing the selection criteria, while the implementation still enforces access rules. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Define tools – Best practices for tool definitions](https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools#best-practices-for-tool-definitions) (source: references)
- [Anthropic Engineering: Writing effective tools for AI agents—using AI agents](https://www.anthropic.com/engineering/writing-tools-for-agents) (source: references)
- [Claude Platform documentation: Define tools – Providing tool use examples](<https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools#providing-tool-use-examples>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_051_evidence.json](Question_output/Question_046_053/Question_051/Question_051_evidence.json)
- [Question_051_takeaways.md](Question_output/Question_046_053/Question_051/Question_051_takeaways.md)
- [Question_051_evidence.md](Question_output/Question_046_053/Question_051/Question_051_evidence.md)

# Question 52

## Situation

A coding service uses one capable model for frequent, simple lint explanations and rare, complex repository-wide debugging, creating routine cost and latency concerns.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Use low effort for lint explanations and higher effort for debugging on the current model, then compare quality, latency, and cost for each workload before adding a second model.

Verification: **SUPPORTED** (95/100)

## CS Concepts

- latency
- cache hits

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Agentic Engineering Concepts

- effort parameter
- tool calls
- thinking
- per-message effort changes

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use low effort for simple, speed-sensitive tasks and higher effort for complex reasoning, adjusted by task complexity. | `ANTHROPIC_RECOMMENDATION` |
| Evaluate each workload at its effort level for savings and unacceptable quality loss. | `PRACTICAL_GUIDANCE` |
| Keep effort constant within a conversation that relies on cache hits. | `DOCUMENTATION_GUIDANCE` |
| Consider tuning effort before switching models. | `ANTHROPIC_RECOMMENDATION` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Effort – How effort works](https://platform.claude.com/docs/en/build-with-claude/effort#how-effort-works) (source: references)
- [Claude Platform documentation: Effort – Best practices](https://platform.claude.com/docs/en/build-with-claude/effort#best-practices) (source: references)
- [Claude Platform documentation: Choosing the right model – Establish key criteria](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model#establish-key-criteria) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 1 supported, 5 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_052_evidence.json](Question_output/Question_046_053/Question_052/Question_052_evidence.json)
- [Question_052_takeaways.md](Question_output/Question_046_053/Question_052/Question_052_takeaways.md)
- [Question_052_evidence.md](Question_output/Question_046_053/Question_052/Question_052_evidence.md)

# Question 53

## Situation

An analytics assistant's server-side code execution attempts to install packages or download public data fail, while customer data must remain within the execution environment.

Verification: **SUPPORTED** (100/100)

## Solution

Upload customer CSV files through the Files API with container_upload blocks and use pre-installed libraries in the container, which has no internet access.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- internet access
- outbound network requests
- libraries

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- server-side code execution tool
- Files API
- container_upload blocks

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Upload the CSVs through the Files API with container_upload blocks. | `DOCUMENTATION_BASED_PRACTICE` |
| Have Claude use the pre-installed libraries. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Code execution tool – Networking and security](https://platform.claude.com/docs/en/agents-and-tools/tool-use/code-execution-tool#networking-and-security) (source: references)
- [Claude Platform documentation: Code execution tool – Upload and analyze your own files](https://platform.claude.com/docs/en/agents-and-tools/tool-use/code-execution-tool#upload-and-analyze-your-own-files) (source: references)
- [Claude Platform documentation: Code execution tool – Pre-installed libraries](https://platform.claude.com/docs/en/agents-and-tools/tool-use/code-execution-tool#pre-installed-libraries) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_053_evidence.json](Question_output/Question_046_053/Question_053/Question_053_evidence.json)
- [Question_053_takeaways.md](Question_output/Question_046_053/Question_053/Question_053_takeaways.md)
- [Question_053_evidence.md](Question_output/Question_046_053/Question_053/Question_053_evidence.md)

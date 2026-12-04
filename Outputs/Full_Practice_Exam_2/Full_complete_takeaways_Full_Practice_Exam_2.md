# Full complete takeaways — Full_Practice_Exam_2

# Question 1

## Situation

A developer's Claude Code sessions use a different model from the team's committed choice for unknown reasons, and the team needs a choice individuals cannot override.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Run /status to see which settings files loaded, look for an override in the developer's local or command-line settings, and set the model in managed settings if it must be enforced.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- Claude Code settings
- model
- settings merge across scopes
- /status
- managed settings

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Run /status to see which settings files loaded. | `PRACTICAL_GUIDANCE` |
| Look for an override in the developer's local or command-line settings. | `PRACTICAL_GUIDANCE` |
| Set the model in managed settings if it must be enforced. | `PRACTICAL_GUIDANCE` |
| Keep the team's committed settings as defaults for everything that does not need enforcement. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Settings files and precedence – Settings precedence](https://code.claude.com/docs/en/settings#settings-precedence) (source: references)
- [Claude Code documentation: Settings files and precedence – Confirm what loaded](https://code.claude.com/docs/en/settings#confirm-what-loaded) (source: references)
- [Claude Code documentation: Debug your configuration – Check resolved settings](https://code.claude.com/docs/en/debug-your-config#check-resolved-settings) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 3 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_001_evidence.json](Question_output/Question_001_015/Question_001/Question_001_evidence.json)
- [Question_001_takeaways.md](Question_output/Question_001_015/Question_001/Question_001_takeaways.md)
- [Question_001_evidence.md](Question_output/Question_001_015/Question_001/Question_001_evidence.md)

# Question 2

## Situation

A customer data-export feature has only a two-line ticket, while earlier attempts went off course when unstated edge cases surfaced after the session's context had filled with exploration.

Verification: **SUPPORTED** (100/100)

## Solution

Ask Claude to interview the developer using AskUserQuestion about implementation, UI, edge cases, and tradeoffs, write a self-contained SPEC.md naming files, interfaces, scope exclusions, and an end-to-end verification step, then implement it in a fresh session with the spec as its reference.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- edge cases
- interfaces
- end-to-end verification

Verification: **SUPPORTED** (90/100)

## Agentic Engineering Concepts

- AskUserQuestion
- self-contained SPEC.md
- fresh session
- clean context

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| For larger features, have Claude interview you using AskUserQuestion about implementation, UI, edge cases, and tradeoffs, then write a complete spec to SPEC.md. | `DOCUMENTATION_GUIDANCE_AND_ANTHROPIC_RECOMMENDATION` |
| Make specs self-contained by naming the files and interfaces involved, stating what is out of scope, and ending with an end-to-end verification step. | `PRACTICAL_GUIDANCE` |
| Implement the spec in a fresh session so Claude has clean context focused on the work, with the spec as its reference. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Best practices for Claude Code – Let Claude interview you](https://code.claude.com/docs/en/best-practices#let-claude-interview-you) (source: references)
- [Claude Code documentation: Best practices for Claude Code – Manage context aggressively](https://code.claude.com/docs/en/best-practices#manage-context-aggressively) (source: references)
- [Claude Code documentation: Best practices for Claude Code – Avoid common failure patterns](https://code.claude.com/docs/en/best-practices#avoid-common-failure-patterns) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (90/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_002_evidence.json](Question_output/Question_001_015/Question_002/Question_002_evidence.json)
- [Question_002_takeaways.md](Question_output/Question_001_015/Question_002/Question_002_takeaways.md)
- [Question_002_evidence.md](Question_output/Question_001_015/Question_002/Question_002_evidence.md)

# Question 3

## Situation

A monorepo's 600-line CLAUDE.md loads all frontend, backend, and database conventions in every Claude Code session, and backend rules get applied to React files.

Verification: **SUPPORTED** (100/100)

## Solution

Move each area's conventions into .claude/rules files with paths fields in YAML frontmatter so frontend, backend, and database rules load only when Claude reads or edits matching files, leave shared conventions without paths fields so they load unconditionally, and keep CLAUDE.md short.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- monorepo
- YAML frontmatter

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Agentic Engineering Concepts

- CLAUDE.md
- .claude/rules
- path-scoped rule

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Move each area's conventions into .claude/rules files with paths frontmatter so frontend, backend, and database rules load only for matching files. | `PRACTICAL_GUIDANCE` |
| Leave shared conventions in rules without a paths field so they load unconditionally. | `PRACTICAL_GUIDANCE` |
| Keep CLAUDE.md short. | `ANTHROPIC_RECOMMENDATION` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: How Claude remembers your project – Path-specific rules](https://code.claude.com/docs/en/memory#path-specific-rules) (source: references)
- [Claude Code documentation: How Claude remembers your project – Organize rules with .claude/rules/](https://code.claude.com/docs/en/memory#organize-rules-with-claude/rules/) (source: references)
- [Claude Code documentation: How Claude remembers your project – Import additional files](https://code.claude.com/docs/en/memory#import-additional-files) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 3 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_003_evidence.json](Question_output/Question_001_015/Question_003/Question_003_evidence.json)
- [Question_003_takeaways.md](Question_output/Question_001_015/Question_003/Question_003_takeaways.md)
- [Question_003_evidence.md](Question_output/Question_001_015/Question_003/Question_003_evidence.md)

# Question 4

## Situation

A request with twenty detailed tool definitions reports unexpectedly higher input_tokens than a request with the same 2,000-token user prompt and no tools, raising suspicion of a billing error before any tool is called.

Verification: **SUPPORTED** (100/100)

## Solution

Tool names, descriptions, and schemas count as input tokens, and the API adds a tool-use system prompt when tools are present, so the second request is larger before any tool runs.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- input tokens
- schemas
- Counting tokens

Verification: **SUPPORTED** (90/100)

## Agentic Engineering Concepts

- tool definitions
- tool-use system prompt
- tool result blocks

Verification: **NEEDS_HUMAN_REVIEW** (80/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Count tokens for the full request, including tools, to estimate input before sending. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Pricing – Tool use pricing](https://platform.claude.com/docs/en/about-claude/pricing#tool-use-pricing) (source: references)
- [Claude Platform documentation: Token counting – Count tokens in messages with tools](https://platform.claude.com/docs/en/build-with-claude/token-counting#count-tokens-in-messages-with-tools) (source: references)
- [Claude Platform documentation: Context windows – How the context window works](https://platform.claude.com/docs/en/build-with-claude/context-windows#how-the-context-window-works) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (80/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_004_evidence.json](Question_output/Question_001_015/Question_004/Question_004_evidence.json)
- [Question_004_takeaways.md](Question_output/Question_001_015/Question_004/Question_004_takeaways.md)
- [Question_004_evidence.md](Question_output/Question_001_015/Question_004/Question_004_evidence.md)

# Question 5

## Situation

A revised system prompt passed offline evaluation, but production traffic includes lightly covered question types, creating a risk of undetected quality regressions.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Grade a daily sample of production conversations with the offline rubric, compare scores with the previous version's baseline, and roll back through the prompt version if quality drops.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Verification: **NEEDS_HUMAN_REVIEW** (0/100)

## Agentic Engineering Concepts

- system prompt
- offline evaluation set
- production monitoring

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Grade a daily sample of production conversations with the offline rubric, compare scores with the previous version's baseline, and roll back through the prompt version if quality drops. | `PRACTICAL_GUIDANCE` |
| Monitor real production traffic alongside offline evaluations. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Anthropic Engineering: Demystifying evals for AI agents – How evals fit with other methods for a holistic understanding of agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#how-evals-fit-with-other-methods-for-a-holistic-understanding-of-agents) (source: references)
- [Anthropic Engineering: Demystifying evals for AI agents – Maintain and use the eval long-term](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#maintain-and-use-the-eval-long-term) (source: references)
- [Claude Platform documentation: Define success criteria and build evaluations – Grade your evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#grade-your-evaluations) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (0/100): Fields: 2 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_005_evidence.json](Question_output/Question_001_015/Question_005/Question_005_evidence.json)
- [Question_005_takeaways.md](Question_output/Question_001_015/Question_005/Question_005_takeaways.md)
- [Question_005_evidence.md](Question_output/Question_001_015/Question_005/Question_005_evidence.md)

# Question 6

## Situation

TypeScript code reads stop_reason as null and output_tokens near zero from message_start, although the billing dashboard and truncation alert depend on correct values.

Verification: **SUPPORTED** (100/100)

## Solution

Read stop_reason and cumulative usage from the last message_delta event near the end of the stream, or read both values from the final Message accumulated by the SDK helper.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- streamed response
- message_start
- message_delta
- cumulative usage
- incremental counts
- Message object

Verification: **UNSUPPORTED** (65/100)

## Agentic Engineering Concepts

- None

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Read stop_reason and cumulative usage from the last message_delta event near the end of the stream, or read both values from the final Message accumulated by the SDK helper. | `PRACTICAL_GUIDANCE` |
| Use the SDK's final-message helper to read both values and avoid errors from summing incremental counts by hand. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Streaming messages – Event types](https://platform.claude.com/docs/en/build-with-claude/streaming#event-types) (source: references)
- [Claude Platform documentation: Streaming messages – Get the final message without handling events](https://platform.claude.com/docs/en/build-with-claude/streaming#get-the-final-message-without-handling-events) (source: references)
- [Claude Platform documentation: TypeScript SDK – Streaming helpers](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/typescript#streaming-helpers) (source: references)

## Overall Verification

**FAIL** (65/100): Fields: 4 supported, 0 needing review, 1 unsupported/quotation-not-found; verification status: FAIL; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_006_evidence.json](Question_output/Question_001_015/Question_006/Question_006_evidence.json)
- [Question_006_takeaways.md](Question_output/Question_001_015/Question_006/Question_006_takeaways.md)
- [Question_006_evidence.md](Question_output/Question_001_015/Question_006/Question_006_evidence.md)

# Question 7

## Situation

Modernizing a widely used authentication module spanning about forty files risks silently changing security behavior in a large patch that reviewers cannot approve unless they can review it in pieces.

Verification: **SUPPORTED** (98/100)

## Solution

Explore and plan in plan mode first, then implement in bounded steps, each with its own commit and with tests that Claude runs after each step to verify security behavior.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- authentication module
- security behavior
- commit

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- plan mode
- tests that Claude runs after each step

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Explore and plan before coding, using plan mode to separate research from implementation. | `ANTHROPIC_RECOMMENDATION` |
| Implement in bounded steps, each with its own commit. | `PRACTICAL_GUIDANCE` |
| Give Claude tests it can run after each step to verify that security behavior is unchanged. | `PRACTICAL_GUIDANCE` |
| Provide reviewers with small, tested changes they can approve one at a time. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Best practices – Explore first, then plan, then code](https://code.claude.com/docs/en/best-practices#explore-first-then-plan-then-code) (source: references)
- [Claude Code documentation: Best practices – Give Claude a way to verify its work](https://code.claude.com/docs/en/best-practices#give-claude-a-way-to-verify-its-work) (source: references)
- [Claude Code documentation: Common workflows – Refactor code](https://code.claude.com/docs/en/common-workflows#refactor-code) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_007_evidence.json](Question_output/Question_001_015/Question_007/Question_007_evidence.json)
- [Question_007_takeaways.md](Question_output/Question_001_015/Question_007/Question_007_takeaways.md)
- [Question_007_evidence.md](Question_output/Question_001_015/Question_007/Question_007_evidence.md)

# Question 8

## Situation

A marine-survey team faces a maintenance decision about Claude Agent SDK overrides added as requirements changed, each of which previously fixed a real problem.

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Solution

For each override, recover its original requirement and protected behavior, compare them with the Agent SDK's current capabilities, and test the effect of removing it before deciding whether to retain it.

Verification: **SUPPORTED** (95/100)

## CS Concepts

- retries
- error handling

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- conversation history
- sessions
- hooks
- permissions

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Recover each override's original rationale and compare it with the SDK's current capabilities before deciding whether to retain it. | `PRACTICAL_GUIDANCE` |
| Identify the behavior each override protects, check whether a supported feature now covers it, and test the effect of removing it. | `PRACTICAL_GUIDANCE` |
| Keep overrides that still matter and drop those that duplicate supported behavior. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Agent SDK overview – Capabilities](https://code.claude.com/docs/en/agent-sdk/overview#capabilities) (source: references)
- [Claude Code documentation: Agent SDK overview – Changelog](https://code.claude.com/docs/en/agent-sdk/overview#changelog) (source: references)
- [Claude Code documentation: Work with sessions – Automatic session management](https://code.claude.com/docs/en/agent-sdk/sessions#automatic-session-management) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 2 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_008_evidence.json](Question_output/Question_001_015/Question_008/Question_008_evidence.json)
- [Question_008_takeaways.md](Question_output/Question_001_015/Question_008/Question_008_takeaways.md)
- [Question_008_evidence.md](Question_output/Question_001_015/Question_008/Question_008_evidence.md)

# Question 9

## Situation

A tool schema declares quantity as a string although the inventory executor needs a positive whole number, allowing malformed values that can cause reservation failures.

Verification: **SUPPORTED** (100/100)

## Solution

Declare quantity as an integer, set strict: true on the tool so inputs follow the schema, and check in the executor that quantity is at least 1 before any stock is reserved.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- input_schema
- integer
- numerical constraints
- validation failures

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- strict: true
- tool_use

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Declare quantity as an integer, set strict: true on the tool so inputs follow the schema, and check in the executor that quantity is at least 1 before any stock is reserved | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Strict tool use – How it works](https://platform.claude.com/docs/en/agents-and-tools/tool-use/strict-tool-use#how-it-works) (source: references)
- [Claude Platform documentation: Structured outputs – JSON Schema limitations](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#json-schema-limitations) (source: references)
- [Claude Platform documentation: Define tools – Best practices for tool definitions](https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools#best-practices-for-tool-definitions) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (100/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_009_evidence.json](Question_output/Question_001_015/Question_009/Question_009_evidence.json)
- [Question_009_takeaways.md](Question_output/Question_001_015/Question_009/Question_009_takeaways.md)
- [Question_009_evidence.md](Question_output/Question_001_015/Question_009/Question_009_evidence.md)

# Question 10

## Situation

A travel assistant with ambiguously named and described flight and booking tools often calls the wrong tool or omits required arguments.

Verification: **SUPPORTED** (100/100)

## Solution

Rename the tools to search_flights and get_booking, and write descriptions of several sentences stating what each returns, when to use it, and what each parameter means.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- tool selection
- tool descriptions
- tool performance

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Rename the tools to search_flights and get_booking, and write descriptions of several sentences stating what each returns, when to use it, and what each parameter means. | `PRACTICAL_GUIDANCE` |
| Describe when not to use each tool. | `PRACTICAL_GUIDANCE` |
| Use distinct, action-oriented tool names. | `PRACTICAL_GUIDANCE` |
| Provide input examples for tools with format-sensitive inputs such as dates. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Define tools – Best practices for tool definitions](https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools#best-practices-for-tool-definitions) (source: references)
- [Claude Platform documentation: Troubleshooting tool use – Claude calls the wrong tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/troubleshooting-tool-use#claude-calls-the-wrong-tool) (source: references)
- [Claude Platform documentation: Claude API errors – Forced tool use not supported](https://platform.claude.com/docs/en/api/errors#forced-tool-use-not-supported) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_010_evidence.json](Question_output/Question_001_015/Question_010/Question_010_evidence.json)
- [Question_010_takeaways.md](Question_output/Question_001_015/Question_010/Question_010_takeaways.md)
- [Question_010_evidence.md](Question_output/Question_001_015/Question_010/Question_010_evidence.md)

# Question 11

## Situation

A customer-service application must retain each user's approved preferences across conversations without reloading full past conversations or exposing one user's data to another user's session.

Verification: **SUPPORTED** (100/100)

## Solution

Enable the memory tool and map its memory directory to per-user storage in the handler, so Claude saves and reads only that user's concise approved preferences across conversations without reloading full past conversations or exposing them to other users' sessions.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- per-user storage
- prefix
- validate
- strip sensitive data

Verification: **SUPPORTED** (90/100)

## Agentic Engineering Concepts

- memory tool
- client-side tool

Verification: **SUPPORTED** (95/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Enable the memory tool and map its memory directory to per-user storage in the handler, so Claude saves and reads only that user's preferences. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Memory tool – How it works](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool#how-it-works) (source: references)
- [Claude Platform documentation: Memory tool – Security considerations](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool#security-considerations) (source: references)
- [Claude Platform documentation: Using the Messages API – Multiple conversational turns](https://platform.claude.com/docs/en/build-with-claude/working-with-messages#multiple-conversational-turns) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (90/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_011_evidence.json](Question_output/Question_001_015/Question_011/Question_011_evidence.json)
- [Question_011_takeaways.md](Question_output/Question_001_015/Question_011/Question_011_takeaways.md)
- [Question_011_evidence.md](Question_output/Question_001_015/Question_011/Question_011_evidence.md)

# Question 12

## Situation

A Claude writing assistant takes up to forty seconds to generate drafts, leaving users staring at a spinner and assuming it has frozen.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Use response streaming to send output increments to users as Claude generates the response content, appending content_block_delta events to the visible draft and handling completion and errors, including an error event after an initial success.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- server-sent events
- content_block_delta events
- error event

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- None

Verification: **NEEDS_HUMAN_REVIEW** (0/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use response streaming to send output increments to users as Claude generates the response content. | `PRACTICAL_GUIDANCE` |
| Handle completion and errors that can occur after the stream has started, because an error event can follow an initial success. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Streaming messages – Streaming with SDKs](https://platform.claude.com/docs/en/build-with-claude/streaming#streaming-with-sdks) (source: references)
- [Claude Platform documentation: Streaming messages – Event types](https://platform.claude.com/docs/en/build-with-claude/streaming#event-types) (source: references)
- [Claude Platform documentation: Streaming messages – Error events](https://platform.claude.com/docs/en/build-with-claude/streaming#error-events) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (0/100): Fields: 3 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_012_evidence.json](Question_output/Question_001_015/Question_012/Question_012_evidence.json)
- [Question_012_takeaways.md](Question_output/Question_001_015/Question_012/Question_012_takeaways.md)
- [Question_012_evidence.md](Question_output/Question_001_015/Question_012/Question_012_evidence.md)

# Question 13

## Situation

A TypeScript deployment agent needs uninterrupted read-only investigation while each production rollout requires external approval from the release manager.

Verification: **SUPPORTED** (100/100)

## Solution

Pre-approve the read-only tools with allowedTools, and handle the deploy tool in a canUseTool callback that asks the release manager and allows the call only after approval.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- tests

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Agentic Engineering Concepts

- allowedTools
- canUseTool callback
- external approval
- permission controls

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Pre-approve the read-only tools with allowedTools, and handle the deploy tool in a canUseTool callback that asks the release manager and allows the call only after approval | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Configure permissions – Allow and deny rules](https://code.claude.com/docs/en/agent-sdk/permissions#allow-and-deny-rules) (source: references)
- [Claude Code documentation: Handle approvals and user input – Handle tool approval requests](https://code.claude.com/docs/en/agent-sdk/user-input#handle-tool-approval-requests) (source: references)
- [Claude Code documentation: Configure permissions – How permissions are evaluated](https://code.claude.com/docs/en/agent-sdk/permissions#how-permissions-are-evaluated) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (85/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_013_evidence.json](Question_output/Question_001_015/Question_013/Question_013_evidence.json)
- [Question_013_takeaways.md](Question_output/Question_001_015/Question_013/Question_013_takeaways.md)
- [Question_013_evidence.md](Question_output/Question_001_015/Question_013/Question_013_evidence.md)

# Question 14

## Situation

A product-guide assistant using a system prompt written as nested markdown bullet lists still produces asterisks and bullet symbols in plain-text help replies despite an instruction not to use markdown.

Verification: **SUPPORTED** (100/100)

## Solution

Rewrite the system prompt in plain prose paragraphs and replace the markdown prohibition with a positive instruction requesting smoothly flowing prose paragraphs, without changing models.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- markdown
- XML

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- system prompt
- positive instruction
- formatting style of a prompt

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Replace prohibitions with positive instructions that describe the desired output, such as a request for smoothly flowing prose paragraphs. | `ANTHROPIC_RECOMMENDATION` |
| Rewrite the system prompt in plain prose paragraphs to match the desired response style. | `DOCUMENTATION_GUIDANCE` |
| Use XML format indicators, such as named tags for prose, to reinforce the target format. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Prompting best practices – Control the format of responses](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#control-the-format-of-responses) (source: references)
- [Claude Platform documentation: Prompting best practices – Migrating away from prefilled responses](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#migrating-away-from-prefilled-responses) (source: references)
- [Claude Platform documentation: Prompting best practices – Communication style and verbosity](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#communication-style-and-verbosity) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_014_evidence.json](Question_output/Question_001_015/Question_014/Question_014_evidence.json)
- [Question_014_takeaways.md](Question_output/Question_001_015/Question_014/Question_014_takeaways.md)
- [Question_014_evidence.md](Question_output/Question_001_015/Question_014/Question_014_evidence.md)

# Question 15

## Situation

A team using Claude Code needs safe repository file editing and a proprietary release-approval operation that calls its internal deployment API.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Use Claude Code's built-in file-editing tools for repository changes with permission rules controlling which edits run without prompting the developer, and implement release approval as a narrowly scoped custom tool or MCP server that calls the internal API with the required inputs and a defined input schema.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- API
- input schema

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- built-in file-editing tools
- permission rules
- custom tool
- MCP server

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use Claude Code's built-in file-editing tools for repository changes, with permission rules controlling which edits can run without prompting the developer. | `PRACTICAL_GUIDANCE` |
| Implement release approval as a narrowly scoped custom tool or MCP server that calls the internal API with the inputs the operation needs. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Extend Claude Code – Compare similar features](https://code.claude.com/docs/en/features-overview#compare-similar-features) (source: references)
- [Claude Code documentation: Give Claude custom tools – Create a custom tool](https://code.claude.com/docs/en/agent-sdk/custom-tools#create-a-custom-tool) (source: references)
- [Claude Code documentation: Connect Claude Code to tools via MCP](https://code.claude.com/docs/en/mcp) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_015_evidence.json](Question_output/Question_001_015/Question_015/Question_015_evidence.json)
- [Question_015_takeaways.md](Question_output/Question_001_015/Question_015/Question_015_takeaways.md)
- [Question_015_evidence.md](Question_output/Question_001_015/Question_015/Question_015_evidence.md)

# Question 16

## Situation

A Claude Code maintenance agent runs a guardrail hook on every tool call, delaying routine reads and searches while enforcement remains necessary for destructive shell commands and restricted records.

Verification: **SUPPORTED** (100/100)

## Solution

Target guardrail hooks at destructive operations and restricted-data access, and drop unnecessary checks from low-risk reads and searches while preserving the required enforcement boundaries in production.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- if condition
- code 2

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- guardrail hooks
- matcher patterns
- PreToolUse hook

Verification: **SUPPORTED** (95/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Target guardrail hooks at destructive operations and restricted-data access, and drop unnecessary checks from low-risk reads and searches while preserving the required enforcement boundaries in production. | `PRACTICAL_GUIDANCE` |
| Run a hook where its decision is needed to enforce a boundary. | `PRACTICAL_GUIDANCE` |
| Test the new scope against realistic tool calls to confirm it still catches what it must. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Code documentation: Hooks reference – Matcher patterns](https://code.claude.com/docs/en/hooks#matcher-patterns) (source: references)
- [Claude Code documentation: Hooks reference – Exit code 2 behavior per event](https://code.claude.com/docs/en/hooks#exit-code-2-behavior-per-event) (source: references)
- [Claude Code documentation: Configure permissions – Precedence among rules, hooks, and mods](https://code.claude.com/docs/en/permissions#precedence-among-rules-hooks-and-mods) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 3 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_016_evidence.json](Question_output/Question_016_030/Question_016/Question_016_evidence.json)
- [Question_016_takeaways.md](Question_output/Question_016_030/Question_016/Question_016_takeaways.md)
- [Question_016_evidence.md](Question_output/Question_016_030/Question_016/Question_016_evidence.md)

# Question 17

## Situation

After a contract-review workflow moved from a claude.ai project to a backend Messages API call, the API output no longer followed the project's tone, required sections, and refusal rules.

Verification: **SUPPORTED** (100/100)

## Solution

Send the project's instructions in the request's system field, then test the API output against the same set of contract review cases used before.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- test the API output against the same set of contract review cases used before
- Versioning the system prompt with the code

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- project instructions
- system prompt
- persistent, operator-level instructions

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Send the project's instructions in the request's system field, then test the API output against the same set of contract review cases used before | `PRACTICAL_GUIDANCE` |
| Version the system prompt with the code to keep the two environments from drifting apart. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Using the Messages API – Basic request and response](https://platform.claude.com/docs/en/build-with-claude/working-with-messages#basic-request-and-response) (source: references)
- [Claude Platform documentation: Prompting best practices – Give Claude a role](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#give-claude-a-role) (source: references)
- [Claude Platform documentation: Prompting best practices – Be clear and direct](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#be-clear-and-direct) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_017_evidence.json](Question_output/Question_016_030/Question_017/Question_017_evidence.json)
- [Question_017_takeaways.md](Question_output/Question_016_030/Question_017/Question_017_takeaways.md)
- [Question_017_evidence.md](Question_output/Question_016_030/Question_017/Question_017_evidence.md)

# Question 18

## Situation

The API rejects a tool result because the stored history omits the assistant turn containing its tool call.

Verification: **SUPPORTED** (100/100)

## Solution

Store Claude's assistant turn exactly as returned, including its tool_use block, and send it between the user request and the user message carrying the tool_result, with tool_use_id copied from that block's id.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- tool_use block
- tool result
- assistant turn
- stored history

Verification: **SUPPORTED** (95/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Store the assistant message exactly as returned, including its tool_use block, and send it before the user message that carries the tool_result. | `PRACTICAL_GUIDANCE` |
| Copy tool_use_id from the tool_use block's id in the response rather than inventing it. | `PRACTICAL_GUIDANCE` |
| Keep the full assistant turn in stored history to prevent the same error on later tool calls. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Handle tool calls – Handling results from client tools](https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls#handling-results-from-client-tools) (source: references)
- [Claude Platform documentation: How tool use works – The agentic loop (client tools)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works#the-agentic-loop-client-tools) (source: references)
- [Claude Platform documentation: Using the Messages API – Multiple conversational turns](https://platform.claude.com/docs/en/build-with-claude/working-with-messages#multiple-conversational-turns) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (95/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_018_evidence.json](Question_output/Question_016_030/Question_018/Question_018_evidence.json)
- [Question_018_takeaways.md](Question_output/Question_016_030/Question_018/Question_018_takeaways.md)
- [Question_018_evidence.md](Question_output/Question_016_030/Question_018/Question_018_evidence.md)

# Question 19

## Situation

A Claude tutoring application repeatedly resends shared instructions and growing conversation history, increasing input costs while requiring detailed content and real-time responses.

Verification: **SUPPORTED** (100/100)

## Solution

Apply prompt caching to the unchanged conversation prefix and instruction content so eligible repeated inputs reuse cached processing instead of incurring the ordinary input-token price on each new interactive tutoring request.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- Cache hits
- cache writes
- cache lifetime

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- prompt caching
- conversation history
- multi-turn conversations

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Apply prompt caching to the unchanged conversation prefix and instruction content so eligible repeated inputs reuse cached processing instead of incurring the ordinary input-token price on each new interactive tutoring request. | `PRACTICAL_GUIDANCE` |
| Track cache read and write tokens in usage to confirm the savings. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Prompt caching – How prompt caching works](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#how-prompt-caching-works) (source: references)
- [Claude Platform documentation: Prompt caching – How automatic caching works in multi-turn conversations](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#how-automatic-caching-works-in-multi-turn-conversations) (source: references)
- [Claude Platform documentation: Prompt caching – Pricing](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#pricing) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_019_evidence.json](Question_output/Question_016_030/Question_019/Question_019_evidence.json)
- [Question_019_takeaways.md](Question_output/Question_016_030/Question_019/Question_019_takeaways.md)
- [Question_019_evidence.md](Question_output/Question_016_030/Question_019/Question_019_evidence.md)

# Question 20

## Situation

A support team editing its production system prompt directly cannot reproduce earlier behavior or determine whether new failures came from a prompt edit or another change.

Verification: **SUPPORTED** (100/100)

## Solution

Keep prompts as versioned files in source control, review changes like code, run the evaluation set in CI on each change, and record the prompt version used by each release.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- versioned files
- source control
- diff
- evaluation set
- CI
- regressions
- Rollback

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- production system prompt

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Keep prompts as versioned files in source control. | `PRACTICAL_GUIDANCE` |
| Review changes like code. | `PRACTICAL_GUIDANCE` |
| Run the evaluation set in CI on each change. | `PRACTICAL_GUIDANCE` |
| Record the prompt version used by each release. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Define success criteria and build evaluations – Build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#build-evaluations) (source: references)
- [Anthropic Engineering: Demystifying evals for AI agents – Maintain and use the eval long-term](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#maintain-and-use-the-eval-long-term) (source: references)
- [Anthropic Engineering: Demystifying evals for AI agents – Capability vs. regression evals](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#capability-vs-regression-evals) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_020_evidence.json](Question_output/Question_016_030/Question_020/Question_020_evidence.json)
- [Question_020_takeaways.md](Question_output/Question_016_030/Question_020/Question_020_takeaways.md)
- [Question_020_evidence.md](Question_output/Question_016_030/Question_020/Question_020_evidence.md)

# Question 21

## Situation

A compliance system must run three mandatory checks in a fixed order for each case, investigate case-specific evidence, secure human approval for the final decision, and show auditors that no case skipped the checks.

Verification: **SUPPORTED** (100/100)

## Solution

Implement the three mandatory checks and human approval step as deterministic workflow stages in code, ensuring each case passes through them in the same order and leaves an audit record, and let a bounded agent within the investigation stage choose evidence tools for each case from approved read-only tools within a turn budget.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- audit record

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- deterministic workflow stages
- bounded agent
- evidence tools
- approved read-only tools
- turn budget
- human approval step

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Implement the mandatory checks and the approval step as deterministic workflow stages in code, so that each case passes through them in the same order and leaves an audit record. | `PRACTICAL_GUIDANCE` |
| Use workflows for well-defined steps that need predictability. | `ANTHROPIC_RECOMMENDATION` |
| Inside the investigation stage, let a bounded agent choose which evidence tools to call for each case, limited to approved read-only tools and a turn budget. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Anthropic Engineering: Building Effective AI Agents – When (and when not) to use agents](https://www.anthropic.com/engineering/building-effective-agents#when-and-when-not-to-use-agents) (source: references)
- [Anthropic Engineering: Building Effective AI Agents – Combining and customizing these patterns](https://www.anthropic.com/engineering/building-effective-agents#combining-and-customizing-these-patterns) (source: references)
- [Claude Code documentation: How the agent loop works – Turns and budget](https://code.claude.com/docs/en/agent-sdk/agent-loop#turns-and-budget) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_021_evidence.json](Question_output/Question_016_030/Question_021/Question_021_evidence.json)
- [Question_021_takeaways.md](Question_output/Question_016_030/Question_021/Question_021_takeaways.md)
- [Question_021_evidence.md](Question_output/Question_016_030/Question_021/Question_021_evidence.md)

# Question 22

## Situation

A compliance service analyzes the same 180-page policy PDF against different customer cases about 3,000 times a day, but base64-encoding the full PDF in every request makes requests slow and expensive; the policy changes once a quarter.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Upload the PDF once through the Files API, reference its file_id in a document block placed first in each request, mark the block for caching, place the customer case after the cached document, and upload the new policy version and update the file_id when the policy changes.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- base64
- file_id

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- caching

Verification: **SUPPORTED** (95/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Upload the PDF once through the Files API, reference its file_id in a document block placed first in each request, and mark the block for caching. | `PRACTICAL_GUIDANCE` |
| Place the customer case after the cached document. | `PRACTICAL_GUIDANCE` |
| When the policy changes, upload the new version and update the file_id. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Files API – How the Files API works](https://platform.claude.com/docs/en/build-with-claude/files#how-the-files-api-works) (source: references)
- [Claude Platform documentation: PDF support – Use prompt caching](https://platform.claude.com/docs/en/build-with-claude/pdf-support#use-prompt-caching) (source: references)
- [Claude Platform documentation: Prompt caching – How prompt caching works](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#how-prompt-caching-works) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 3 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_022_evidence.json](Question_output/Question_016_030/Question_022/Question_022_evidence.json)
- [Question_022_takeaways.md](Question_output/Question_016_030/Question_022/Question_022_takeaways.md)
- [Question_022_evidence.md](Question_output/Question_016_030/Question_022/Question_022_evidence.md)

# Question 23

## Situation

A public-sector assistant must look up permit status and tax balances using existing Python services in the same process, without permission prompts for approved calls.

Verification: **SUPPORTED** (100/100)

## Solution

Define each Python function with the @tool decorator, including a name, description, input schema, and async handler; wrap the tools in create_sdk_mcp_server, pass the server through mcp_servers, and list their full names, following mcp__ plus the server key and tool name, in allowed tools so approved in-process calls run without a permission prompt.

Verification: **NEEDS_HUMAN_REVIEW** (75/100)

## CS Concepts

- in-process
- input schema
- async handler
- validated arguments
- correctly typed input

Verification: **SUPPORTED** (90/100)

## Agentic Engineering Concepts

- custom tools
- @tool decorator
- create_sdk_mcp_server
- mcp_servers
- allowed tools
- permission prompt

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Define each function with the @tool decorator, wrap them in create_sdk_mcp_server, pass that server through mcp_servers, and list the tool names in allowed tools | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Give Claude custom tools – Create a custom tool](https://code.claude.com/docs/en/agent-sdk/custom-tools#create-a-custom-tool) (source: references)
- [Claude Code documentation: Give Claude custom tools – Call a custom tool](https://code.claude.com/docs/en/agent-sdk/custom-tools#call-a-custom-tool) (source: references)
- [Claude Code documentation: Give Claude custom tools – Quick reference](https://code.claude.com/docs/en/agent-sdk/custom-tools#quick-reference) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (75/100): Fields: 3 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_023_evidence.json](Question_output/Question_016_030/Question_023/Question_023_evidence.json)
- [Question_023_takeaways.md](Question_output/Question_016_030/Question_023/Question_023_takeaways.md)
- [Question_023_evidence.md](Question_output/Question_016_030/Question_023/Question_023_evidence.md)

# Question 24

## Situation

A nightly Claude product-tagging job hardcodes its prompt and model ID, catches no SDK exceptions, and lacks integration checks.

Verification: **SUPPORTED** (100/100)

## Solution

Before approving the pull request, request configurable prompt and model settings, explicit handling for Claude API failures including catching typed exceptions most specific first, and integration checks.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- integration checks
- connection errors
- 429s
- server errors
- backoff
- typed exceptions
- contract
- regressions

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- configurable prompt and model settings

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Request configurable prompt and model settings, explicit handling for Claude API failures, and integration checks before merging the feature. | `PRACTICAL_GUIDANCE` |
| Review configuration ownership, API failure behavior, and evidence that the integration works beyond one successful request. | `PRACTICAL_GUIDANCE` |
| Catch typed exceptions, most specific first. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Errors – SDK error types](https://platform.claude.com/docs/en/api/errors#sdk-error-types) (source: references)
- [Claude Platform documentation: Python SDK – Retries](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/python#retries) (source: references)
- [Claude Platform documentation: Python SDK – Handling errors](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/python#handling-errors) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_024_evidence.json](Question_output/Question_016_030/Question_024/Question_024_evidence.json)
- [Question_024_takeaways.md](Question_output/Question_016_030/Question_024/Question_024_takeaways.md)
- [Question_024_evidence.md](Question_output/Question_016_030/Question_024/Question_024_evidence.md)

# Question 25

## Situation

A procurement agent overlooks earlier requirements as raw search results accumulate, despite available context space.

Verification: **SUPPORTED** (100/100)

## Solution

Summarize or prune older tool results while retaining active requirements, established conclusions, and outstanding procurement decisions.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Verification: **NEEDS_HUMAN_REVIEW** (0/100)

## Agentic Engineering Concepts

- Context editing
- Compaction

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Summarize or prune older tool results while retaining active requirements, established conclusions, and outstanding procurement decisions. | `PRACTICAL_GUIDANCE` |
| Preserve conclusions and open decisions explicitly. | `PRACTICAL_GUIDANCE` |
| Test the policy on complete procurement traces. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Context editing – Tool result clearing](https://platform.claude.com/docs/en/build-with-claude/context-editing#tool-result-clearing) (source: references)
- [Anthropic Engineering: Effective context engineering for AI agents – Context engineering for long-horizon tasks](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents#context-engineering-for-long-horizon-tasks) (source: references)
- [Claude Platform documentation: Compaction – Choose how to compact](https://platform.claude.com/docs/en/build-with-claude/compaction#choose-how-to-compact) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (0/100): Fields: 3 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_025_evidence.json](Question_output/Question_016_030/Question_025/Question_025_evidence.json)
- [Question_025_takeaways.md](Question_output/Question_016_030/Question_025/Question_025_takeaways.md)
- [Question_025_evidence.md](Question_output/Question_016_030/Question_025/Question_025_evidence.md)

# Question 26

## Situation

A facilities-planning coordinator selects and sequences four specialists for renovation requests, then combines their concise findings into a plan.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Use a manager-supervisor architecture in which the central coordinator selects and sequences specialized subagents with separate toolsets and short conversation histories, then reconciles their concise results into a final plan.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- manager-supervisor architecture
- decomposition
- delegation
- sequencing
- synthesis
- specialized subagents
- context isolation
- separate toolsets and conversation histories
- orchestrator-worker structure

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use a manager-supervisor architecture in which the central coordinator delegates to specialized subagents that maintain separate toolsets and conversation histories, then reconciles their returned results into a final plan | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Subagents in the SDK – What subagents inherit](https://code.claude.com/docs/en/agent-sdk/subagents#what-subagents-inherit) (source: references)
- [Claude Code documentation: Subagents in the SDK – Benefits of using subagents](https://code.claude.com/docs/en/agent-sdk/subagents#benefits-of-using-subagents) (source: references)
- [Anthropic Engineering: How we built our multi-agent research system – Architecture overview for Research](https://www.anthropic.com/engineering/multi-agent-research-system#architecture-overview-for-research) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 3 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_026_evidence.json](Question_output/Question_016_030/Question_026/Question_026_evidence.json)
- [Question_026_takeaways.md](Question_output/Question_016_030/Question_026/Question_026_takeaways.md)
- [Question_026_evidence.md](Question_output/Question_016_030/Question_026/Question_026_evidence.md)

# Question 27

## Situation

A Claude assistant assigns inconsistent categories to similar supplier reports despite an unchanged prompt template and model selection, while preprocessing sometimes truncates attachments and complete requests have never been captured.

Verification: **SUPPORTED** (100/100)

## Solution

Record complete request and response traces, including instructions, messages, parameters, and outputs, then compare successful and inconsistent runs to locate meaningful differences before changing the integration.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- preprocessing
- truncates attachments
- Systematic debugging
- request ID
- controlled test

Verification: **SUPPORTED** (90/100)

## Agentic Engineering Concepts

- request and response traces
- context
- model behavior

Verification: **SUPPORTED** (95/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Record complete request and response traces, including instructions, messages, parameters, and outputs, then compare successful and inconsistent runs to locate meaningful differences. | `PRACTICAL_GUIDANCE` |
| Log each response's request ID so specific requests can be referenced if support is needed. | `PRACTICAL_GUIDANCE` |
| Use the evidence to form a specific hypothesis and conduct a controlled test of the remedy. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Errors – Request ID](https://platform.claude.com/docs/en/api/errors#request-id) (source: references)
- [Anthropic Engineering: Demystifying evals for AI agents – How to think about non-determinism in evaluations for agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#how-to-think-about-non-determinism-in-evaluations-for-agents) (source: references)
- [Claude Platform documentation: Model deprecations – API parameter deprecations](https://platform.claude.com/docs/en/about-claude/model-deprecations#api-parameter-deprecations) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (90/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_027_evidence.json](Question_output/Question_016_030/Question_027/Question_027_evidence.json)
- [Question_027_takeaways.md](Question_output/Question_016_030/Question_027/Question_027_takeaways.md)
- [Question_027_evidence.md](Question_output/Question_016_030/Question_027/Question_027_evidence.md)

# Question 28

## Situation

A document platform needs a browsable, changing read-only catalog for Claude’s context and document updates confirmed individually by a person.

Verification: **SUPPORTED** (100/100)

## Solution

Expose each catalog document as a resource with a URI that clients can list and read, support resource subscriptions so clients learn when documents change during the day, and expose document updates as a tool with a clear input schema while relying on the host to show each update call to a person who can deny it before it runs.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- URI
- input schema
- polling

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- MCP server
- resources
- read-only context
- tool
- human in the loop
- resource subscriptions

Verification: **SUPPORTED** (95/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Expose each catalog document as a resource with a URI that clients can list and read, and support resource subscriptions so that clients learn when documents change during the day. | `PRACTICAL_GUIDANCE` |
| Expose document updates as a tool with a clear input schema, and rely on the host to show each update call to a person who can deny it. | `DOCUMENTATION_BASED_PRACTICE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Model Context Protocol: Understanding MCP servers – Core server features](https://modelcontextprotocol.io/docs/learn/server-concepts#core-server-features) (source: references)
- [Model Context Protocol: Resources – Subscriptions](https://modelcontextprotocol.io/specification/2025-11-25/server/resources#subscriptions) (source: references)
- [Model Context Protocol: Tools – User interaction model](https://modelcontextprotocol.io/specification/2025-11-25/server/tools#user-interaction-model) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (95/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_028_evidence.json](Question_output/Question_016_030/Question_028/Question_028_evidence.json)
- [Question_028_takeaways.md](Question_output/Question_016_030/Question_028/Question_028_takeaways.md)
- [Question_028_evidence.md](Question_output/Question_016_030/Question_028/Question_028_evidence.md)

# Question 29

## Situation

A refund agent can issue refunds through a payments tool, but a few large refunds have caused losses and the team wants routine refunds automated without giving the agent unlimited authority.

Verification: **SUPPORTED** (100/100)

## Solution

Enforce a maximum amount and allowed fields inside the payments tool's executor so refunds above the routine limit are rejected before money moves, and route refunds above the threshold to a person through the SDK's approval callback so they run only after explicit human approval.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## CS Concepts

- maximum amount
- allowed fields

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- least-privilege principle
- approval callback
- explicit human approval

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Enforce a maximum amount and the allowed fields inside the payments tool's executor, so that any refund above the routine limit is rejected before money moves. | `PRACTICAL_GUIDANCE` |
| Route refunds above the threshold to a person through the SDK's approval callback, so they run only after explicit human approval. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Code documentation: Handle approvals and user input – Handle tool approval requests](https://code.claude.com/docs/en/agent-sdk/user-input#handle-tool-approval-requests) (source: references)
- [Claude Code documentation: Securely deploying AI agents – Least privilege](https://code.claude.com/docs/en/agent-sdk/secure-deployment#least-privilege) (source: references)
- [Claude Code documentation: Configure permissions – How permissions are evaluated](https://code.claude.com/docs/en/agent-sdk/permissions#how-permissions-are-evaluated) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 3 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_029_evidence.json](Question_output/Question_016_030/Question_029/Question_029_evidence.json)
- [Question_029_takeaways.md](Question_output/Question_016_030/Question_029/Question_029_takeaways.md)
- [Question_029_evidence.md](Question_output/Question_016_030/Question_029/Question_029_evidence.md)

# Question 30

## Situation

A document assistant sends about 70,000 input tokens per request and needs room for detailed output and tool results as the session continues.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Before each request, count the complete input with the token counting endpoint, including the system prompt, history, tools, and documents, and keep that total plus max_tokens and expected tool results within the context window, compacting history when needed.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- context window
- token counting endpoint
- tool results
- compacting history

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Count the complete input with the token counting endpoint, including system prompt, history, and tool definitions, and keep that total plus max_tokens and expected tool results within the window. | `PRACTICAL_GUIDANCE` |
| Check the total before each request and compact history when needed. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Context windows – How the context window works](https://platform.claude.com/docs/en/build-with-claude/context-windows#how-the-context-window-works) (source: references)
- [Claude Platform documentation: Token counting – How to count message tokens](https://platform.claude.com/docs/en/build-with-claude/token-counting#how-to-count-message-tokens) (source: references)
- [Claude Platform documentation: Context windows – Context window overflow behavior](https://platform.claude.com/docs/en/build-with-claude/context-windows#context-window-overflow-behavior) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 3 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_030_evidence.json](Question_output/Question_016_030/Question_030/Question_030_evidence.json)
- [Question_030_takeaways.md](Question_output/Question_016_030/Question_030/Question_030_takeaways.md)
- [Question_030_evidence.md](Question_output/Question_016_030/Question_030/Question_030_evidence.md)

# Question 31

## Situation

A healthcare assistant summarizing patient records for authorized clinicians across three clinics faces privacy exposure because source files contain unnecessary identifiers and the retrieval layer returns records from any clinic.

Verification: **SUPPORTED** (95/100)

## Solution

Strip fields the summaries do not need, such as insurance numbers and home addresses, before adding any record to the request sent to Claude for summarization, and check the clinician's clinic and authorization before retrieval so that only records the clinician may see are fetched for the request.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- Data minimization
- Authorization

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- relying on the model to discard data it should never have received

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Strip fields the summaries do not need before adding records to the request sent to Claude. | `PRACTICAL_GUIDANCE` |
| Check the clinician's clinic and authorization before retrieval so that only records the clinician may see are fetched. | `PRACTICAL_GUIDANCE` |
| Enforce and audit the authorization boundary in application code. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (95/100)

## Links

- [Claude Platform documentation: API and data retention – PHI handling guidelines](https://platform.claude.com/docs/en/manage-claude/api-and-data-retention#phi-handling-guidelines) (source: references)
- [Claude Code documentation: Securely deploying AI agents – Least privilege](https://code.claude.com/docs/en/agent-sdk/secure-deployment#least-privilege) (source: references)
- [Claude Platform documentation: Files API – How the Files API works](https://platform.claude.com/docs/en/build-with-claude/files#how-the-files-api-works) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_031_evidence.json](Question_output/Question_031_045/Question_031/Question_031_evidence.json)
- [Question_031_takeaways.md](Question_output/Question_031_045/Question_031/Question_031_takeaways.md)
- [Question_031_evidence.md](Question_output/Question_031_045/Question_031/Question_031_evidence.md)

# Question 32

## Situation

A bank must prove that its four account closure steps are never skipped or reordered, regardless of Claude's output.

Verification: **SUPPORTED** (100/100)

## Solution

Code the four steps as a fixed sequence with a programmatic gate between each one, call Claude only to draft the evidence summaries, and write each step's completion to the audit log as it happens.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- fixed sequence
- programmatic checks
- audit log

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- prompt chaining

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Code the four steps as a fixed sequence with a programmatic gate between each one, call Claude only to draft the evidence summaries, and write each step's completion to the audit log as it happens. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Anthropic Engineering: Building Effective AI Agents – Workflow: Prompt chaining](https://www.anthropic.com/engineering/building-effective-agents#workflow-prompt-chaining) (source: references)
- [Anthropic Engineering: Building Effective AI Agents – When (and when not) to use agents](https://www.anthropic.com/engineering/building-effective-agents#when-and-when-not-to-use-agents) (source: references)
- [Anthropic Engineering: Building Effective AI Agents – Workflow: Parallelization](https://www.anthropic.com/engineering/building-effective-agents#workflow-parallelization) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (100/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_032_evidence.json](Question_output/Question_031_045/Question_032/Question_032_evidence.json)
- [Question_032_takeaways.md](Question_output/Question_031_045/Question_032/Question_032_takeaways.md)
- [Question_032_evidence.md](Question_output/Question_031_045/Question_032/Question_032_evidence.md)

# Question 33

## Situation

A Claude translation assistant has inconsistent output quality and a 420-line system prompt containing duplicate terminology rules, conflicting tone requirements, and instructions for retired workflows.

Verification: **SUPPORTED** (100/100)

## Solution

Audit duplicates, conflicts, and obsolete guidance, rewrite the prompt into clear, current instructions without unnecessary repetition and with one consistent set of terminology and tone rules, then evaluate the revised prompt on representative translations.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- system prompt
- context as a finite attention budget

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Audit duplicate, conflicting, and obsolete guidance before further tuning, then rewrite the prompt into clear, current instructions that avoid unnecessary repetition. | `PRACTICAL_GUIDANCE` |
| Use clear, direct instructions in simple language at the right altitude. | `ANTHROPIC_RECOMMENDATION` |
| Leave one consistent set of terminology and tone rules in the rewritten prompt. | `PRACTICAL_GUIDANCE` |
| Evaluate the revised prompt on representative translations. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Prompting best practices – Be clear and direct](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#be-clear-and-direct) (source: references)
- [Anthropic Engineering: Effective context engineering for AI agents – The anatomy of effective context](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents#the-anatomy-of-effective-context) (source: references)
- [Claude Platform documentation: Define success criteria and build evaluations – Build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#build-evaluations) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_033_evidence.json](Question_output/Question_031_045/Question_033/Question_033_evidence.json)
- [Question_033_takeaways.md](Question_output/Question_031_045/Question_033/Question_033_takeaways.md)
- [Question_033_evidence.md](Question_output/Question_031_045/Question_033/Question_033_evidence.md)

# Question 34

## Situation

A regulated extraction service must migrate from the retiring Claude Sonnet 4.5 while preserving its accuracy requirements and addressing incompatible request settings.

Verification: **SUPPORTED** (100/100)

## Solution

Follow the Sonnet 5.5 migration guide: replace the prefill with structured outputs, remove the sampling parameter, recount tokens, then pass the existing evaluations before switching.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- JSON
- tokenizer
- token counts
- evaluations

Verification: **SUPPORTED** (90/100)

## Agentic Engineering Concepts

- assistant prefill
- structured outputs

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Follow the Sonnet 5.5 migration guide: replace the prefill with structured outputs, remove the sampling parameter, recount tokens, then pass the existing evaluations before switching. | `DOCUMENTATION_BASED_PRACTICE` |
| Recheck token counts and costs. | `PRACTICAL_GUIDANCE` |
| Start well before November 30 to leave time to fix anything the evaluations reveal. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Migrating to Claude Sonnet 5.5 – Migrating from Claude Sonnet 4.5 or earlier](https://platform.claude.com/docs/en/models/sonnet-5-5/migration-guide#migrating-from-sonnet-45) (source: references)
- [Claude Platform documentation: Model deprecations – 2026-09-30: Claude Sonnet 4.5 model](https://platform.claude.com/docs/en/about-claude/model-deprecations#2026-09-30-claude-sonnet-4-5-model) (source: references)
- [Claude Platform documentation: Migrating to Claude Sonnet 5.5 – Request requirements](https://platform.claude.com/docs/en/models/sonnet-5-5/migration-guide#request-requirements) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_034_evidence.json](Question_output/Question_031_045/Question_034/Question_034_evidence.json)
- [Question_034_takeaways.md](Question_output/Question_031_045/Question_034/Question_034_takeaways.md)
- [Question_034_evidence.md](Question_output/Question_031_045/Question_034/Question_034_evidence.md)

# Question 35

## Situation

A maintenance agent deleting obsolete files from a shared production storage bucket risks removing active customer assets through a wrong interpretation.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Give the agent read-only access to produce a deletion plan, then delete only approved files through a narrowly scoped deletion tool.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- audit record

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- read-only access
- deletion plan
- narrowly scoped deletion tool
- human decision
- least-privilege principle

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Give the agent read-only access to produce a deletion plan, then delete only approved files through a narrowly scoped deletion tool. | `PRACTICAL_GUIDANCE` |
| Keep routine analysis automated and use a lightweight approval step for low-risk plans. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Securely deploying AI agents – Least privilege](https://code.claude.com/docs/en/agent-sdk/secure-deployment#least-privilege) (source: references)
- [Claude Code documentation: Configure permissions – Allow and deny rules](https://code.claude.com/docs/en/agent-sdk/permissions#allow-and-deny-rules) (source: references)
- [Claude Code documentation: Handle approvals and user input – Handle tool approval requests](https://code.claude.com/docs/en/agent-sdk/user-input#handle-tool-approval-requests) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 2 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_035_evidence.json](Question_output/Question_031_045/Question_035/Question_035_evidence.json)
- [Question_035_takeaways.md](Question_output/Question_031_045/Question_035/Question_035_takeaways.md)
- [Question_035_evidence.md](Question_output/Question_031_045/Question_035/Question_035_evidence.md)

# Question 36

## Situation

A benefits application sends user-entered case details to Claude for recommendations that can automatically trigger payments, exposing both the model input and the payment workflow to risk.

Verification: **SUPPORTED** (95/100)

## Solution

Validate and sanitize incoming form fields, keep user-submitted case text separate from trusted instructions using labeled tags, and validate the structured recommendation against its schema and applicable benefit rules before it triggers the payment workflow.

Verification: **SUPPORTED** (95/100)

## CS Concepts

- structured recommendation
- schema
- field validation
- sanitize incoming form fields
- labeled tags
- Schema validation
- benefit-rule checks

Verification: **UNSUPPORTED** (25/100)

## Agentic Engineering Concepts

- untrusted input
- trusted instructions
- instructions meant to steer the model
- Deterministic validation between Claude and the workflow

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Validate and sanitize incoming form fields, and keep user-submitted case text clearly separated from trusted instructions, for example inside labeled tags | `PRACTICAL_GUIDANCE` |
| Validate the structured recommendation against its schema and the applicable benefit rules before anything triggers the payment workflow | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (85/100)

## Links

- [Claude Platform documentation: Mitigate jailbreaks and prompt injections – Jailbreaks and direct prompt injection](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks#jailbreaks-and-direct-prompt-injection) (source: references)
- [Claude Platform documentation: Structured outputs – Invalid outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#invalid-outputs) (source: references)
- [Claude Code documentation: Securely deploying AI agents – Least privilege](https://code.claude.com/docs/en/agent-sdk/secure-deployment#least-privilege) (source: references)

## Overall Verification

**FAIL** (25/100): Fields: 2 supported, 2 needing review, 1 unsupported/quotation-not-found; verification status: FAIL; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_036_evidence.json](Question_output/Question_031_045/Question_036/Question_036_evidence.json)
- [Question_036_takeaways.md](Question_output/Question_031_045/Question_036/Question_036_takeaways.md)
- [Question_036_evidence.md](Question_output/Question_031_045/Question_036/Question_036_evidence.md)

# Question 37

## Situation

A claims application needs a stable contract for automatically applying Claude eligibility decisions while preventing malformed, refused, or cut-off responses from updating customer records.

Verification: **SUPPORTED** (100/100)

## Solution

Define the decision schema with structured outputs, check stop_reason for refusal or max_tokens before parsing, and validate the decision against business rules before updating customer records.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- decision schema
- parsing
- Business-rule validation
- stable contract

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- structured outputs
- stop_reason
- refusal
- max_tokens

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Define the decision schema with structured outputs, check stop_reason for refusal or max_tokens before parsing, and validate the decision against business rules before updating. | `PRACTICAL_GUIDANCE` |
| Retry rejected decisions or route them to a person so no record is updated on bad data. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Structured outputs – How it works](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#how-it-works) (source: references)
- [Claude Platform documentation: Structured outputs – Invalid outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#invalid-outputs) (source: references)
- [Claude Platform documentation: Stop reasons and fallback – Always check stop_reason](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons#always-check-stop-reason) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_037_evidence.json](Question_output/Question_031_045/Question_037/Question_037_evidence.json)
- [Question_037_takeaways.md](Question_output/Question_031_045/Question_037/Question_037_takeaways.md)
- [Question_037_evidence.md](Question_output/Question_031_045/Question_037/Question_037_evidence.md)

# Question 38

## Situation

A product team without platform engineers needs agents that run for up to an hour per task in isolated sandboxes and let users check back later, without the team running container scheduling, session storage, or an agent loop.

Verification: **SUPPORTED** (100/100)

## Solution

Use Claude Managed Agents, defining the agent and its environment once and starting a session per task, then fetch results from the persisted event history later.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- container scheduling
- session storage
- API

Verification: **SUPPORTED** (90/100)

## Agentic Engineering Concepts

- Claude Managed Agents
- agent harness
- agent loop
- tool execution
- isolated sandboxes
- session per task
- persisted event history
- asynchronous work

Verification: **SUPPORTED** (95/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use Claude Managed Agents, defining the agent and its environment once and starting a session per task, then fetch results from the persisted event history later | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Claude Managed Agents overview – When to use Claude Managed Agents](https://platform.claude.com/docs/en/managed-agents/overview#when-to-use-claude-managed-agents) (source: references)
- [Claude Platform documentation: Claude Managed Agents overview – How it works](https://platform.claude.com/docs/en/managed-agents/overview#how-it-works) (source: references)
- [Claude Code documentation: Agent SDK overview – Compare the Agent SDK to other Claude tools](https://code.claude.com/docs/en/agent-sdk/overview#compare-the-agent-sdk-to-other-claude-tools) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (90/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_038_evidence.json](Question_output/Question_031_045/Question_038/Question_038_evidence.json)
- [Question_038_takeaways.md](Question_output/Question_031_045/Question_038/Question_038_takeaways.md)
- [Question_038_evidence.md](Question_output/Question_031_045/Question_038/Question_038_evidence.md)

# Question 39

## Situation

A developer wants to begin an unrelated documentation update without prior debugging context influencing it while retaining the ability to return to the debugging session later.

Verification: **SUPPORTED** (100/100)

## Solution

Run /clear to start the documentation update with an empty context, and resume the saved debugging session later with /resume when needed.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- empty context
- debugging tool results or assumptions
- Claude Code saves the previous session
- resumed later with /resume

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Run /clear to start fresh with an empty context, and resume the saved debugging session later with /resume when needed. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Manage sessions – Manage context within a session](https://code.claude.com/docs/en/sessions#manage-context-within-a-session) (source: references)
- [Claude Code documentation: Manage sessions – Resume a session](https://code.claude.com/docs/en/sessions#resume-a-session) (source: references)
- [Claude Code documentation: Manage sessions – Branch a session](https://code.claude.com/docs/en/sessions#branch-a-session) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_039_evidence.json](Question_output/Question_031_045/Question_039/Question_039_evidence.json)
- [Question_039_takeaways.md](Question_output/Question_031_045/Question_039/Question_039_takeaways.md)
- [Question_039_evidence.md](Question_output/Question_031_045/Question_039/Question_039_evidence.md)

# Question 40

## Situation

A Claude expense-coding service has caused two failed nightly imports with malformed JSON records, while some well-formed records have also broken accounting rules.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Define the required schema, constrain Claude's output to that structure, and use local validation including a stop_reason check and business-rule checks on each record before forwarding valid records to the accounting connector, routing invalid records through an explicit error path inside the service.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## CS Concepts

- JSON
- schema
- Local validation
- business-rule checks
- error path

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- Structured outputs
- refusal
- max_tokens
- stop_reason

Verification: **SUPPORTED** (90/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Define the required schema, constrain Claude's output to that structure, and validate each record against the schema before forwarding it to the accounting connector. | `PRACTICAL_GUIDANCE` |
| Include a stop_reason check in local validation and apply business-rule checks to catch well-formed records with wrong values. | `PRACTICAL_GUIDANCE` |
| Route invalid records through an explicit error path inside the service. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Structured outputs – Invalid outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#invalid-outputs) (source: references)
- [Claude Platform documentation: Structured outputs – Why use structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#why-use-structured-outputs) (source: references)
- [Claude Platform documentation: Handling stop reasons – refusal](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons#refusal) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 3 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_040_evidence.json](Question_output/Question_031_045/Question_040/Question_040_evidence.json)
- [Question_040_takeaways.md](Question_output/Question_031_045/Question_040/Question_040_takeaways.md)
- [Question_040_evidence.md](Question_output/Question_031_045/Question_040/Question_040_evidence.md)

# Question 41

## Situation

A major dependency update renamed an MCP tool and broke a shared Claude Code plugin across every repository, exposing a need for reproducible installs and deliberate upgrades.

Verification: **SUPPORTED** (100/100)

## Solution

Declare each dependency in plugin.json with a semver range such as ~2.1.0, tag releases so the range resolves to tested versions, and widen the range only after testing the new major version.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## CS Concepts

- plugin dependencies
- semver range
- version constraint
- tagged release
- reproducible installs

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- None

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Declare each dependency in plugin.json with a semver range such as ~2.1.0. | `DOCUMENTATION_BASED_PRACTICE` |
| Tag releases so the range resolves to tested versions. | `PRACTICAL_GUIDANCE` |
| Widen the range only after testing the new major version. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Code documentation: Plugin dependencies – Declare a dependency with a version constraint](https://code.claude.com/docs/en/plugin-dependencies#declare-a-dependency-with-a-version-constraint) (source: explanation, references)
- [Claude Code documentation: Plugin dependencies – How a constraint resolves against tags](https://code.claude.com/docs/en/plugin-dependencies#how-a-constraint-resolves-against-tags) (source: references)
- [Claude Code documentation: Plugin dependencies – Confirm the resolved version](https://code.claude.com/docs/en/plugin-dependencies#confirm-the-resolved-version) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 2 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_041_evidence.json](Question_output/Question_031_045/Question_041/Question_041_evidence.json)
- [Question_041_takeaways.md](Question_output/Question_031_045/Question_041/Question_041_takeaways.md)
- [Question_041_evidence.md](Question_output/Question_031_045/Question_041/Question_041_evidence.md)

# Question 42

## Situation

A code-modernization agent often declines migrations or stops early with a partial plan after a 20,000-token task budget was added, although max_tokens per request remains unchanged.

Verification: **SUPPORTED** (100/100)

## Solution

Raise the task budget to fit the measured length of these tasks, and keep max_tokens as the hard per-request ceiling on output tokens.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- Task budgets
- agentic loop

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Raise the task budget before debugging other parameters. | `DOCUMENTATION_GUIDANCE` |
| Size budgets from measured per-task token spend rather than a fixed default. | `DOCUMENTATION_GUIDANCE` |
| Keep max_tokens as the hard per-request ceiling on output tokens. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Task budgets – Task budgets are advisory, not enforced](https://platform.claude.com/docs/en/build-with-claude/task-budgets#task-budgets-are-advisory-not-enforced) (source: references)
- [Claude Platform documentation: Task budgets – Choosing a budget](https://platform.claude.com/docs/en/build-with-claude/task-budgets#choosing-a-budget) (source: references)
- [Claude Platform documentation: Task budgets – When to use task budgets](https://platform.claude.com/docs/en/build-with-claude/task-budgets#when-to-use-task-budgets) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (100/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_042_evidence.json](Question_output/Question_031_045/Question_042/Question_042_evidence.json)
- [Question_042_takeaways.md](Question_output/Question_031_045/Question_042/Question_042_takeaways.md)
- [Question_042_evidence.md](Question_output/Question_031_045/Question_042/Question_042_evidence.md)

# Question 43

## Situation

A service receives rate_limit_error responses after launch traffic jumps from about 50 to 2,000 requests per minute, although valid requests succeed when replayed later.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Use the official Python SDK's built-in retries with exponential backoff that honors the retry-after header when present for individual 429s, and ramp launch traffic up gradually to avoid acceleration limits.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- rate limits
- exponential backoff
- retry-after header
- acceleration limits

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- None

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Let the SDK's built-in retries handle individual 429s with exponential backoff that honors the retry-after header when present. | `PRACTICAL_GUIDANCE` |
| Ramp launch traffic up gradually to avoid acceleration limits, for example by releasing to customer groups over several hours. | `PRACTICAL_GUIDANCE` |
| Use the request_id for support if errors persist. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Claude API errors – HTTP errors](https://platform.claude.com/docs/en/api/errors#http-errors) (source: explanation, references)
- [Claude Platform documentation: Python SDK – Retries](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/python#retries) (source: references)
- [Claude Platform documentation: Rate limits – About rate limits](https://platform.claude.com/docs/en/api/rate-limits#about-rate-limits) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_043_evidence.json](Question_output/Question_031_045/Question_043/Question_043_evidence.json)
- [Question_043_takeaways.md](Question_output/Question_031_045/Question_043/Question_043_takeaways.md)
- [Question_043_evidence.md](Question_output/Question_031_045/Question_043/Question_043_evidence.md)

# Question 44

## Situation

A team is replacing a trusted but undocumented prototype document classifier with a production service that must match or beat it and support rollback.

Verification: **SUPPORTED** (100/100)

## Solution

First capture the prototype's behavior as a baseline evaluation set from representative labeled documents, then version the production candidate and compare it with that baseline before users move to it, keeping the prototype available until the candidate passes for rollback.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- baseline evaluation set
- representative labeled documents
- Versioning
- regression suite
- rollback

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- None

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Build a baseline evaluation set from representative labeled documents to make the prototype's behavior measurable. | `PRACTICAL_GUIDANCE` |
| Version the production candidate and compare it against the baseline before users move to it. | `PRACTICAL_GUIDANCE` |
| Use the baseline as a regression suite for later changes. | `PRACTICAL_GUIDANCE` |
| Keep the prototype available until the candidate passes to provide a rollback path. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Define success criteria and build evaluations – Build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#build-evaluations) (source: references)
- [Anthropic Engineering: Demystifying evals for AI agents – Capability vs. regression evals](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#capability-vs-regression-evals) (source: references)
- [Anthropic Engineering: Demystifying evals for AI agents – Collect tasks for the initial eval dataset](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#collect-tasks-for-the-initial-eval-dataset) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (95/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_044_evidence.json](Question_output/Question_031_045/Question_044/Question_044_evidence.json)
- [Question_044_takeaways.md](Question_output/Question_031_045/Question_044/Question_044_takeaways.md)
- [Question_044_evidence.md](Question_output/Question_031_045/Question_044/Question_044_evidence.md)

# Question 45

## Situation

A fraud-analysis prompt performs well on ordinary cases but misses long chains of evidence across many transactions despite prompt improvements.

Verification: **SUPPORTED** (100/100)

## Solution

Enable adaptive thinking with a higher effort setting for the complex-case route only, then re-run the labeled set of complex cases to confirm the gap closes at an acceptable cost and latency.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- labeled set
- latency

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- multi-step reasoning
- adaptive thinking
- thinking blocks
- effort parameter
- complex-case route

Verification: **SUPPORTED** (95/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Enable adaptive thinking with a higher effort setting for the complex-case route only, then re-run the labeled set of complex cases to confirm the gap closes at an acceptable cost and latency. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Effort – How effort works](https://platform.claude.com/docs/en/build-with-claude/effort#how-effort-works) (source: references)
- [Claude Platform documentation: Effort – Effort with thinking](https://platform.claude.com/docs/en/build-with-claude/effort#effort-with-thinking) (source: references)
- [Claude Platform documentation: Extended thinking – Migrating to adaptive thinking](https://platform.claude.com/docs/en/build-with-claude/extended-thinking#migrating-to-adaptive-thinking) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (95/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_045_evidence.json](Question_output/Question_031_045/Question_045/Question_045_evidence.json)
- [Question_045_takeaways.md](Question_output/Question_031_045/Question_045/Question_045_takeaways.md)
- [Question_045_evidence.md](Question_output/Question_031_045/Question_045/Question_045_evidence.md)

# Question 46

## Situation

A research agent loads full web pages and long PDFs into its main conversation, and its answers become less reliable after a dozen steps.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Define a source-analysis subagent that reads each page in its own context window and returns only concise, sourced findings to the main agent.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- None

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- source-analysis subagent
- context window
- intermediate tool calls
- concurrently

Verification: **NEEDS_HUMAN_REVIEW** (75/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Define a source-analysis subagent that reads each page in its own context window and returns only concise, sourced findings to the main agent. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Subagents in the SDK – Benefits of using subagents](https://code.claude.com/docs/en/agent-sdk/subagents#benefits-of-using-subagents) (source: references)
- [Claude Platform documentation: Context windows – How the context window works](https://platform.claude.com/docs/en/build-with-claude/context-windows#how-the-context-window-works) (source: references)
- [Anthropic Engineering: Effective context engineering for AI agents – Context engineering for long-horizon tasks](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents#context-engineering-for-long-horizon-tasks) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (75/100): Fields: 3 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_046_evidence.json](Question_output/Question_046_053/Question_046/Question_046_evidence.json)
- [Question_046_takeaways.md](Question_output/Question_046_053/Question_046/Question_046_takeaways.md)
- [Question_046_evidence.md](Question_output/Question_046_053/Question_046/Question_046_evidence.md)

# Question 47

## Situation

A multilingual help desk handles about two million routine requests a day and a few thousand billing disputes requiring careful multi-step reasoning, while seeking to reduce model spend without lowering measured dispute quality.

Verification: **SUPPORTED** (100/100)

## Solution

Classify each request first, route routine requests to a fast, low-cost model and disputes to a more capable model, and confirm each route against its own evaluation set before release.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- classification
- evaluation set

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- Routing
- multi-step reasoning

Verification: **SUPPORTED** (95/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use routing when distinct categories are better handled separately. | `ANTHROPIC_RECOMMENDATION` |
| Classify each request and route routine ones to a fast, low-cost model and disputes to a more capable model. | `PRACTICAL_GUIDANCE` |
| Confirm each route against its own evaluation set before release. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Anthropic Engineering: Building Effective AI Agents – Workflow: Routing](https://www.anthropic.com/engineering/building-effective-agents#workflow-routing) (source: explanation, references)
- [Claude Platform documentation: Choosing the right model – Combine models](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model#combine-models) (source: references)
- [Claude Platform documentation: Choosing the right model – Decide whether to upgrade or change models](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model#decide-whether-to-upgrade-or-change-models) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (95/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_047_evidence.json](Question_output/Question_046_053/Question_047/Question_047_evidence.json)
- [Question_047_takeaways.md](Question_output/Question_046_053/Question_047/Question_047_takeaways.md)
- [Question_047_evidence.md](Question_output/Question_046_053/Question_047/Question_047_evidence.md)

# Question 48

## Situation

Archive teams using Claude in different applications need reusable cataloging procedures and live collection lookups without copying application code between teams.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Solution

Package independently installable cataloging procedures as a Skill and expose live collection service operations through one shared MCP server interface for compatible applications, without copying application code between teams.

Verification: **SUPPORTED** (95/100)

## CS Concepts

- standard protocol

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- Skill
- MCP server
- Skills load progressively
- tools, resources, and prompts

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Package procedures as a Skill and expose shared service operations through an MCP server for independent teams. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Agent Skills overview – How Skills work](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview#how-skills-work) (source: references)
- [Model Context Protocol: Architecture overview – Primitives](https://modelcontextprotocol.io/docs/learn/architecture#primitives) (source: references)
- [Claude Code documentation: Extend Claude Code – Compare similar features](https://code.claude.com/docs/en/features-overview#compare-similar-features) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 3 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_048_evidence.json](Question_output/Question_046_053/Question_048/Question_048_evidence.json)
- [Question_048_takeaways.md](Question_output/Question_046_053/Question_048/Question_048_takeaways.md)
- [Question_048_evidence.md](Question_output/Question_046_053/Question_048/Question_048_evidence.md)

# Question 49

## Situation

A TypeScript service stores incomplete Claude reports as complete because it checks only HTTP status codes and misses overloaded_error events after streaming begins.

Verification: **SUPPORTED** (100/100)

## Solution

Handle error events inside the stream as failures, keep the text received so far, and resume with a continuation request containing the partial response and an instruction to continue for Claude 4.6 and later models before storing a complete report.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- HTTP status codes
- error events
- stream
- overloaded_error
- HTTP 529
- non-streaming request

Verification: **SUPPORTED** (90/100)

## Agentic Engineering Concepts

- continuation request

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Handle error events inside the stream as failures, keep the text received so far, and resume with a continuation request before storing a complete report. | `ANTHROPIC_RECOMMENDATION` |
| For Claude 4.6 and later models, capture the partial response and send a new request with a user message containing it and an instruction to continue. | `ANTHROPIC_RECOMMENDATION` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Streaming messages – Error events](https://platform.claude.com/docs/en/build-with-claude/streaming#error-events) (source: references)
- [Claude Platform documentation: Streaming messages – Claude 4.6 and later](https://platform.claude.com/docs/en/build-with-claude/streaming#claude-4-6-and-later) (source: references)
- [Claude Platform documentation: Streaming messages – Error recovery best practices](https://platform.claude.com/docs/en/build-with-claude/streaming#error-recovery-best-practices) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_049_evidence.json](Question_output/Question_046_053/Question_049/Question_049_evidence.json)
- [Question_049_takeaways.md](Question_output/Question_046_053/Question_049/Question_049_takeaways.md)
- [Question_049_evidence.md](Question_output/Question_046_053/Question_049/Question_049_evidence.md)

# Question 50

## Situation

A booking assistant has a broad brief to reserve appointments correctly and work reliably, while the team is splitting requirements between a functional specification and a service-level objective.

Verification: **SUPPORTED** (100/100)

## Solution

The functional specification must require each successful booking to return the provider, time, and a confirmation ID matching the record created in the scheduling system, and require the assistant to offer up to three of the nearest free slots for the same provider when a requested slot is taken rather than booking a different provider.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- functional specification
- service-level objective
- scenario tests
- system of record

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- None

Verification: **NEEDS_HUMAN_REVIEW** (0/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Write booking scenario tests for the assistant’s behavior when a requested slot is taken. | `PRACTICAL_GUIDANCE` |
| Verify successful bookings by comparing the response with the created record. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Define success criteria and build evaluations – Define your success criteria](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#define-your-success-criteria) (source: references)
- [Claude Platform documentation: Define success criteria and build evaluations – Common success criteria](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#common-success-criteria) (source: references)
- [Claude Platform documentation: Reducing latency – How to measure latency](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-latency#how-to-measure-latency) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (0/100): Fields: 4 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_050_evidence.json](Question_output/Question_046_053/Question_050/Question_050_evidence.json)
- [Question_050_takeaways.md](Question_output/Question_046_053/Question_050/Question_050_takeaways.md)
- [Question_050_evidence.md](Question_output/Question_046_053/Question_050/Question_050_evidence.md)

# Question 51

## Situation

Synchronous Claude calls inside async request handlers block the event loop, causing unrelated requests to time out under load.

Verification: **SUPPORTED** (100/100)

## Solution

Use AsyncAnthropic in the async handlers and await each Messages call, so the event loop serves other requests while responses are pending.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- async framework
- async request handlers
- synchronous call
- event loop
- asynchronous code
- Awaiting
- concurrently

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- None

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use AsyncAnthropic in the async handlers and await each Messages call, so the event loop serves other requests while responses are pending | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Python SDK – Async usage](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/python#async-usage) (source: references)
- [Claude Platform documentation: Python SDK – Using aiohttp for better concurrency](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/python#using-aiohttp-for-better-concurrency) (source: references)
- [Claude Platform documentation: Python SDK – Usage](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/python#usage) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (95/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_051_evidence.json](Question_output/Question_046_053/Question_051/Question_051_evidence.json)
- [Question_051_takeaways.md](Question_output/Question_046_053/Question_051/Question_051_takeaways.md)
- [Question_051_evidence.md](Question_output/Question_046_053/Question_051/Question_051_evidence.md)

# Question 52

## Situation

A retail product assistant's vague suitability and responsiveness requirements prevent infrastructure sizing and acceptance test design.

Verification: **SUPPORTED** (100/100)

## Solution

Define the available customer inputs and catalog data and the format and number of recommendations per response, and quantify responsiveness with a latency target at a stated percentile and expected peak request volume during the seasonal period.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- latency target
- percentile
- peak request volume
- output format
- labeled evaluation set
- load testing
- acceptance tests

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- retrieval

Verification: **UNSUPPORTED** (25/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Define the customer inputs available, the catalog data the assistant can use, and the format and number of recommendations expected in each response. | `PRACTICAL_GUIDANCE` |
| Quantify responsiveness with a latency target at a stated percentile and the expected peak request volume during the seasonal period. | `PRACTICAL_GUIDANCE` |
| Make operational and task success metrics specific and measurable. | `ANTHROPIC_RECOMMENDATION` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Define success criteria and build evaluations – Define your success criteria](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#define-your-success-criteria) (source: explanation, references)
- [Claude Platform documentation: Define success criteria and build evaluations – Common success criteria](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#common-success-criteria) (source: references)
- [Claude Platform documentation: Choosing the right model – Establish key criteria](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model#establish-key-criteria) (source: references)

## Overall Verification

**FAIL** (25/100): Fields: 3 supported, 1 needing review, 1 unsupported/quotation-not-found; verification status: FAIL; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_052_evidence.json](Question_output/Question_046_053/Question_052/Question_052_evidence.json)
- [Question_052_takeaways.md](Question_output/Question_046_053/Question_052/Question_052_takeaways.md)
- [Question_052_evidence.md](Question_output/Question_046_053/Question_052/Question_052_evidence.md)

# Question 53

## Situation

A legal comparison service repeatedly sends twelve base64-encoded master contracts in large, slow requests and sometimes attributes findings to the wrong contract, although each finding must name its source contract.

Verification: **SUPPORTED** (100/100)

## Solution

Upload each contract once to the Files API, then reference each file_id in its own document block, with a title that names the contract it holds.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- base64
- file_id

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- document blocks
- citations

Verification: **SUPPORTED** (90/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Upload each contract once to the Files API, then reference each file_id in its own document block, with a title that names the contract it holds. | `PRACTICAL_GUIDANCE` |
| Enable citations on the document blocks if the team needs passage-level evidence. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Files API – How the Files API works](https://platform.claude.com/docs/en/build-with-claude/files#how-the-files-api-works) (source: references)
- [Claude Platform documentation: Files API – Document blocks](https://platform.claude.com/docs/en/build-with-claude/files#document-blocks) (source: references)
- [Claude Platform documentation: Citations – How citations work](https://platform.claude.com/docs/en/build-with-claude/citations#how-citations-work) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (90/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

### Artifacts

- [Question_053_evidence.json](Question_output/Question_046_053/Question_053/Question_053_evidence.json)
- [Question_053_takeaways.md](Question_output/Question_046_053/Question_053/Question_053_takeaways.md)
- [Question_053_evidence.md](Question_output/Question_046_053/Question_053/Question_053_evidence.md)

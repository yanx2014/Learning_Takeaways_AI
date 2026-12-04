# Question 45

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Situation

Verdict: **SUPPORTED** (score 100/100)
Explanation: 1/1 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q45_situation

- Claim: Cache reads on the conversation history are much lower than expected when tool_choice changes during a long conversation despite stable tool definitions and system prompt.
- Claim type: fact
- Quotation:
  > A service caches its stable tool definitions and system prompt, then changes tool_choice at different stages of one long conversation to steer which tool Claude uses. Cache reads on the conversation history are much lower than expected, although the tools and system prompt never change.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly describes low conversation-history cache reads while tool_choice changes and the tool definitions and system prompt remain stable.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 1/1 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q45_solution

- Claim: Keep tool_choice constant across the conversation and steer tool use through prompt guidance in the messages, as changing tool_choice invalidates cached message blocks.
- Claim type: fact
- Quotation:
  > Keep tool_choice constant across the conversation and steer tool use through prompt guidance in the messages, as changing tool_choice invalidates cached message blocks
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The claim exactly matches the supplied correct answer and addresses the question’s cache invalidation scenario.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: CS Concepts

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q45_cs_cache

- Claim: cache
- Claim type: fact
- Quotation:
  > The cache follows the hierarchy tools, then system, then messages
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly describes the cache and its hierarchy.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q45_cs_hits

- Claim: cache hits
- Claim type: fact
- Quotation:
  > Which change best preserves cache hits?
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly asks how to preserve cache hits.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Agentic Engineering Concepts

Verdict: **SUPPORTED** (score 100/100)
Explanation: 4/4 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q45_agent_tool_choice

- Claim: tool_choice
- Claim type: fact
- Quotation:
  > then changes tool_choice at different stages of one long conversation
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question identifies changes to tool_choice as central to the cache-hit problem.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q45_agent_tools

- Claim: tool definitions
- Claim type: fact
- Quotation:
  > A service caches its stable tool definitions and system prompt
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly identifies stable tool definitions as part of the cached prefix.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q45_agent_system

- Claim: system prompt
- Claim type: fact
- Quotation:
  > A service caches its stable tool definitions and system prompt
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly identifies the system prompt as part of the stable cached prefix.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q45_agent_guidance

- Claim: prompt guidance
- Claim type: fact
- Quotation:
  > steer tool use through prompt guidance in the messages
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer recommends prompt guidance in messages to steer tool use.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **SUPPORTED** (score 100/100)
Explanation: 1/1 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q45_recommendation

- Claim: Keep tool_choice constant across the conversation and steer tool use through prompt guidance in the messages.
- Claim type: recommendation
- Quotation:
  > Keep tool_choice constant across the conversation and steer tool use through prompt guidance in the messages, as changing tool_choice invalidates cached message blocks
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation directly recommends keeping tool_choice constant and using message guidance to preserve cached conversation history.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Links

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 1 claim(s) assessed; material field issue(s): The field omits the referenced documentation links on structuring prompts and tracking cache performance.
Issues:
- The field omits the referenced documentation links on structuring prompts and tracking cache performance.

### Claim q45_link_invalidation

- Claim: Claude Platform documentation: Prompt caching – What invalidates the cache: https://platform.claude.com/docs/en/build-with-claude/prompt-caching#what-invalidates-the-cache
- Claim type: fact
- Quotation:
  > https://platform.claude.com/docs/en/build-with-claude/prompt-caching#what-invalidates-the-cache
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The referenced cache invalidation documentation directly addresses the tool_choice change and its effect on cached message blocks.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

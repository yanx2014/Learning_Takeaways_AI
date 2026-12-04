# Question 50

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Situation

Verdict: **SUPPORTED** (score 100/100)
Explanation: 1/1 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q50_situation_1

- Claim: An Agent SDK coding assistant handles file and shell tools less carefully after its coding standards are passed as a custom systemPrompt string
- Claim type: fact
- Quotation:
  > A team builds an internal coding assistant on the Agent SDK and passes its coding standards as a custom systemPrompt string. Since then, the agent handles its file and shell tools less carefully than Claude Code does.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly describes the custom systemPrompt and the subsequent less careful handling of file and shell tools.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q50_solution_1

- Claim: Use the claude_code system prompt preset
- Claim type: fact
- Quotation:
  > Use the claude_code system prompt preset and add the coding standards in its append field, keeping the default guidance
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly recommends using the claude_code system prompt preset.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q50_solution_2

- Claim: add the coding standards in its append field
- Claim type: fact
- Quotation:
  > Use the claude_code system prompt preset and add the coding standards in its append field, keeping the default guidance
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly says to add the coding standards in the preset's append field.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q50_solution_3

- Claim: keeping the default guidance
- Claim type: fact
- Quotation:
  > Use the claude_code system prompt preset and add the coding standards in its append field, keeping the default guidance
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly says to keep the default guidance.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: CS Concepts

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 3 claim(s) assessed; material field issue(s): “systemPrompt” and “system prompt” substantially duplicate the same concept. The field omits the claude_code preset and append customization, which are central to the solution.
Issues:
- “systemPrompt” and “system prompt” substantially duplicate the same concept.
- The field omits the claude_code preset and append customization, which are central to the solution.

### Claim q50_cs_1

- Claim: systemPrompt
- Claim type: fact
- Quotation:
  > A custom string passed as systemPrompt replaces the default prompt entirely.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly identifies systemPrompt as the parameter whose custom string replaces the default prompt.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q50_cs_2

- Claim: system prompt
- Claim type: fact
- Quotation:
  > Use the claude_code system prompt preset and add the coding standards in its append field, keeping the default guidance
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly recommends a system prompt preset to retain default guidance.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q50_cs_3

- Claim: file and shell tools
- Claim type: fact
- Quotation:
  > Since then, the agent handles its file and shell tools less carefully than Claude Code does.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly identifies file and shell tools as the affected tools.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Agentic Engineering Concepts

Verdict: **SUPPORTED** (score 100/100)
Explanation: 4/4 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q50_agentic_1

- Claim: claude_code system prompt preset
- Claim type: fact
- Quotation:
  > Use the claude_code system prompt preset and add the coding standards in its append field, keeping the default guidance
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly recommends the claude_code system prompt preset.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q50_agentic_2

- Claim: append
- Claim type: fact
- Quotation:
  > The documentation recommends the claude_code preset with append for a coding tool that needs product-specific rules such as coding standards.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends append to add product-specific coding standards to the preset.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q50_agentic_3

- Claim: tool guidance
- Claim type: fact
- Quotation:
  > The team then becomes responsible for the tool guidance and safety instructions that Claude Code's prompt normally supplies, which explains the change in behavior.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation identifies tool guidance as part of the prompt that a custom string replaces.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q50_agentic_4

- Claim: safety instructions
- Claim type: fact
- Quotation:
  > The team then becomes responsible for the tool guidance and safety instructions that Claude Code's prompt normally supplies, which explains the change in behavior.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation identifies safety instructions as part of the prompt that a custom string replaces.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **SUPPORTED** (score 100/100)
Explanation: 1/1 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q50_recommendation_1

- Claim: Use the claude_code system prompt preset with append for a coding tool that needs product-specific rules such as coding standards.
- Claim type: recommendation
- Quotation:
  > The documentation recommends the claude_code preset with append for a coding tool that needs product-specific rules such as coding standards.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends the claude_code preset with append for coding tools requiring product-specific rules such as coding standards.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Links

Verdict: **SUPPORTED** (score 95/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q50_link_1

- Claim: Claude Code documentation: Modifying system prompts – Decide on a starting point: https://code.claude.com/docs/en/agent-sdk/modifying-system-prompts#decide-on-a-starting-point
- Claim type: fact
- Quotation:
  > https://code.claude.com/docs/en/agent-sdk/modifying-system-prompts#decide-on-a-starting-point
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: The supplied reference URL points to the starting-point section, relevant to choosing a system prompt configuration for the coding assistant.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

### Claim q50_link_2

- Claim: Claude Code documentation: Modifying system prompts – Append to the claude_code preset: https://code.claude.com/docs/en/agent-sdk/modifying-system-prompts#append-to-the-claude_code-preset
- Claim type: fact
- Quotation:
  > https://code.claude.com/docs/en/agent-sdk/modifying-system-prompts#append-to-the-claude_code-preset
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The supplied reference URL identifies the preset append section, directly matching the recommended solution.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q50_link_3

- Claim: Claude Code documentation: Modifying system prompts – Custom system prompts: https://code.claude.com/docs/en/agent-sdk/modifying-system-prompts#custom-system-prompts
- Claim type: fact
- Quotation:
  > https://code.claude.com/docs/en/agent-sdk/modifying-system-prompts#custom-system-prompts
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: The supplied reference URL identifies the custom system prompts section, relevant to the team's current configuration and its consequences.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

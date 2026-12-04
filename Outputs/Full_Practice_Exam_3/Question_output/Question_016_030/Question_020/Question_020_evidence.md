# Question 20

## Evidence Audit

Overall verdict: **FAIL** (score 65/100)
Verification status: **FAIL** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Situation

Verdict: **SUPPORTED** (score 100/100)
Explanation: 1/1 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q20_situation_1

- Claim: A Messages API pull-request review bot ignores repository CLAUDE.md conventions that Claude Code follows
- Claim type: fact
- Quotation:
  > The team then builds a pull-request review bot on the Messages API that reads diffs from the same repository, but the bot's reviews ignore those conventions entirely.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly states that Claude Code follows the repository conventions while the Messages API review bot ignores them.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Solution

Verdict: **SUPPORTED** (score 100/100)
Explanation: 3/3 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q20_solution_1

- Claim: Load the conventions from CLAUDE.md in the bot's code
- Claim type: fact
- Quotation:
  > Load the conventions from CLAUDE.md in the bot's code and send them in the request's system field, then test the bot's reviews against sample diffs
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly instructs the developer to load the conventions from CLAUDE.md in the bot's code.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q20_solution_2

- Claim: send them in the request's system field
- Claim type: fact
- Quotation:
  > Load the conventions from CLAUDE.md in the bot's code and send them in the request's system field, then test the bot's reviews against sample diffs
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly says to send the conventions in the request's system field.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q20_solution_3

- Claim: test the bot's reviews against sample diffs
- Claim type: fact
- Quotation:
  > Load the conventions from CLAUDE.md in the bot's code and send them in the request's system field, then test the bot's reviews against sample diffs
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The correct answer explicitly calls for testing the bot's reviews against sample diffs.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: CS Concepts

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 2 claim(s) assessed; material field issue(s): The field omits CLAUDE.md, the shared source of review conventions and a central concept in the question.
Issues:
- The field omits CLAUDE.md, the shared source of review conventions and a central concept in the question.

### Claim q20_cs_1

- Claim: Messages API
- Claim type: fact
- Quotation:
  > A direct Messages API request includes only what the application sends.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation identifies the Messages API as the interface used by the bot and distinguishes its request behavior from Claude Code.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q20_cs_2

- Claim: system field
- Claim type: fact
- Quotation:
  > Reading the conventions in the bot's code and placing them in the system field gives the API request the same guidance developers get in Claude Code, from one shared source.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly identifies the system field as the place to send the loaded review conventions.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Agentic Engineering Concepts

Verdict: **NEEDS_HUMAN_REVIEW** (score 85/100)
Explanation: 2 claim(s) assessed; material field issue(s): The field omits loading repository conventions into the Messages API system field and testing the bot against sample diffs.
Issues:
- The field omits loading repository conventions into the Messages API system field and testing the bot against sample diffs.

### Claim q20_agent_1

- Claim: CLAUDE.md
- Claim type: fact
- Quotation:
  > CLAUDE.md is a Claude Code feature: Claude Code loads it at the start of each session.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation identifies CLAUDE.md as the source of review conventions automatically loaded by Claude Code.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q20_agent_2

- Claim: mid-conversation system message
- Claim type: fact
- Quotation:
  > If the bot later needs an instruction that applies only partway through a review, a mid-conversation system message after a user turn is the place for it.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **85/100**
- Relevance explanation: The explanation explicitly mentions a mid-conversation system message for instructions needed partway through a review.
- Composite score: **85**/100
- Final verdict: **NEEDS_HUMAN_REVIEW**
- Final explanation: Exact quotation match; semantic relevance 85/100 requires human review.

## Field: Recommendations

Verdict: **SUPPORTED** (score 100/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q20_recommendation_1

- Claim: Load the conventions from CLAUDE.md in the bot's code and send them in the request's system field, then test the bot's reviews against sample diffs.
- Claim type: recommendation
- Quotation:
  > Load the conventions from CLAUDE.md in the bot's code and send them in the request's system field, then test the bot's reviews against sample diffs
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends loading CLAUDE.md conventions into the system field and testing reviews against sample diffs.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q20_recommendation_2

- Claim: If an instruction applies only partway through a review, use a mid-conversation system message after a user turn.
- Claim type: recommendation
- Quotation:
  > If the bot later needs an instruction that applies only partway through a review, a mid-conversation system message after a user turn is the place for it.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends a mid-conversation system message after a user turn for an instruction needed partway through a review.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Links

Verdict: **UNSUPPORTED** (score 65/100)
Explanation: At least one claim is unsupported by its declared evidence.
Issues:
- The field omits the supplied prompting best practices reference on giving Claude a role.

### Claim q20_link_1

- Claim: Claude Platform documentation: Mid-conversation system messages – When to use a mid-conversation system message — https://platform.claude.com/docs/en/build-with-claude/mid-conversation-system-messages#when-to-use-a-mid-conversation-system-message
- Claim type: fact
- Quotation:
  > Claude Platform documentation: Mid-conversation system messages – When to use a mid-conversation system message
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **65/100**
- Relevance explanation: The link matches the explanation's cited source and addresses the optional mid-conversation instruction scenario.
- Composite score: **65**/100
- Final verdict: **UNSUPPORTED**
- Final explanation: Exact text match alone is insufficient; semantic relevance 65/100 is below threshold.

### Claim q20_link_2

- Claim: Claude Code documentation: How Claude remembers your project – CLAUDE.md files — https://code.claude.com/docs/en/memory#claude-md-files
- Claim type: fact
- Quotation:
  > Claude Code documentation: How Claude remembers your project – CLAUDE.md files
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The link matches a supplied reference and directly relates to the CLAUDE.md conventions central to the question.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q20_link_3

- Claim: Claude Platform documentation: Using the Messages API – System role in messages — https://platform.claude.com/docs/en/build-with-claude/working-with-messages#system-role-in-messages
- Claim type: fact
- Quotation:
  > Claude Platform documentation: Using the Messages API – System role in messages
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The link matches a supplied reference and directly relates to providing system instructions through the Messages API.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

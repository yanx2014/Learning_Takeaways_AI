# Question 20

## Evidence Audit

Overall verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Verification status: **NEEDS_HUMAN_REVIEW** (executed: true)
Execution mode: **SEQUENTIAL_SAME_MODEL**

## Field: Situation

Verdict: **SUPPORTED** (score 98/100)
Explanation: 2/2 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q20_situation_1

- Claim: An unattended Claude Code session opened a pull request for a rate-limiter feature
- Claim type: fact
- Quotation:
  > Claude Code worked unattended overnight on a rate-limiter feature and opened a pull request touching fourteen files, including tests it wrote itself.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly states that Claude Code worked unattended on a rate-limiter feature and opened a pull request.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q20_situation_2

- Claim: its own tests alone do not provide a dependable review
- Claim type: inference
- Quotation:
  > The tech lead wants a dependable review process before approval, without trusting that the session's own tests prove the work correct.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **98/100**
- Relevance explanation: The question states that the lead wants a dependable review without relying on the session's own tests as proof of correctness.
- Composite score: **98**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 98/100 meets the support threshold.

## Field: Solution

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 2 claim(s) assessed; material field issue(s): The field omits that Claude should iterate until the independent checks pass before opening the pull request.
Issues:
- The field omits that Claude should iterate until the independent checks pass before opening the pull request.

### Claim q20_solution_1

- Claim: Have Claude iterate against independent checks such as the existing test suite and build before opening the pull request
- Claim type: fact
- Quotation:
  > Give Claude a check it can run as part of the task, such as the existing test suite and build, so the session iterates until those independent checks pass before the pull request is opened
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **95/100**
- Relevance explanation: The source supports using existing tests and builds before opening the pull request, but specifies iteration until the checks pass.
- Composite score: **95**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 95/100 meets the support threshold.

### Claim q20_solution_2

- Claim: have a subagent review the diff in a fresh context against the plan and requirements, followed by human review of its findings and the diff
- Claim type: fact
- Quotation:
  > Have a subagent review the diff in a fresh context against the plan and requirements, then complete a human review of its findings and the diff
- Quotation source: `correct_answer`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The source directly supports fresh-context subagent review against the plan and requirements, followed by human review of the findings and diff.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: CS Concepts

Verdict: **SUPPORTED** (score 100/100)
Explanation: 4/4 claims supported; 0 require review; 0 unsupported; 0 quotation(s) not found.

### Claim q20_cs_1

- Claim: rate-limiter
- Claim type: fact
- Quotation:
  > Claude Code worked unattended overnight on a rate-limiter feature and opened a pull request touching fourteen files, including tests it wrote itself.
- Quotation source: `question`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The question explicitly identifies a rate-limiter as the feature under review.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q20_cs_2

- Claim: test suite
- Claim type: fact
- Quotation:
  > Anthropic's Claude Code guidance is to give Claude a way to verify its work: a test suite, a build, or another check that returns pass or fail.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation identifies an existing test suite as an independent verification check.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q20_cs_3

- Claim: build
- Claim type: fact
- Quotation:
  > Anthropic's Claude Code guidance is to give Claude a way to verify its work: a test suite, a build, or another check that returns pass or fail.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation identifies a build as a check that can verify the work.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q20_cs_4

- Claim: diff
- Claim type: fact
- Quotation:
  > The guidance also recommends an adversarial review step: before treating a task as done, have a subagent review the diff in a fresh context against the plan and the criteria.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends reviewing the diff against the plan and criteria.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Agentic Engineering Concepts

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 3 claim(s) assessed; material field issue(s): The field omits human review of the subagent's findings and the diff, a required part of the second practice.
Issues:
- The field omits human review of the subagent's findings and the diff, a required part of the second practice.

### Claim q20_agentic_1

- Claim: independent checks
- Claim type: fact
- Quotation:
  > Give Claude a check it can run as part of the task, such as the existing test suite and build, so the session iterates until those independent checks pass before the pull request is opened
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The quotation explicitly recommends existing tests and builds as independent checks that Claude runs before opening the pull request.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q20_agentic_2

- Claim: fresh context
- Claim type: fact
- Quotation:
  > The guidance also recommends an adversarial review step: before treating a task as done, have a subagent review the diff in a fresh context against the plan and the criteria.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The quotation explicitly calls for a subagent to review the diff in a fresh context.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q20_agentic_3

- Claim: adversarial review
- Claim type: fact
- Quotation:
  > The guidance also recommends an adversarial review step: before treating a task as done, have a subagent review the diff in a fresh context against the plan and the criteria.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The quotation explicitly describes an adversarial review of the diff against the plan and criteria.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Recommendations

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 4 claim(s) assessed; material field issue(s): The recommendations omit that the existing suite and build should pass before the pull request is opened.
Issues:
- The recommendations omit that the existing suite and build should pass before the pull request is opened.

### Claim q20_recommendation_1

- Claim: Give Claude a way to verify its work with a test suite, build, or another pass-or-fail check, and have it iterate until the check passes.
- Claim type: recommendation
- Quotation:
  > Anthropic's Claude Code guidance is to give Claude a way to verify its work: a test suite, a build, or another check that returns pass or fail. Claude then runs the check, reads the result, and iterates until it passes.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends a pass-or-fail check and iteration until it passes.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q20_recommendation_2

- Claim: Use the existing test suite and build, not only tests written in the same session, to provide an independent signal.
- Claim type: recommendation
- Quotation:
  > Using the existing test suite and build, not only tests written in the same session, gives an independent signal.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation directly supports using the existing suite and build as an independent signal.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q20_recommendation_3

- Claim: Before treating a task as done, have a subagent review the diff in a fresh context against the plan and criteria.
- Claim type: recommendation
- Quotation:
  > The guidance also recommends an adversarial review step: before treating a task as done, have a subagent review the diff in a fresh context against the plan and the criteria.
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation explicitly recommends a fresh-context subagent review against the plan and criteria before completion.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q20_recommendation_4

- Claim: Complete a human review of the subagent's findings and the diff.
- Claim type: recommendation
- Quotation:
  > Have a subagent review the diff in a fresh context against the plan and requirements, then complete a human review of its findings and the diff
- Quotation source: `explanation`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The explanation directly calls for human review of the subagent's findings and the diff.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

## Field: Links

Verdict: **NEEDS_HUMAN_REVIEW** (score 89/100)
Explanation: 2 claim(s) assessed; material field issue(s): The field omits the supplied reference to the Claude Code documentation section on avoiding common failure patterns.
Issues:
- The field omits the supplied reference to the Claude Code documentation section on avoiding common failure patterns.

### Claim q20_link_1

- Claim: Claude Code documentation: Best practices for Claude Code – Give Claude a way to verify its work: https://code.claude.com/docs/en/best-practices#give-claude-a-way-to-verify-its-work
- Claim type: fact
- Quotation:
  > https://code.claude.com/docs/en/best-practices#give-claude-a-way-to-verify-its-work
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The supplied reference URL exactly matches the link and targets the verification practice central to the first correct answer.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

### Claim q20_link_2

- Claim: Claude Code documentation: Best practices for Claude Code – Add an adversarial review step: https://code.claude.com/docs/en/best-practices#add-an-adversarial-review-step
- Claim type: fact
- Quotation:
  > https://code.claude.com/docs/en/best-practices#add-an-adversarial-review-step
- Quotation source: `references`
- Text match: **EXACT_MATCH** (derived score: 100/100)
- Semantic status: **EXECUTED**
- Semantic relevance: **100/100**
- Relevance explanation: The supplied reference URL exactly matches the link and targets the adversarial review practice central to the second correct answer.
- Composite score: **100**/100
- Final verdict: **SUPPORTED**
- Final explanation: Exact quotation match; semantic relevance 100/100 meets the support threshold.

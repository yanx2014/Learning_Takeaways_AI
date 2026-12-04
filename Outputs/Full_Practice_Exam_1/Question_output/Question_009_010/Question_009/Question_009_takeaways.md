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

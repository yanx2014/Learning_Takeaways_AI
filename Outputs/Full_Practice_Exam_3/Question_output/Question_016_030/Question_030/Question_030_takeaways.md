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

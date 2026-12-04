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

# Question 21

## Situation

A support assistant using embeddings and BM25 often misses manual chunks that do not identify their product.

Verification: **SUPPORTED** (100/100)

## Solution

Use Claude to generate a short chunk-specific context from the full document, including the product and section, and prepend it to each chunk before embedding and BM25 indexing.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- embeddings
- BM25
- BM25 indexing

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- Contextual Retrieval
- prompt caching

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use Claude to write a short chunk-specific context, such as the product and the section, and prepend it to each chunk before embedding and BM25 indexing. | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Anthropic: Introducing Contextual Retrieval – Introducing Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval#introducing-contextual-retrieval) (source: references)
- [Anthropic: Introducing Contextual Retrieval – Implementing Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval#implementing-contextual-retrieval) (source: references)
- [Anthropic: Introducing Contextual Retrieval – A note on simply using a longer prompt](<https://www.anthropic.com/news/contextual-retrieval#a-note-on-simply-using-a-longer-prompt>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

# Question 19

## Situation

A TypeScript SDK service must route all Claude API traffic through the company's outbound proxy, configured explicitly in the client, on Node.js and later Bun.

Verification: **SUPPORTED** (100/100)

## Solution

Pass fetchOptions to the Anthropic client with an undici ProxyAgent as the dispatcher on Node.js, and use the proxy fetch option on Bun.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- TypeScript SDK
- outbound proxy
- fetchOptions
- undici ProxyAgent
- dispatcher
- Node.js
- Bun
- proxy fetch option

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- None

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Pass fetchOptions to the Anthropic client with an undici ProxyAgent as the dispatcher on Node.js, and use the proxy fetch option on Bun. | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: TypeScript SDK – Configuring proxies](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/typescript#configuring-proxies) (source: references)
- [Claude Platform documentation: TypeScript SDK – Fetch options](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/typescript#fetch-options) (source: references)
- [Claude Platform documentation: TypeScript SDK – Customizing the fetch client](<https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/typescript#customizing-the-fetch-client>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

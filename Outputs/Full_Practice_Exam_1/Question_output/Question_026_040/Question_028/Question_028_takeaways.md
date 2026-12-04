# Question 28

## Situation

A Claude travel assistant requires several partner booking API keys and its own Anthropic API key at runtime, its repository is shared with contractors, and an audit found an old key in its history.

Verification: **SUPPORTED** (100/100)

## Solution

Keep partner keys in a secrets manager or uncommitted environment-specific configuration outside source control and load the required credentials at runtime.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- Anthropic API key
- API key
- secrets manager
- environment variables
- source control
- key management system
- scan repositories for secrets
- versioned code

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- Claude travel assistant
- partner booking APIs

Historical verification of previous classification: Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Load keys from environment variables or a secrets manager. | `ANTHROPIC_RECOMMENDATION` |
| Use a key management system where possible. | `ANTHROPIC_RECOMMENDATION` |
| Never share keys or commit them. | `ANTHROPIC_RECOMMENDATION` |
| Scan repositories for secrets. | `ANTHROPIC_RECOMMENDATION` |
| Revoke and replace the key found in history. | `PRACTICAL_GUIDANCE` |
| Limit access to the workloads that need each key. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Help Center: API Key Best Practices – Securely Handling API Keys with environment Variables and Secrets](https://support.claude.com/en/articles/9767949-api-key-best-practices-keeping-your-keys-safe-and-secure#h_83ebfce234) (source: references)
- [Claude Help Center: API Key Best Practices – Scan Repositories for Secrets](https://support.claude.com/en/articles/9767949-api-key-best-practices-keeping-your-keys-safe-and-secure#h_144cbc482a) (source: references)
- [Claude Help Center: API Key Best Practices – Use a Secure Key Management System (KMS)](https://support.claude.com/en/articles/9767949-api-key-best-practices-keeping-your-keys-safe-and-secure#h_cb258390eb) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

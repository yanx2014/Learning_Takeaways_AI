# Question 12

## Situation

A production Claude API key used by two customer-order services was exposed in a public GitHub repository for three days and shows usage from unfamiliar regions.

Verification: **SUPPORTED** (100/100)

## Solution

Immediately revoke the exposed key in the Console, create a replacement key, and store it in a secrets manager outside version control for both services.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- API key
- secrets manager
- version control

Verification: **SUPPORTED** (95/100)

## Agentic Engineering Concepts

- None

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Immediately revoke a suspected compromised key in the Console, generate a new key, and keep it in secure storage such as a secrets management system, out of version control. | `ANTHROPIC_RECOMMENDATION` |
| Move both services to the new key. | `PRACTICAL_GUIDANCE` |
| Afterward, investigate the activity and contact support if suspicious usage continues. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Help Center: What should I do if I suspect my API key has been compromised?](https://support.claude.com/en/articles/8384961-what-should-i-do-if-i-suspect-my-api-key-has-been-compromised) (source: references)
- [Claude Help Center: API Key Best Practices – Anthropic's Partnership with GitHub for API Key Protection](https://support.claude.com/en/articles/9767949-api-key-best-practices-keeping-your-keys-safe-and-secure#h_9689e97cd8) (source: references)
- [Claude Help Center: API Key Best Practices – Securely Handling API Keys with environment Variables and Secrets](https://support.claude.com/en/articles/9767949-api-key-best-practices-keeping-your-keys-safe-and-secure#h_83ebfce234) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (95/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

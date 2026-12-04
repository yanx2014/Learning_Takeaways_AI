# Question 27

## Situation

A production API key bundled in a mobile application can be extracted and used to send requests from anywhere.

Verification: **SUPPORTED** (100/100)

## Solution

Revoke the exposed key, move Claude calls to a backend that authenticates users and holds a new key in managed secrets, and have the app call that backend.

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## CS Concepts

- API key
- backend
- authenticates users
- managed secrets
- rate limits

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- None

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Do not distribute an API key to user devices. | `PRACTICAL_GUIDANCE` |
| Revoke the exposed key right away. | `PRACTICAL_GUIDANCE` |
| Move Claude calls to a backend that authenticates users and holds a new key in managed secrets, and have the app call that backend. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Help Center: API Key Best Practices – Never share your API key](https://support.claude.com/en/articles/9767949-api-key-best-practices-keeping-your-keys-safe-and-secure#h_0a553c3465) (source: references)
- [Claude Help Center: API Key Best Practices – Securely Handling API Keys with environment Variables and Secrets](https://support.claude.com/en/articles/9767949-api-key-best-practices-keeping-your-keys-safe-and-secure#h_83ebfce234) (source: references)
- [Claude Help Center: What should I do if I suspect my API key has been compromised?](https://support.claude.com/en/articles/8384961-what-should-i-do-if-i-suspect-my-api-key-has-been-compromised) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 3 supported, 3 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

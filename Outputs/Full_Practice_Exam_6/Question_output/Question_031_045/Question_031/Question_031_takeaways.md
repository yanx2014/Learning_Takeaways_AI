# Question 31

## Situation

Automatic minor SDK upgrades caused the type checker to fail in CI despite unchanged runtime behavior.

Verification: **SUPPORTED** (100/100)

## Solution

Pin an exact SDK version in the lockfile and upgrade on a regular schedule through a pull request that runs type checks and tests, as minor releases can change types.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- SemVer
- backward-incompatible changes
- static types
- runtime behavior
- lockfile
- reproducible
- type checks
- tests

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Agentic Engineering Concepts

- None

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Pin an exact SDK version in the lockfile. | `PRACTICAL_GUIDANCE` |
| Upgrade on a regular schedule through a pull request that runs type checks and tests. | `PRACTICAL_GUIDANCE` |

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Links

- [Claude Platform documentation: Python SDK – Semantic versioning](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/python#semantic-versioning) (source: references)
- [Claude Platform documentation: Python SDK – Determining the installed version](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/python#determining-the-installed-version) (source: references)
- [Claude Platform documentation: TypeScript SDK – Semantic versioning](https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/typescript#semantic-versioning) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 3 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

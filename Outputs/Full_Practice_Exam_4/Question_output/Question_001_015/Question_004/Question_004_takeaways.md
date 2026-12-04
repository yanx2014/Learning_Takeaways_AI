# Question 4

## Situation

An incorrect approach led Claude to edit eight files and a shell script to rewrite two generated files.

Verification: **NEEDS_HUMAN_REVIEW** (75/100)

## Solution

Use /rewind to restore code and conversation to the checkpoint before those prompts, then restore the script's two files with git, as rewind does not track Bash.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- version control

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- checkpointing

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Use /rewind to restore code and conversation to the checkpoint before those prompts, then restore the script's two files with git. | `PRACTICAL_GUIDANCE` |
| Use Git for permanent history. | `DOCUMENTATION_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Code documentation: Checkpointing – Rewind and summarize](https://code.claude.com/docs/en/checkpointing#rewind-and-summarize) (source: references)
- [Claude Code documentation: Checkpointing – Bash command changes not tracked](https://code.claude.com/docs/en/checkpointing#bash-command-changes-not-tracked) (source: references)
- [Claude Code documentation: Checkpointing – Not a replacement for version control](https://code.claude.com/docs/en/checkpointing#not-a-replacement-for-version-control) (source: references)


## Overall Verification

**NEEDS_HUMAN_REVIEW** (75/100): Fields: 5 supported, 1 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

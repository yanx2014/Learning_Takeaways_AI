# Question 11

## Situation

A support tool must classify customer screenshots by layout-dependent visual cues, but its pipeline sends Claude only OCR-extracted text.

Verification: **SUPPORTED** (98/100)

## Solution

Send each screenshot as an image content block in the same user message as the ticket text and labeling instructions, at a resolution where the badges and buttons stay legible.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- OCR-extracted text
- panel layout
- button states
- resolution

Verification: **SUPPORTED** (100/100)

## Agentic Engineering Concepts

- image content block
- user message
- labeling instructions
- vision support

Verification: **NEEDS_HUMAN_REVIEW** (89/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Send each screenshot as an image content block in the same user message as its ticket text and labeling instructions. | `PRACTICAL_GUIDANCE` |
| Send screenshots at a size where badges and greyed-out controls remain clearly visible. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Vision – Send images to Claude](https://platform.claude.com/docs/en/build-with-claude/vision#send-images-to-claude) (source: references)
- [Claude Platform documentation: Vision – Limitations](https://platform.claude.com/docs/en/build-with-claude/vision#limitations) (source: references)
- [Claude Platform documentation: Vision – Files API image example](<https://platform.claude.com/docs/en/build-with-claude/vision#files-api-image-example>) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (89/100): Fields: 4 supported, 2 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

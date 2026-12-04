# Question 44

## Situation

A form-processing app draws consistently shifted and scaled boxes on original 1920×1080 screenshots using Claude’s input-field coordinates.

Verification: **SUPPORTED** (100/100)

## Solution

Claude returns absolute pixel coordinates relative to the resized image it sees, so pre-resize the screenshot to the size Claude will use or rescale the returned coordinates to the original dimensions.

Verification: **SUPPORTED** (100/100)

## CS Concepts

- absolute pixel coordinates
- resizing
- aspect-preserving size
- pads the image
- rescale the returned coordinates

Verification: **SUPPORTED** (90/100)

## Agentic Engineering Concepts

- None

Verification: **SUPPORTED** (100/100)

## Recommendations

| Recommendation | Classification |
|---|---|
| Pre-resize the image to the size Claude will use, or rescale the returned coordinates back to the original dimensions. | `PRACTICAL_GUIDANCE` |

Verification: **SUPPORTED** (100/100)

## Links

- [Claude Platform documentation: Vision coordinates – How Claude resizes and pads images](https://platform.claude.com/docs/en/build-with-claude/vision-coordinates#how-claude-resizes-and-pads-images) (source: references)
- [Claude Platform documentation: Vision coordinates – Resize your image before uploading](https://platform.claude.com/docs/en/build-with-claude/vision-coordinates#resize-your-image-before-uploading) (source: references)
- [Claude Platform documentation: Vision coordinates – Rescale coordinates when you cannot pre-resize](https://platform.claude.com/docs/en/build-with-claude/vision-coordinates#rescale-coordinates-when-you-cannot-pre-resize) (source: references)

## Overall Verification

**NEEDS_HUMAN_REVIEW** (90/100): Fields: 5 supported, 0 needing review, 0 unsupported/quotation-not-found; verification status: NEEDS_HUMAN_REVIEW; execution mode: SEQUENTIAL_SAME_MODEL.
Execution mode: **SEQUENTIAL_SAME_MODEL**

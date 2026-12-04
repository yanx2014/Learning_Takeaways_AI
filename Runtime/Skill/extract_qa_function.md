# `extract_qa` Function Documentation

The complete function is maintained in `extract_qa.py` in this skill. This document describes the contract and source-section/link behavior.


## Inputs
- `input_file`: local HTML/MHTML path.
- `question_range`: non-empty list of positive integer question numbers.

## Outputs
Each extracted question has:
- `question_number`
- exact `question` text
- `correct_answers` in source order
- exact correct-answer `explanation`
- `links`: records with `title`, absolute HTTP(S) `url`, and `source_sections`.

## Link extraction
Links are extracted only from the question prompt, marked correct answer nodes, correct explanation, and References section. Links from incorrect options are excluded. URLs are deduplicated exactly, preserving first-seen order; if a URL appears in more than one allowed section, its `source_sections` array records each unique section. Only absolute HTTP(S) links are captured. Link extraction does not rewrite, shorten, or resolve URLs.

## Limitations
Udemy HTML can change structure. The function uses current selectors and stops with an explicit error when a requested question is absent or required extraction content is incomplete. Run the activation gate and regression tests after selector changes. Reference section link records are extracted by HTML structure, not inferred from link titles.

## Usage
```bash
python extract_qa.py "quiz_results.html" --question-range 1 2 --format json
# Default output: quiz_results_extracted_questions.json
```

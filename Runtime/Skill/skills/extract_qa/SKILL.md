---
name: extract_qa
description: Extract requested Udemy quiz-result questions, correct answers, explanations, and links from verified HTML/MHTML into a reusable Markdown or JSON artifact.
---

# extract_qa

## Goal
Extract source content once into a lightweight, reusable artifact that can be passed to `extract_qa_and_create_lessons` without repeating extraction.

## Activation and validation
- Only use when a user supplies HTML/MHTML that can be positively identified as Udemy quiz/results page containing question result containers, marked correct answers, and explanations.
- Confirm file format and page structure before extracting. Do not infer the requested question numbers; ask when missing.
- If any requested question is absent or extraction is incomplete, stop with an explicit error.
- Do not paraphrase question, correct answer, or explanation. Exclude incorrect options.

## Link capture
Use src/learning_takeaways/extraction/question_links.py through the extractor. Locate the unique balanced question container, then capture all absolute HTTP(S) anchors within it, preserving source order and deduplicating by URL. Retain title, source sections, and unscored character-span provenance. Do not fetch or score links. Duplicate/missing/overlapping containers fail extraction. Only the correct answer and its explanation are used for semantic text; link capture itself is exhaustive within the question container.

## Output
- Default output: Markdown following the packaged `extract_qa_output_format.md` standard, with each question separated by `---`. Include question number, verbatim question, correct answers, explanation, and links with source section tags.
- If user asks for JSON, emit the same data structure as the function: `question_number`, `question`, `correct_answers`, `explanation`, `links` (each link has `title`, `url`, `source_sections`).
- By default, write a file named `<input_stem>_extracted_questions.md` beside the input. For JSON, use `<input_stem>_extracted_questions.json`. A supplied `--output` path overrides this; `--stdout` explicitly prints instead.
- The Markdown output is intended to be reused directly as input to `extract_qa_and_create_lessons`; that downstream skill must validate it and skip re-extraction.

## Function and CLI
Use the bundled `extract_qa.py`. Function signature remains `extract_qa(input_file, question_range)`. CLI example:

```bash
python extract_qa.py quiz_results.html --question-range 2 5 8 --format markdown
# Default output: quiz_results_extracted_questions.md
python extract_qa.py quiz_results.html --question-range 2 5 8 --format json
```

## Safety/quality
Do not hallucinate missing links, answer choices, or explanation text. Do not fetch, resolve, rewrite, shorten, or infer URLs. If Udemy markup changes or selectors fail, report failure and request a new source or fix.

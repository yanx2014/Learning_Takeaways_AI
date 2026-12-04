# `extract_qa` Markdown output format (v1)

This file specifies the Markdown output produced by the separate `extract_qa` skill. A Markdown file following this format can be supplied directly to `extract_qa_and_create_lessons`; **the extraction function must not be launched again**.

## Structure

```markdown
# Question 12

<verbatim question text>

## Correct answer(s)

- <verbatim correct answer 1>
- <verbatim correct answer 2, if applicable>

## Explanation

<verbatim correct-answer explanation>

## Links

- [<title>](<absolute URL>) (question)
- [<title>](<absolute URL>) (correct_answer)
- [<title>](<absolute URL>) (explanation)
- [<title>](<absolute URL>) (references)
- None found
```

## Parsing rules
- Question heading must be `# Question <positive integer>`.
- `Correct answer(s)`, `Explanation`, and `Links` are required headings.
- Question, answers, and explanation are source text and must remain verbatim.
- Links must be absolute HTTP(S) URLs; preserve title, URL, and source section.
- Link source section is one of `question`, `correct_answer`, `explanation`, or `references`. Multiple source sections can be comma-separated.
- A link is listed once per URL. If found in multiple allowed sections, combine source section names.
- `- None found` means there were no links. Do not treat it as missing data.
- Multiple question blocks may be separated by `---`.
- If required content is missing or ambiguous, do not silently repair. Ask or report invalid input.

## Compatibility
The lesson-generation skill may also accept the JSON output of `extract_qa` when it conforms to its expected object structure. Markdown is the recommended token-efficient handoff format for manual reuse.

## Default output filename

When the CLI is used without `--output`, the file is named `<input_stem>_extracted_questions.md` beside the input. JSON output uses `<input_stem>_extracted_questions.json`. Use `--output` to override the path or `--stdout` to print instead of writing a file.

#!/usr/bin/env python3
"""Convert the skill's strict extract_qa Markdown handoff into source JSON."""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any
from urllib.parse import urlparse
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from learning_takeaways.extraction.question_links import extract_question_links

HEADINGS = ("Correct answer(s)", "Explanation", "Links")
LINK_RE = re.compile(r"^- \[(?P<title>.*)\]\((?P<url>https?://[^\s)]+)\) \((?P<sections>[^)]+)\)\s*$")


def parse_markdown(text: str, source_path: str = '') -> list[dict[str, Any]]:
    if not isinstance(text, str) or not text.strip():
        raise ValueError("Input Markdown is empty.")
    lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    starts = [i for i, line in enumerate(lines) if re.fullmatch(r"# Question [1-9]\d*\s*", line.strip())]
    if not starts:
        raise ValueError("No '# Question N' headings found.")
    if any(line.strip() and line.strip() != "---" for line in lines[:starts[0]]):
        raise ValueError("Unexpected text appears before the first question heading.")
    starts.append(len(lines))
    output = []
    for block_index in range(len(starts) - 1):
        block = lines[starts[block_index]:starts[block_index + 1]]
        while block and (not block[-1].strip() or block[-1].strip() == "---"):
            block.pop()
        heading = block[0].strip()
        number = int(re.fullmatch(r"# Question ([1-9]\d*)", heading).group(1))
        section_positions: dict[str, int] = {}
        for idx, line in enumerate(block[1:], start=1):
            value = line.strip()
            if value.startswith("## "):
                name = value[3:]
                if name in HEADINGS:
                    if name in section_positions:
                        raise ValueError(f"Question {number}: duplicate '## {name}' section.")
                    section_positions[name] = idx
        if set(section_positions) != set(HEADINGS):
            missing = sorted(set(HEADINGS) - set(section_positions))
            raise ValueError(f"Question {number}: missing section(s): {', '.join(missing)}.")
        ordered = [section_positions[x] for x in HEADINGS]
        if ordered != sorted(ordered):
            raise ValueError(f"Question {number}: sections are out of order.")
        question_text = "\n".join(block[1:ordered[0]]).strip()
        answer_block = block[ordered[0] + 1:ordered[1]]
        answers = []
        for line in answer_block:
            if not line.strip():
                continue
            match = re.match(r"^\s*-\s+(.+?)\s*$", line)
            if not match:
                raise ValueError(f"Question {number}: correct answers must be one bullet per answer.")
            answers.append(match.group(1))
        explanation = "\n".join(block[ordered[1] + 1:ordered[2]]).strip()
        links,metadata = extract_question_links(text,number,source_path=source_path)
        if not question_text or not answers or not explanation:
            raise ValueError(f"Question {number}: question, correct answers, and explanation must be non-empty.")
        output.append({
            "question_number": number,
            "question": question_text,
            "correct_answers": answers,
            "explanation": explanation,
            "links": links,
            "link_extraction": metadata,
        })
    numbers = [x["question_number"] for x in output]
    if len(numbers) != len(set(numbers)):
        raise ValueError("Input contains duplicate question numbers.")
    return output


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="extract_qa Markdown file")
    parser.add_argument("--output", required=True, help="output JSON path")
    args = parser.parse_args()
    try:
        with Path(args.input).open(encoding="utf-8-sig", newline="") as stream:
            records = parse_markdown(stream.read(),str(Path(args.input).resolve()))
        Path(args.output).parent.mkdir(parents=True, exist_ok=True)
        Path(args.output).write_text(json.dumps(records, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(json.dumps({"question_count": len(records), "question_numbers": [x["question_number"] for x in records], "output": args.output}))
        return 0
    except (OSError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())

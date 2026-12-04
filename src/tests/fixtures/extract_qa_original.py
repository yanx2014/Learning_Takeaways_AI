#!/usr/bin/env python3
"""Extract requested Udemy quiz question(s), correct answer(s), and their explanations."""
from __future__ import annotations

import argparse
import json
import re
from email import policy
from email.parser import BytesParser
from pathlib import Path
from typing import Any
from bs4 import BeautifulSoup


def load_html(path: Path) -> str:
    raw = path.read_bytes()
    if path.suffix.lower() in {".mhtml", ".mht"}:
        msg = BytesParser(policy=policy.default).parsebytes(raw)
        html_parts = []
        for part in msg.walk():
            if part.get_content_type().lower() == "text/html":
                content = part.get_content()
                if isinstance(content, bytes):
                    charset = part.get_content_charset() or "utf-8"
                    content = content.decode(charset, errors="replace")
                html_parts.append(content)
        if not html_parts:
            raise ValueError("MHTML file contains no text/html part.")
        return html_parts[0]
    # HTML: decode UTF-8 with BOM support; fallback replacement avoids hard failure.
    return raw.decode("utf-8-sig", errors="replace")


def clean_text(node) -> str:
    if node is None:
        return ""
    text = node.get_text("\n", strip=True)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def question_number(container) -> int | None:
    header = container.select_one('[class*="question-header-collapsed-text"]')
    if header:
        m = re.search(r"Question\s+(\d+)", header.get_text(" ", strip=True), re.I)
        if m:
            return int(m.group(1))
    return None


def correct_answers(container) -> list[str]:
    found = []
    answer_blocks = container.select('div[class*="result-pane--answer-result-pane"]')
    for block in answer_blocks:
        answer_node = block.select_one("#answer-text")
        if answer_node and block.select_one('div[class*="answer-correct"]'):
            answer = clean_text(answer_node)
            if answer:
                found.append(answer)
    return found


def correct_explanation(container) -> str:
    explanation = container.select_one("#overall-explanation")
    if explanation is None:
        return ""
    # Parse the explanation as paragraphs so incorrect-option content is excluded structurally.
    output = []
    started = False
    for p in explanation.find_all("p", recursive=True):
        txt = clean_text(p)
        if not txt:
            continue
        if re.match(r"^Incorrect\s+options\s*:?\s*$", txt, re.I):
            break
        if re.match(r"^References\s*:?\s*$", txt, re.I):
            break
        if re.match(r"^Correct\s+options?\s*:?\s*$", txt, re.I):
            started = True
            continue
        if started:
            output.append(txt)
    return "\n\n".join(output).strip()


def extract_qa(input_file: str | Path, question_range: list[int]) -> list[dict[str, Any]]:
    """question_range is a required, non-empty list of question numbers to extract."""
    if not isinstance(question_range, list) or not question_range:
        raise ValueError("question_range must be a non-empty list of question numbers.")
    if any(type(n) is not int or n < 1 for n in question_range):
        raise ValueError("question_range values must be positive integers (no booleans).")
    requested = list(dict.fromkeys(question_range))
    path = Path(input_file)
    if path.suffix.lower() not in {".html", ".htm", ".mhtml", ".mht"}:
        raise ValueError("Only HTML or MHTML input is supported.")

    soup = BeautifulSoup(load_html(path), "html.parser")
    containers = soup.select('div[class*="question-result-pane-wrapper"]')
    extracted = []
    for container in containers:
        num = question_number(container)
        if num not in requested:
            continue
        prompt = clean_text(container.select_one("#question-prompt"))
        answers = correct_answers(container)
        explanation = correct_explanation(container)
        extracted.append({
            "question_number": num,
            "question": prompt,
            "correct_answers": answers,
            "explanation": explanation,
        })

    extracted.sort(key=lambda q: q["question_number"])
    found_numbers = {q["question_number"] for q in extracted}
    missing = [n for n in requested if n not in found_numbers]
    if missing:
        raise ValueError(f"Requested question(s) not found in Udemy quiz page: {missing}")
    for item in extracted:
        if not item["question"] or not item["correct_answers"] or not item["explanation"]:
            raise ValueError(f"Incomplete extraction for question {item['question_number']}.")
    return extracted


def render_markdown(results: list[dict[str, Any]]) -> str:
    sections = []
    for q in results:
        answers = "\n".join(f"- {a}" for a in q["correct_answers"])
        sections.append(
            f"# Question {q['question_number']}\n\n{q['question']}\n\n"
            f"## Correct answer(s)\n\n{answers}\n\n"
            f"## Explanation\n\n{q['explanation']}"
        )
    return "\n\n---\n\n".join(sections)


def main() -> None:
    parser = argparse.ArgumentParser(description="Extract correct answers and explanations from Udemy MCQ HTML/MHTML.")
    parser.add_argument("input_file", help="Udemy MCQ page saved as HTML or MHTML")
    parser.add_argument("--question-range", nargs="+", type=int, required=True,
                       help="Required question number(s), e.g. --question-range 7 8 9")
    parser.add_argument("--format", choices=["markdown", "json"], default="markdown")
    args = parser.parse_args()
    results = extract_qa(args.input_file, args.question_range)
    print(json.dumps(results, indent=2, ensure_ascii=False) if args.format == "json" else render_markdown(results))


if __name__ == "__main__":
    main()

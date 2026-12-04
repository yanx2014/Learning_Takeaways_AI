#!/usr/bin/env python3
"""Extract requested Udemy MCQ question(s), correct answer(s), explanations, and references."""
from __future__ import annotations
import argparse, json, re, sys
from email import policy
from email.parser import BytesParser
from pathlib import Path
from typing import Any
from bs4 import BeautifulSoup
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from learning_takeaways.extraction.question_links import extract_question_links

URL_RE = re.compile(r"^https?://", re.I)

def load_html(path: Path) -> str:
    raw = path.read_bytes()
    if path.suffix.lower() in {".mhtml", ".mht"}:
        msg = BytesParser(policy=policy.default).parsebytes(raw)
        parts = []
        for part in msg.walk():
            if part.get_content_type().lower() == "text/html":
                content = part.get_content()
                if isinstance(content, bytes):
                    content = content.decode(part.get_content_charset() or "utf-8", errors="replace")
                parts.append(content)
        if not parts:
            raise ValueError("MHTML file contains no text/html part.")
        return parts[0]
    return raw.decode("utf-8-sig", errors="replace")

def clean_text(node) -> str:
    if node is None: return ""
    text = node.get_text("\n", strip=True)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()

def question_number(container) -> int | None:
    header = container.select_one('[class*="question-header-collapsed-text"]')
    if header:
        match = re.search(r"Question\s+(\d+)", header.get_text(" ", strip=True), re.I)
        if match: return int(match.group(1))
    return None

def correct_answer_nodes(container):
    found = []
    for block in container.select('div[class*="result-pane--answer-result-pane"]'):
        node = block.select_one("#answer-text")
        if node and block.select_one('div[class*="answer-correct"]'):
            txt = clean_text(node)
            if txt: found.append((txt, node))
    return found

def correct_answers(container) -> list[str]:
    return [t for t, _ in correct_answer_nodes(container)]

def correct_explanation(container) -> str:
    explanation = container.select_one("#overall-explanation")
    if explanation is None: return ""
    output, started = [], False
    for p in explanation.find_all("p", recursive=True):
        txt = clean_text(p)
        if not txt: continue
        if re.match(r"^Incorrect\s+options\s*:??\s*$", txt, re.I): break
        if re.match(r"^References\s*:??\s*$", txt, re.I): break
        if re.match(r"^Correct\s+options?\s*:??\s*$", txt, re.I):
            started = True; continue
        if started: output.append(txt)
    return "\n\n".join(output).strip()

def link_title(anchor) -> str:
    title = clean_text(anchor)
    return title or anchor.get("title", "") or anchor.get("aria-label", "") or "Untitled link"

def extract_qa(input_file: str | Path, question_range: list[int]) -> list[dict[str, Any]]:
    """Required non-empty positive-integer list of question numbers."""
    if not isinstance(question_range, list) or not question_range:
        raise ValueError("question_range must be a non-empty list of question numbers.")
    if any(type(n) is not int or n < 1 for n in question_range):
        raise ValueError("question_range values must be positive integers (no booleans).")
    requested = list(dict.fromkeys(question_range)); path = Path(input_file)
    if path.suffix.lower() not in {".html", ".htm", ".mhtml", ".mht"}:
        raise ValueError("Only HTML or MHTML input is supported.")
    html = load_html(path)
    soup = BeautifulSoup(html, "html.parser")
    containers = soup.select('div[class*="question-result-pane-wrapper"]'); extracted = []
    for container in containers:
        num = question_number(container)
        if num not in requested: continue
        prompt = clean_text(container.select_one("#question-prompt"))
        answers = correct_answers(container); explanation = correct_explanation(container)
        links,metadata = extract_question_links(html,num,format="html",source_path=str(path.resolve()))
        extracted.append({"question_number": num, "question": prompt, "correct_answers": answers,
                         "explanation": explanation, "links": links, "link_extraction":metadata})
    extracted.sort(key=lambda q: q["question_number"])
    found = {q["question_number"] for q in extracted}; missing = [n for n in requested if n not in found]
    if missing: raise ValueError(f"Requested question(s) not found in Udemy quiz page: {missing}")
    for item in extracted:
        if not item["question"] or not item["correct_answers"] or not item["explanation"]:
            raise ValueError(f"Incomplete extraction for question {item['question_number']}.")
    return extracted

def render_markdown(results: list[dict[str, Any]]) -> str:
    out=[]
    for q in results:
        answers="\n".join(f"- {a}" for a in q["correct_answers"])
        links="\n".join(f"- [{l['title']}]({l['url']}) ({', '.join(l['source_sections'])})" for l in q.get("links",[]))
        out.append(f"# Question {q['question_number']}\n\n{q['question']}\n\n## Correct answer(s)\n\n{answers}\n\n## Explanation\n\n{q['explanation']}\n\n## Links\n\n{links or '- None found'}")
    return "\n\n---\n\n".join(out)

def main():
    p=argparse.ArgumentParser(description="Extract correct answers, explanations, and references from Udemy MCQ HTML/MHTML.")
    p.add_argument("input_file"); p.add_argument("--question-range", nargs="+", type=int, required=True)
    p.add_argument("--format", choices=["markdown","json"], default="markdown")
    p.add_argument("--output", help="Output path; defaults to <input_stem>_extracted_questions.<format>")
    p.add_argument("--stdout", action="store_true", help="Write rendered content to stdout instead of a file")
    args=p.parse_args()
    data=extract_qa(args.input_file,args.question_range)
    rendered=json.dumps(data,indent=2,ensure_ascii=False) if args.format=="json" else render_markdown(data)
    if args.stdout:
        print(rendered)
    else:
        if args.output:
            output_path = Path(args.output)
        else:
            source_path = Path(args.input_file)
            extension = "md" if args.format == "markdown" else "json"
            output_path = source_path.with_name(f"{source_path.stem}_extracted_questions.{extension}")
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(rendered,encoding="utf-8")
        print(json.dumps({"question_count": len(data), "question_numbers": [q["question_number"] for q in data], "output": str(output_path)}))
if __name__ == "__main__": main()

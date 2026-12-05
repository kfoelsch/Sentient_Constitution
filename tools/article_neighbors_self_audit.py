#!/usr/bin/env python3
"""Flag an Article's own structure listed under its ``*Article neighbors:*`` block.

An Article is not its own neighbor. Its subarticles belong under
``*Article structure:*``, placed just before ``*Article neighbors:*``; the
neighbors block names other Articles, chapters, subcores, and definitions
(GLOSS-ARTICLE-NEIGHBORS in doc_architecture.md).

Scope: every ``*Article neighbors:*`` block that sits at Article level, that is
after a ``### Article N:`` heading and before its first subarticle heading. A
subarticle's own neighbors block may name its sibling subarticles, so it is not
checked. Within an Article-level block, a finding is raised for:

* a top-level item labelled ``Structure`` or ``Subarticles``;
* a top-level item (or inline sentence) that opens with one of the Article's own
  subarticles and names no other Article; and
* a nested item that opens with the Article itself or one of its own subarticles.

An item that coordinates one of the Article's subarticles with another Article
(``Article VII-E is read with Article XII-B``) is a true neighbor item and passes.

Rule ID: ARTICLE-NEIGHBORS-SELF-01 (blocking; part of ``make regression``;
``--advisory`` reports without failing).
"""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path

_TOOLS = Path(__file__).resolve().parent
if str(_TOOLS) not in sys.path:
    sys.path.insert(0, str(_TOOLS))

from corpus_paths import binding_corpus_scope  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
RULE = "ARTICLE-NEIGHBORS-SELF-01"

ARTICLE_HEADING_RE = re.compile(r"^###\s+Article\s+([IVXLC]+)\s*:")
HEADING_RE = re.compile(r"^#{1,6}\s")
NEIGHBORS_RE = re.compile(r"^\*Article neighbors:\*\s*(?P<inline>.*)$")
TOP_ITEM_RE = re.compile(r"^[-*+]\s+(?P<text>.*)$")
CHILD_ITEM_RE = re.compile(r"^\s+[-*+]\s+(?P<text>.*)$")
LABEL_RE = re.compile(r"^\*\*(?P<label>[^*]+?)\*\*\s*(?P<body>.*)$")
ANY_ARTICLE_RE = re.compile(r"\bArticles?\s+([IVXLC]+)(?:-[A-Z])?\b")
FENCE_RE = re.compile(r"^(```|~~~)")
STRUCTURE_LABELS = {"structure", "subarticles"}


@dataclass(frozen=True)
class Finding:
    file: str
    line: int
    article: str
    reason: str
    text: str

    def format(self) -> str:
        preview = self.text if len(self.text) <= 90 else self.text[:87] + "..."
        return (
            f"{self.file}:{self.line}: {RULE}: Article {self.article} neighbors block "
            f"{self.reason}; move it under *Article structure:*: {preview!r}"
        )


def opens_with_own(text: str, numeral: str, *, subarticle_only: bool) -> bool:
    sub = rf"{numeral}-[A-Z]\b"
    whole = rf"Article {numeral}(?:-[A-Z])?\b(?!-)"
    pattern = rf"^[\[*\s]*(?:Article {sub}|{sub})" if subarticle_only else rf"^[\[*\s]*(?:{whole}|{sub})"
    return re.match(pattern, text) is not None


def names_other_article(text: str, numeral: str) -> bool:
    return any(m.group(1) != numeral for m in ANY_ARTICLE_RE.finditer(text))


def check_item(rel_path, numeral, line_no, text, children, findings) -> None:
    match = LABEL_RE.match(text)
    label = match.group("label").strip().rstrip(":").strip().lower() if match else ""
    body = match.group("body").lstrip(":").strip() if match else text
    if label in STRUCTURE_LABELS:
        findings.append(Finding(rel_path, line_no, numeral, f"lists its own structure ('{label}')", text))
        return
    whole = " ".join([body] + [c[1] for c in children])
    if opens_with_own(body, numeral, subarticle_only=True) and not names_other_article(whole, numeral):
        findings.append(Finding(rel_path, line_no, numeral, "describes only its own subarticle", text))
        return
    for child_line, child_text in children:
        if opens_with_own(child_text, numeral, subarticle_only=False):
            findings.append(Finding(rel_path, child_line, numeral, "lists itself or its own subarticle", child_text))


def scan_text(rel_path: str, text: str) -> list[Finding]:
    findings: list[Finding] = []
    lines = text.splitlines()
    numeral = None
    in_fence = False
    idx = 0
    while idx < len(lines):
        raw = lines[idx]
        if FENCE_RE.match(raw.strip()):
            in_fence = not in_fence
            idx += 1
            continue
        if in_fence:
            idx += 1
            continue
        heading = ARTICLE_HEADING_RE.match(raw)
        if heading:
            numeral = heading.group(1)
        elif HEADING_RE.match(raw):
            numeral = None  # a subarticle or another section: not Article level
        block = NEIGHBORS_RE.match(raw)
        if not (block and numeral):
            idx += 1
            continue
        inline = block.group("inline").strip()
        if inline and opens_with_own(inline, numeral, subarticle_only=True) and not names_other_article(inline, numeral):
            findings.append(Finding(rel_path, idx + 1, numeral, "describes only its own subarticle", inline))
        items: list[tuple[int, str, list[tuple[int, str]]]] = []
        idx += 1
        while idx < len(lines):
            line = lines[idx]
            if HEADING_RE.match(line) or FENCE_RE.match(line.strip()):
                break
            if line.strip() and not line.startswith((" ", "\t")) and not TOP_ITEM_RE.match(line):
                break
            top = TOP_ITEM_RE.match(line)
            child = CHILD_ITEM_RE.match(line)
            if top:
                items.append((idx + 1, top.group("text"), []))
            elif child and items:
                items[-1][2].append((idx + 1, child.group("text")))
            idx += 1
        for line_no, item_text, children in items:
            check_item(rel_path, numeral, line_no, item_text, children, findings)
    return findings


def scan_file(root: Path, rel_path: str) -> list[Finding]:
    path = root / rel_path
    if not path.is_file():
        return []
    return scan_text(rel_path, path.read_text(encoding="utf-8"))


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--advisory", action="store_true", help="Report findings but exit 0.")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    root = args.root.resolve()
    scope = binding_corpus_scope(root, include_support_docs=False)
    findings = [f for rel_path in scope for f in scan_file(root, rel_path)]
    if not findings:
        print(f"PASS: {RULE} — no Article lists itself or its own subarticles as a neighbor.")
        return 0
    status = "ADVISORY" if args.advisory else "FAIL"
    print(f"{status}: {RULE} — {len(findings)} self-listing(s) in *Article neighbors:* blocks.")
    for finding in findings:
        print(f"  {finding.format()}")
    return 0 if args.advisory else 1


if __name__ == "__main__":
    sys.exit(main())

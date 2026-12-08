#!/usr/bin/env python3
"""Audit the *Article neighbors* widget: its form, its wording, and self-listing.

Three rules, all blocking (part of ``make regression``):

* **ARTICLE-NEIGHBORS-WIDGET-01** (form): neighbors orientation is a collapsed widget,
  ``<details>`` with the summary "Article neighbors (non-operative)", in the house widget
  style, sitting in the opening widget stack (before Trace, after Reader guidance if present).
  A plain ``*Article neighbors:*`` label, an open ``<details open>`` widget, or a summary
  without ``(non-operative)`` is flagged.
* **ARTICLE-NEIGHBORS-ORIENT-01** (wording): the widget is orientation, not rules.
  Rule wording inside it (must, may not, shall, applies to / apply to, binds / bind,
  cannot) is flagged: move the rule into the Article body and leave a "read with…"
  or "see…" pointer (GLOSS-ARTICLE-NEIGHBORS in doc_architecture.md). Article titles
  in ``(*…*)`` are not read.
* **ARTICLE-NEIGHBORS-SELF-01** (self-listing), described below.

Where the widget sits is checked by ``make widget-top-placement-audit``
(NAV-NEIGHBORS-OPEN-01) and its spacing by ``make nav-widget-spacer-audit``.

Self-listing: an Article's own structure listed in its neighbors widget.

An Article is not its own neighbor. Its subarticles belong under
``*Article structure:*``, placed just before ``*Article neighbors:*``; the
neighbors block names other Articles, chapters, subcores, and definitions
(GLOSS-ARTICLE-NEIGHBORS in doc_architecture.md).

Scope: every neighbors widget (or older ``*Article neighbors:*`` block) that sits at Article level, that is
after a ``### Article N:`` heading and before its first subarticle heading. A
subarticle's own neighbors block may name its sibling subarticles, so it is not
checked. Within an Article-level block, a finding is raised for:

* a top-level item labelled ``Structure`` or ``Subarticles``;
* a top-level item (or lead sentence) that opens with one of the Article's own
  subarticles and names no other Article; and
* a nested item that opens with the Article itself or one of its own subarticles.

An item that coordinates one of the Article's subarticles with another Article
(``Article VII-E is read with Article XII-B``) is a true neighbor item and passes.

``--advisory`` reports without failing.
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
RULE_WIDGET = "ARTICLE-NEIGHBORS-WIDGET-01"
RULE_ORIENT = "ARTICLE-NEIGHBORS-ORIENT-01"
SUMMARY = '<summary><strong><span style="color: #2563eb;">Article neighbors (non-operative)</span></strong></summary>'
OLD_SUMMARY = '<summary><strong><span style="color: #2563eb;">Article neighbors</span></strong></summary>'
COLLAPSED_TAG = "<details>"
RULE_WORDING_RE = re.compile(r"\b(must|may not|shall|appl(?:y|ies) to|binds?|cannot)\b", re.IGNORECASE)
TITLE_RE = re.compile(r"\(\*[^*]+\*\)")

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
    rule: str = RULE

    def format(self) -> str:
        preview = self.text if len(self.text) <= 90 else self.text[:87] + "..."
        if self.rule == RULE:
            return (
                f"{self.file}:{self.line}: {RULE}: Article {self.article} neighbors widget "
                f"{self.reason}; move it under *Article structure:*: {preview!r}"
            )
        return f"{self.file}:{self.line}: {self.rule}: {self.reason}: {preview!r}"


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


def rule_wording(text: str) -> str | None:
    match = RULE_WORDING_RE.search(TITLE_RE.sub("", text))
    return match.group(1).lower() if match else None


def scan_text(rel_path: str, text: str) -> list[Finding]:
    findings: list[Finding] = []
    lines = text.splitlines()
    numeral = None
    in_fence = False
    idx = 0
    while idx < len(lines):
        raw = lines[idx]
        stripped = raw.strip()
        if FENCE_RE.match(stripped):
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
        next_summary = lines[idx + 1].strip() if idx + 1 < len(lines) else ""
        widget = stripped.startswith("<details") and next_summary in (SUMMARY, OLD_SUMMARY)
        if not (block or widget):
            idx += 1
            continue

        # Collect the block's lines as (1-based line number, text).
        body: list[tuple[int, str]] = []
        if block:
            findings.append(Finding(rel_path, idx + 1, numeral or "", "use the collapsed Article neighbors widget "
                                    "(<details> with the summary \"Article neighbors (non-operative)\"), not a plain label",
                                    raw.strip(), RULE_WIDGET))
            inline = block.group("inline").strip()
            if inline:
                body.append((idx + 1, inline))
            idx += 1
            while idx < len(lines):
                line = lines[idx]
                if HEADING_RE.match(line) or FENCE_RE.match(line.strip()):
                    break
                if line.strip() and not line.startswith((" ", "\t")) and not TOP_ITEM_RE.match(line):
                    break
                body.append((idx + 1, line))
                idx += 1
        else:
            if stripped != COLLAPSED_TAG:
                findings.append(Finding(rel_path, idx + 1, numeral or "", "the Article neighbors widget is collapsed "
                                        "by default: write <details>", stripped, RULE_WIDGET))
            if next_summary != SUMMARY:
                findings.append(Finding(rel_path, idx + 2, numeral or "", "the Article neighbors summary must carry "
                                        "(non-operative): \"Article neighbors (non-operative)\"", next_summary, RULE_WIDGET))
            idx += 2
            while idx < len(lines) and lines[idx].strip() != "</details>":
                body.append((idx + 1, lines[idx]))
                idx += 1
            idx += 1

        # ARTICLE-NEIGHBORS-ORIENT-01: orientation, not rules.
        for line_no, line in body:
            word = rule_wording(line)
            if word:
                findings.append(Finding(rel_path, line_no, numeral or "", f"rule wording ('{word}') in the Article "
                                        "neighbors widget; move the rule into the Article body and leave a "
                                        "'read with…' or 'see…' pointer", line.strip(), RULE_ORIENT))

        # ARTICLE-NEIGHBORS-SELF-01: Article level only.
        if not numeral:
            continue
        items: list[tuple[int, str, list[tuple[int, str]]]] = []
        for line_no, line in body:
            if not line.strip():
                continue
            top = TOP_ITEM_RE.match(line)
            child = CHILD_ITEM_RE.match(line)
            if top:
                items.append((line_no, top.group("text"), []))
            elif child and items:
                items[-1][2].append((line_no, child.group("text")))
            elif not line.startswith((" ", "\t")) and not items:
                lead = line.strip()
                if opens_with_own(lead, numeral, subarticle_only=True) and not names_other_article(lead, numeral):
                    findings.append(Finding(rel_path, line_no, numeral, "describes only its own subarticle", lead))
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
        print(f"PASS: {RULE}, {RULE_WIDGET}, {RULE_ORIENT} — every Article neighbors widget is collapsed, "
              "labeled (non-operative), holds orientation only, and lists no Article's own structure.")
        return 0
    status = "ADVISORY" if args.advisory else "FAIL"
    print(f"{status}: {RULE} / {RULE_WIDGET} / {RULE_ORIENT} — {len(findings)} finding(s) in Article neighbors widgets.")
    for finding in findings:
        print(f"  {finding.format()}")
    return 0 if args.advisory else 1


if __name__ == "__main__":
    sys.exit(main())

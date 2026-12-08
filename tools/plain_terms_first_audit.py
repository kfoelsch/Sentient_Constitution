#!/usr/bin/env python3
"""Check that an *In plain terms* gloss comes first in its unit.

Under any heading in the binding corpus, an italic ``*In plain terms: …*``
gloss, when the unit has one, is the first prose the reader meets: it may come
only after the unit's opening stack (anchors, ``<br>`` spacers, ``---`` rules,
HTML comments, and collapsed ``<details>`` widgets such as Trace and O/M/A/C).
Operative prose, a list, a table, a chart, or a quote before it is a finding.
The inline one-item forms of those widgets (a single ``Definition:`` line, a
single ``Implementation:`` line) belong to the stack too.

The one exception is the owner sentence, which comes before the gloss by rule:
the binding owner opening line of a chapter or part file (OWNER-OPENING-01)
and an implementation file's ``Core home:`` line and ``This file is the …
home for …`` (or ``… implementation text for …``) sentence. When the owner sentence ends in a colon, the list it
introduces belongs to it.

Rule ID: PLAIN-TERMS-FIRST-01 (blocking; part of ``make regression``).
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
RULE = "PLAIN-TERMS-FIRST-01"

HEADING_RE = re.compile(r"^#{1,6}\s")
FENCE_RE = re.compile(r"^(```|~~~)")
ANCHOR_PREFIX_RE = re.compile(r"^(?:<a id=\"[^\"]*\"></a>\s*)+")
GLOSS_RE = re.compile(r"^\*In plain terms\b")
SPACER_RE = re.compile(r"^(?:<br\s*/?>|---+|\*\*\*+|<!--.*-->)$")
OWNER_RE = re.compile(r"\bis the constitutional owner of\b|^This file is the [\w\s-]*\b(?:home|implementation text) for\b")
# Inline one-item forms of opening-stack widgets: the single-definition O/M/A/C
# line and the single-owner Implementation line (NAV-IMPL-WIDGET-01).
STACK_LINE_RE = re.compile(r"^(?:<strong><span[^>]*>(?:Definition|Implementation):</span></strong>|Implementation: \[|Core home: )")


@dataclass(frozen=True)
class Finding:
    file: str
    line: int
    message: str
    before: int = 0  # 1-based line the gloss belongs in front of


def _strip(line: str) -> str:
    return ANCHOR_PREFIX_RE.sub("", line.strip()).strip()


def scan_text(rel_path: str, text: str) -> list[Finding]:
    lines = text.splitlines()
    findings: list[Finding] = []
    heading: str | None = None
    heading_line = 0
    first: tuple[int, str] | None = None  # first content line in the unit
    reported = False
    owner_list = False  # inside the list that an owner line ending in ':' introduces
    in_fence = False
    in_details = 0
    in_comment = False

    for i, raw in enumerate(lines):
        s = raw.strip()
        if in_comment:
            if "-->" in s:
                in_comment = False
            continue
        if FENCE_RE.match(s):
            if not in_fence and first is None and heading is not None:
                first = (i, "a code block or chart")
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if in_details:
            in_details += s.count("<details") - s.count("</details>")
            continue
        if s.startswith("<details"):
            in_details = s.count("<details") - s.count("</details>")
            continue
        if HEADING_RE.match(s):
            heading, heading_line, first, reported, owner_list = s, i + 1, None, False, False
            continue
        if heading is None:
            continue
        if s.startswith("<!--") and "-->" not in s:
            in_comment = True
            continue
        body = _strip(raw)
        if not body or SPACER_RE.match(body):
            continue
        if owner_list and first is None and (body.startswith("- ") or raw.startswith("  ")):
            continue
        owner_list = False
        if first is None and STACK_LINE_RE.match(body):
            continue
        if GLOSS_RE.match(body):
            if first is not None and first[1] != "gloss" and not reported:
                where, what = first
                findings.append(
                    Finding(
                        rel_path,
                        i + 1,
                        f"*In plain terms* gloss under '{heading}' (line {heading_line}) "
                        f"is not first: line {where + 1} ({what}) comes before it",
                        where + 1,
                    )
                )
                reported = True
            if first is None:
                first = (i, "gloss")
            continue
        if first is None:
            if OWNER_RE.search(body) and not body.startswith(("-", "*", ">", "|")):
                owner_list = body.endswith(":")
                continue  # OWNER-OPENING-01 owner line precedes the gloss by rule
            first = (i, "prose" if body[0].isalnum() or body.startswith("**") else f"'{body[:1]}' block")
    return findings


def fix_text(text: str, findings: list[Finding]) -> str:
    """Move each flagged one-line gloss up to just before the first content line."""
    lines = text.split("\n")
    for f in sorted(findings, key=lambda f: f.line, reverse=True):
        g, b = f.line - 1, f.before - 1
        gloss = lines[g]
        if not gloss.rstrip().endswith("*"):
            continue  # a gloss spread over several lines is left for a person
        del lines[g]
        if g < len(lines) and g > 0 and lines[g].strip() == "" and lines[g - 1].strip() == "":
            del lines[g]
        lines[b:b] = [gloss, ""]
    return "\n".join(lines)


def scan_file(root: Path, rel_path: str) -> list[Finding]:
    path = root / rel_path
    if not path.is_file():
        return []
    return scan_text(rel_path, path.read_text(encoding="utf-8"))


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--fix", action="store_true", help="move each flagged gloss to the front of its unit")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    root = args.root.resolve()
    scope = binding_corpus_scope(root)
    findings = [f for rel in scope for f in scan_file(root, rel)]
    if args.fix and findings:
        for rel in sorted({f.file for f in findings}):
            path = root / rel
            text = path.read_text(encoding="utf-8")
            path.write_text(fix_text(text, [f for f in findings if f.file == rel]), encoding="utf-8")
        findings = [f for rel in scope for f in scan_file(root, rel)]
    if not findings:
        print(f"PASS: {RULE} — every *In plain terms* gloss in {len(scope)} binding files comes first in its unit.")
        return 0
    print(f"FAIL: {RULE} — {len(findings)} *In plain terms* gloss(es) not first in their unit.")
    for f in findings:
        print(f"  {f.file}:{f.line}: {RULE}: {f.message}")
    return 1


if __name__ == "__main__":
    sys.exit(main())

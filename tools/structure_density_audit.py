#!/usr/bin/env python3
"""Find ungrouped lists of provisions, and overlong provisions and sub-items, that are hard to read.

Rule ID: STRUCTURE-DENSITY-01 (advisory)

Ungrouped list. A section that states many top-level list items in one unbroken list (whether
bold-labeled provisions "- **Label:** ..." or plain bullets "- ..." at the left margin) is hard to
find your way around. Group the items under a few bold labels ("**What is protected:**") or
category bullets with nested sub-items, as Articles VI-B, VII-E, VIII-C, IX-D and XI-B do.

A run is a stretch of top-level list items with no heading, bold group label, or other
unindented text between them. A run is reported when it has

- at least MANY top-level items; or
- at least SOME top-level items and LONG list items, counting sub-items.

Overlong item. A top-level list item, or a sub-item at any depth, whose own line has more than
WORDS words should be broken up, usually into sub-items. Having sub-items does not excuse it.

Not read: fenced code, the Trace and Definitions widgets (the ``<details>`` blocks), tables,
and ``doc_architecture.md``. A run that reads better ungrouped, or a provision that reads better whole, can carry the
marker ``<!-- structure-density: keep -->`` (on the run's first provision, or on that line).

The audit reads every file of the constitutional text (AUDIT-SCOPE-01). Advisory: it prints
its findings and exits 0. ``--strict`` exits 1 when it finds any, and ``--report`` prints
the count per file.
"""

from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

_TOOLS = Path(__file__).resolve().parent
if str(_TOOLS) not in sys.path:
    sys.path.insert(0, str(_TOOLS))

from corpus_paths import binding_corpus_scope  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
RULE = "STRUCTURE-DENSITY-01"
MANY = 8
SOME = 5
LONG = 25
WORDS = 120
MARKER = "<!-- structure-density: keep -->"
EXEMPT = frozenset({"doc_architecture.md"})

_TOP_ITEM = re.compile(r"^(?:[-*]|\d+\.) ")
_ITEM = re.compile(r"^\s*(?:[-*]|\d+\.) ")
_HEADING = re.compile(r"^#{1,6} (.+)")


@dataclass(frozen=True)
class Finding:
    file: str
    line: int
    section: str
    provisions: int
    items: int
    words: int = 0  # set for an overlong provision or sub-item


_TARGET = re.compile(r"\]\([^)\s]+\)")


def overlong(line: str) -> int:
    """Word count of the list item on this line when it is overlong, else 0."""
    words = len(re.findall(r"[A-Za-z0-9][\w'’-]*", _TARGET.sub("]", line)))
    return 0 if words <= WORDS or MARKER in line else words


def scan_text(rel_path: str, text: str) -> list[Finding]:
    if rel_path in EXEMPT:
        return []
    findings: list[Finding] = []
    section = ""
    start = provisions = items = 0
    flat = False

    def close() -> None:
        nonlocal start, provisions, items, flat
        if not flat and (provisions >= MANY or (provisions >= SOME and items >= LONG)):
            findings.append(Finding(rel_path, start, section, provisions, items))
        start = provisions = items = 0
        flat = False

    fence = False
    in_comment = False
    details = 0
    lines = text.splitlines()
    for idx, raw in enumerate(lines, start=1):
        stripped = raw.strip()
        if in_comment:
            if "-->" in raw:
                in_comment = False
            continue
        if stripped.startswith("<!--"):
            in_comment = "-->" not in stripped
            continue
        if stripped.startswith("```"):
            fence = not fence
            close()
            continue
        if fence:
            continue
        details += stripped.count("<details") - stripped.count("</details>")
        if details > 0 or stripped.startswith("</details>"):
            close()
            continue
        if not stripped:
            continue
        heading = _HEADING.match(raw)
        if heading:
            close()
            section = heading.group(1)
        elif _TOP_ITEM.match(raw):
            if not provisions:
                start, flat = idx, MARKER in raw
            provisions += 1
            items += 1
            words = overlong(raw)
            if words:
                findings.append(Finding(rel_path, idx, section, 1, 1, words))
        elif raw[0].isspace():
            if _ITEM.match(raw):
                items += bool(provisions)
                words = overlong(raw)
                if words:
                    findings.append(Finding(rel_path, idx, section, 0, 1, words))
        elif stripped.startswith("<a id="):
            continue
        else:
            close()
    close()
    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--paths", nargs="*", help="Scan only these corpus files.")
    parser.add_argument("--report", action="store_true", help="Print the count of findings per file.")
    parser.add_argument("--strict", action="store_true", help="Exit 1 when there is any finding.")
    args = parser.parse_args()
    root = args.root.resolve()
    findings: list[Finding] = []
    for rel_path in binding_corpus_scope(root):
        if args.paths and rel_path not in args.paths:
            continue
        path = root / rel_path
        if path.is_file():
            findings.extend(scan_text(rel_path, path.read_text(encoding="utf-8")))
    if args.report:
        for name, n in Counter(f.file for f in findings).most_common():
            print(f"{n:4d}  {name}")
        print(f"{len(findings):4d}  total")
        return 0
    for f in sorted(findings, key=lambda f: (-f.items, -f.words)):
        what = f"one {'top-level item' if f.provisions else 'sub-item'} of {f.words} words" if f.words else f"{f.provisions} top-level items, {f.items} list items, no group headings"
        print(f"  {f.file}:{f.line}: {RULE}: {what}: {f.section}")
    verdict = "PASS" if not findings else ("FAIL" if args.strict else "ADVISORY")
    print(f"{verdict}: {RULE}: {sum(not f.words for f in findings)} ungrouped list(s), {sum(bool(f.words) for f in findings)} overlong top-level item(s) or sub-item(s).")
    return 1 if findings and args.strict else 0


if __name__ == "__main__":
    sys.exit(main())

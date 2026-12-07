#!/usr/bin/env python3
"""Flag a parenthetical cite title immediately echoed by trailing prose (CITE-TITLE-ECHO-01).

When a citation already carries its parenthetical italicized title — such as
``**Chapter Two §19.5** (*Contingent Claims, Games of Chance, and Event-Contract Markets*)`` —
a trailing ``on/for/about/regarding/governing/covering ...`` phrase that simply restates the
title adds no information and reads as a stutter (moves 1352–1353).

The audit checks each ``(*Title*) <preposition> <phrase>`` span up to the next clause break
or next citation. It stems simple plurals and drops stop words and two-letter words, then
flags the span when:
- at least ``TAIL_THRESHOLD`` (75%) of the trailing phrase's content words already appear in
  the parenthetical title (the trailing phrase adds no distinct qualifier); and
- at least ``TITLE_THRESHOLD`` (60%) of the parenthetical title's content words are echoed
  (narrowing a broad multi-topic document to one subtopic is allowed).

Scope: the binding corpus (core, subcore, and adopted implementation files).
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
RULE = "CITE-TITLE-ECHO-01"
TAIL_THRESHOLD = 0.75
TITLE_THRESHOLD = 0.60
MIN_WORDS = 2

STOP = frozenset(
    """
    the and for with from that this these those its their which are was were been being has have
    had not but any all each every into onto under over than then also only such other own same
    part parts chapter chapters subcore file files section sections article articles
    requirements requirement rules rule interfaces interface
    """.split()
)
_WORD = re.compile(r"[a-z]+")
_LINK_TARGET = re.compile(r"\]\([^)]*\)")
_CITE_ECHO = re.compile(
    r"\(\*([^*\n]+)\*\)\s+(on|for|about|regarding|governing|covering)\s+([^.;:\n—–]+)",
    re.IGNORECASE,
)
_TAIL_BREAK = re.compile(
    r",\s+(?:and\s+)?(?:\*\*|\[)|;\s+|\s+and\s+(?:\*\*|\[)|\s+or\s+(?:\*\*|\[)"
)


@dataclass(frozen=True)
class Finding:
    file: str
    line: int
    title: str
    prep: str
    tail: str

    def format(self) -> str:
        return (
            f"{self.file}:{self.line}: {RULE}: parenthetical title (*{self.title}*) is echoed by "
            f"'{self.prep} {self.tail}'; drop the redundant phrase or state a distinct qualifier"
        )


def _stem(word: str) -> str:
    if len(word) > 4 and word.endswith("s") and not word.endswith("ss"):
        return word[:-1]
    return word


def content_words(text: str) -> set[str]:
    text = _LINK_TARGET.sub("]", text.lower())
    return {_stem(w) for w in _WORD.findall(text) if len(w) > 2 and w not in STOP}


def scan_text(rel: str, text: str) -> list[Finding]:
    findings: list[Finding] = []
    for i, line in enumerate(text.splitlines(), 1):
        for m in _CITE_ECHO.finditer(line):
            title, prep, raw_tail = m.group(1), m.group(2), m.group(3)
            tail = _TAIL_BREAK.split(raw_tail, maxsplit=1)[0].strip()
            tw = content_words(title)
            fw = content_words(tail)
            if len(tw) >= MIN_WORDS and len(fw) >= MIN_WORDS:
                shared = len(tw & fw)
                if shared / len(fw) >= TAIL_THRESHOLD and shared / len(tw) >= TITLE_THRESHOLD:
                    findings.append(Finding(rel, i, title, prep, tail))
    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--advisory", action="store_true", help="Report findings but exit 0.")
    args = parser.parse_args()
    root = args.root.resolve()
    findings: list[Finding] = []
    for rel in binding_corpus_scope(root):
        findings.extend(scan_text(rel, (root / rel).read_text(encoding="utf-8")))
    if not findings:
        print(f"PASS: {RULE} — no parenthetical cite title is echoed by trailing prose.")
        return 0
    for f in findings:
        print(f"  {f.format()}")
    status = "ADVISORY" if args.advisory else "FAIL"
    print(f"{status}: {RULE} — {len(findings)} finding(s).")
    return 0 if args.advisory else 1


if __name__ == "__main__":
    sys.exit(main())

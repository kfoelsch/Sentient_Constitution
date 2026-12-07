#!/usr/bin/env python3
"""Flag a **Purpose:** line that repeats the plain-terms line just above it (PURPOSE-ECHO-01).

A section 1 often opens with an *In plain terms* line and then a **Purpose:** line.
The plain-terms line says in plain words what the text does; the Purpose says what it
is for. When both list the same topics, a reader meets the same sentence twice
(move 1341: Chapter Four Parts B to F, Chapter Six).

The audit compares each **Purpose:** line with the nearest *In plain terms* line in
the six lines above it. It counts the Purpose's content words (stop words and words of
two letters or fewer left out) and flags the line where at least
``THRESHOLD`` of them also appear in the plain-terms line. A Purpose of fewer than
``MIN_WORDS`` content words, such as a lead-in to a list, is not checked.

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
RULE = "PURPOSE-ECHO-01"
THRESHOLD = 0.6
MIN_WORDS = 8
LOOKBACK = 6

STOP = frozenset(
    """
    the and for with from that this these those its their which are was were been being has have
    had not but any all each every into onto under over than then also only such other own same
    part parts chapter chapters subcore file files covers cover carries carry states state sets set
    out through what who whom how why when where can may must shall will would should
    """.split()
)
_WORD = re.compile(r"[a-z]+")
_LINK_TARGET = re.compile(r"\]\([^)]*\)")


@dataclass(frozen=True)
class Finding:
    file: str
    line: int
    overlap: float

    def format(self) -> str:
        return (f"{self.file}:{self.line}: {RULE}: the Purpose repeats the plain-terms line above it "
                f"({self.overlap:.0%} of its content words); say what the text is for, or say it once")


def content_words(text: str) -> set[str]:
    text = _LINK_TARGET.sub("]", text.lower())
    return {w for w in _WORD.findall(text) if len(w) > 2 and w not in STOP}


def scan_text(rel: str, text: str) -> list[Finding]:
    lines = text.splitlines()
    findings: list[Finding] = []
    for i, line in enumerate(lines):
        if not line.startswith("**Purpose:**"):
            continue
        for j in range(i - 1, max(-1, i - 1 - LOOKBACK), -1):
            if lines[j].startswith("*In plain terms"):
                purpose = content_words(line[len("**Purpose:**"):])
                if len(purpose) >= MIN_WORDS:
                    overlap = len(purpose & content_words(lines[j])) / len(purpose)
                    if overlap >= THRESHOLD:
                        findings.append(Finding(rel, i + 1, overlap))
                break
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
        print(f"PASS: {RULE} — no Purpose line repeats the plain-terms line above it.")
        return 0
    for f in findings:
        print(f"  {f.format()}")
    status = "ADVISORY" if args.advisory else "FAIL"
    print(f"{status}: {RULE} — {len(findings)} finding(s).")
    return 0 if args.advisory else 1


if __name__ == "__main__":
    sys.exit(main())

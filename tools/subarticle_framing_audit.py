#!/usr/bin/env python3
"""Audit for Aims/Tetrad framing blocks in sub-Article bodies (SUBARTICLE-FRAMING-01).

The Two Constitutional Aims and the Constitutional Tetrad frame a whole Article.
They are stated once, in the Article's own intro (``### Article N:``). A
sub-Article (``#### Article N-X:``) does not repeat that framing in its body:
its own Aims and Tetrad points go in its Trace widget as compact lines.

Scope: every binding corpus file. Inside a sub-Article, from its heading to the
next heading of the same or higher level, and outside ``<details>`` widgets, a
finding is raised for:

* an intro that frames the sub-Article "under the Two Constitutional Aims";
* the line "Legitimate pursuit runs through the Constitutional Tetrad"; and
* a list item labelled ``**Flourishing:**``, ``**Continuity:**``,
  ``**Participation:**``, ``**Oversight:**``, ``**Accountability:**``, or
  ``**Timeliness:**``.

Fix: drop the block from the body, keep any operative scope as a ``**Scope:**``
item, and move the sub-Article's own points into its Trace widget (or into the
parent Article's framing). ``--advisory`` reports without failing.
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
RULE = "SUBARTICLE-FRAMING-01"

SUBARTICLE_RE = re.compile(r"^(?P<hashes>#{4,6})\s+Article\s+[IVXLC]+-[A-Z]+\b")
HEADING_RE = re.compile(r"^(?P<hashes>#{1,6})\s")
FENCE_RE = re.compile(r"^(```|~~~)")
AIMS_INTRO_RE = re.compile(r"\bunder the \[?(?:\*\*)?Two Constitutional Aims\b", re.IGNORECASE)
TETRAD_INTRO_RE = re.compile(r"\bLegitimate pursuit runs through the \[?(?:\*\*)?Constitutional Tetrad\b", re.IGNORECASE)
LEG_ITEM_RE = re.compile(
    r"^\s*[-*+]\s+\*\*(Flourishing|Continuity|Participation|Oversight|Accountability|Timeliness):\*\*"
)


@dataclass(frozen=True)
class Finding:
    file: str
    line: int
    heading: str
    reason: str
    text: str

    def format(self) -> str:
        return f"{self.file}:{self.line}: [{RULE}] {self.heading}: {self.reason} — {self.text[:120]}"


def classify(line: str) -> str | None:
    if AIMS_INTRO_RE.search(line):
        return "Two Constitutional Aims framing intro"
    if TETRAD_INTRO_RE.search(line):
        return "Constitutional Tetrad framing intro"
    m = LEG_ITEM_RE.match(line)
    if m:
        return f"'{m.group(1)}' framing item"
    return None


def scan_text(rel_path: str, text: str) -> list[Finding]:
    findings: list[Finding] = []
    sub_level = 0
    heading = ""
    depth = 0
    in_fence = False
    for no, line in enumerate(text.splitlines(), start=1):
        if FENCE_RE.match(line.strip()):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        h = HEADING_RE.match(line)
        if h:
            level = len(h.group("hashes"))
            s = SUBARTICLE_RE.match(line)
            if s:
                sub_level, heading, depth = level, line.lstrip("#").strip(), 0
            elif sub_level and level <= sub_level:
                sub_level, heading = 0, ""
            continue
        stripped = line.strip()
        if stripped.startswith("<details"):
            depth += 1
            continue
        if stripped.startswith("</details"):
            depth = max(0, depth - 1)
            continue
        if not sub_level or depth:
            continue
        reason = classify(line)
        if reason:
            findings.append(Finding(rel_path, no, heading, f"{reason} in a sub-Article body; state it once in the "
                                    "Article intro and move this sub-Article's points into its Trace", stripped))
    return findings


def scan_file(root: Path, rel_path: str) -> list[Finding]:
    path = root / rel_path
    if not path.is_file():
        return []
    return scan_text(rel_path, path.read_text(encoding="utf-8"))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--advisory", action="store_true", help="Report findings but exit 0.")
    args = parser.parse_args()
    root = args.root.resolve()
    findings = [f for rel in binding_corpus_scope(root, include_support_docs=False) for f in scan_file(root, rel)]
    if not findings:
        print(f"PASS: {RULE} — no sub-Article body repeats the Aims/Tetrad framing of its Article.")
        return 0
    status = "ADVISORY" if args.advisory else "FAIL"
    print(f"{status}: {RULE} — {len(findings)} Aims/Tetrad framing line(s) in sub-Article bodies.")
    for f in findings:
        print(f"  {f.format()}")
    return 0 if args.advisory else 1


if __name__ == "__main__":
    sys.exit(main())

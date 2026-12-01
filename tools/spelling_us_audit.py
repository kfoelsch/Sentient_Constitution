#!/usr/bin/env python3
"""Keep retired British spellings out of the English text.

Rule ID: SPELLING-US-01

Blocking: a word in BLOCKED, such as "licence", fails. Each was changed throughout the English
text, so any use is new. Add a word here once a sweep has removed its last use.

Advisory: other British spellings in older text (WATCHED) are counted and listed, and do not
fail. They change when their text is edited, or in a sweep the custodian asks for.

A line that quotes an outside name or source in its own spelling can carry the marker
``<!-- spelling-us: keep -->``. Link targets, HTML ids and inline code are read for BLOCKED
words too, because an anchor is built from its heading. Fenced code is not read.

Every file of the constitutional text is read (AUDIT-SCOPE-01), with the support documents and
the guides. ``doc_architecture.md`` is exempt: its move log quotes old wording.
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
RULE = "SPELLING-US-01"
MARKER = "<!-- spelling-us: keep -->"
EXEMPT = frozenset({"doc_architecture.md"})

# retired spelling (as a word stem) -> American spelling
BLOCKED = {
    r"licences?": "license", r"cancell(?:ed|ing)": "canceled", r"centres?|centred": "center",
    r"defences?": "defense", r"labell(?:ed|ing)": "labeled", r"labour\w*": "labor",
    r"ageing": "aging", r"favour\w*": "favor", r"neighbour\w*": "neighbor",
}

WATCHED = (
    r"programmes?", r"behaviour\w*", r"colour\w*", r"honour\w*",
    r"endeavour\w*", r"offences?", r"judgements?",
    r"fulfil(?:s|ment)?", r"enrol(?:s|ment)?", r"catalogued?",
    r"(?:organ|recogn|author|prior|minim|maxim|standard|categor|summar|emphas|final|central|normal|real|util)is(?:e|es|ed|ing|ation|ations)",
    r"analys(?:e|ed|ing)", r"modell(?:ed|ing)", r"travell(?:ed|ing|er|ers)",
)

_BLOCKED = re.compile(r"(?<![A-Za-z])(?:" + "|".join(BLOCKED) + r")(?![A-Za-z])", re.IGNORECASE)
_WATCHED = re.compile(r"(?<![A-Za-z])(?:" + "|".join(WATCHED) + r")(?![A-Za-z])", re.IGNORECASE)
_NOT_PROSE = re.compile(r"\]\([^)\s]+\)|<[^>]*>|`[^`]*`")


@dataclass(frozen=True)
class Finding:
    file: str
    line: int
    word: str
    blocked: bool


def scan_text(rel_path: str, text: str) -> list[Finding]:
    if rel_path in EXEMPT:
        return []
    out: list[Finding] = []
    fence = False
    for n, raw in enumerate(text.splitlines(), start=1):
        if raw.strip().startswith("```"):
            fence = not fence
            continue
        if fence or MARKER in raw:
            continue
        out += [Finding(rel_path, n, m[0], True) for m in _BLOCKED.finditer(raw)]
        out += [Finding(rel_path, n, m[0], False) for m in _WATCHED.finditer(_NOT_PROSE.sub(" ", raw))]
    return out


def scope(root: Path) -> list[str]:
    files = set(binding_corpus_scope(root, include_support_docs=True))
    files |= {p.relative_to(root).as_posix() for p in (root / "guides").glob("*.md")}
    return sorted(files)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--list", action="store_true", help="List every advisory use, not only the counts.")
    args = parser.parse_args()
    root = args.root.resolve()
    found: list[Finding] = []
    for rel in scope(root):
        path = root / rel
        if path.is_file():
            found += scan_text(rel, path.read_text(encoding="utf-8"))
    bad = [f for f in found if f.blocked]
    old = [f for f in found if not f.blocked]
    for f in bad:
        print(f"  {f.file}:{f.line}: {RULE}: '{f.word}': use the American spelling ({', '.join(sorted(set(BLOCKED.values())))})")
    if args.list:
        for f in old:
            print(f"  {f.file}:{f.line}: {f.word}")
    if bad:
        print(f"FAIL: {RULE}: {len(bad)} retired British spelling(s).")
        return 1
    if old:
        top = ", ".join(f"{w} {n}" for w, n in Counter(f.word.lower() for f in old).most_common(8))
        print(f"ADVISORY: {RULE}: {len(old)} older British spelling(s): {top}.")
    else:
        print(f"PASS: {RULE}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

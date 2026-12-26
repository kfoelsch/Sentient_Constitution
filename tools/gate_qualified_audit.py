#!/usr/bin/env python3
"""Catch a bare "gate" where the text should say which constitutional gate is meant.

Rule ID: GATE-QUALIFIED-01

"Gate" is used for several distinct constitutional mechanisms in the corpus:
an **Adoption Transition gate** (Article XXXIII-A, Subcore 3-N), a
**verified-input gate** (Subcore 10-B / 10-F), a **go-live gate** or
**certification gate** (Chapters 8 and 9), a **competency gate** (Chapter 7 §3,
Chapter 11 §3.2, Subcore 19-E), a **legitimacy gate** or **binding-effect gate**
(Chapter 19 §6.2, Subcore 19-F), and a **standing gate** or **outstanding-lock
gate** (Chapters 10 and 12). Written bare ("the gate", "a gate", "no gate",
"each gate", "that gate") the word leaves the reader to work out which mechanism
is meant.

The audit reads each line (AUDIT-SCOPE-01). It flags the noun **gate** / **gates**
when the word before it is a determiner, pronoun, numeral, quantifier, or generic
modifier that does not name which kind of gate it is (a, the, this, that, its,
their, each, every, no, any, published, final, first, ...).

Not matched, because the gate is named:

* a word before it that names the kind: *Adoption Transition gate*, *verified-input
  gate*, *competency gate*, *go-live gate*, *certification gate*, *legitimacy gate*,
  *binding-effect gate*, *standing gate*, *outstanding-lock gate*, *narrow gate*,
  *opening gate*, *evidence-quality gate*, *phase gate*, *hearing gate*, ...;
* "gate of ..." / "gate for ..." / "gate on ..." (says what the gate guards);
* a following pointer clause: "the gate above", "the gate that ...", "the gate
  under ...";
* emphasis markers around the word, inline code, link targets, fenced code, and
  `doc_architecture.md` (its dated move log keeps the wording each move used).

Older uses sit in the shrink-only baseline
``tools/architecture/baselines/gate_qualified.json``: a new bare use anywhere
fails, and a baseline entry whose line was fixed also fails until it is removed
with ``--write-baseline``. ``--ignore-baseline`` lists the whole backlog and
``--report`` counts it per file.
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

import audit_baseline  # noqa: E402
from corpus_paths import binding_corpus_scope  # noqa: E402
from lexical_vocabulary_audit import (  # noqa: E402
    _mask_inline_code_and_link_targets,
    _pathway_preceding_word,
)

ROOT = Path(__file__).resolve().parents[1]
RULE = "GATE-QUALIFIED-01"
BASELINE_NAME = "gate_qualified"
EXEMPT = frozenset({"doc_architecture.md"})

_GATE_WORD = re.compile(r"(?<![A-Za-z0-9-])(gates?)(?![A-Za-z0-9-])", re.IGNORECASE)

_BARE_PRECEDERS = frozenset(
    """
    a an the this that these those each every any another its their his her our your some no
    same other such own one two three single all both separate prior earlier new current
    published final first second third next strictest only
    """.split()
)

_NAMED_OBJECT = re.compile(r"\s+(?:of|for|on)\b", re.IGNORECASE)
_POINTER_TAIL = re.compile(
    r"\s+(?:above|below|that|which|it|its|each|their|whose|this|the|a|an|under|within|stated|named)\b",
    re.IGNORECASE,
)
_EMPHASIS = re.compile(r"^[*_]+")

ADVICE = (
    "bare 'gate': name which gate (Adoption Transition gate, verified-input gate, "
    "competency gate, go-live gate, certification gate, legitimacy gate, standing gate, ...)"
)


@dataclass(frozen=True)
class Finding:
    file: str
    line: int
    phrase: str
    text: str


def bare_gate_spans(check_line: str) -> list[tuple[int, int, str]]:
    """Return (start, end, preceding word) for each bare 'gate' on one masked line."""
    spans: list[tuple[int, int, str]] = []
    for match in _GATE_WORD.finditer(check_line):
        word = _pathway_preceding_word(check_line, match.start())
        if word not in _BARE_PRECEDERS:
            continue
        tail = _EMPHASIS.sub("", check_line[match.end() :])
        if _NAMED_OBJECT.match(tail) or _POINTER_TAIL.match(tail):
            continue
        spans.append((match.start(), match.end(), word))
    return spans


def bare_gate_phrases(check_line: str) -> list[str]:
    """Return the bare 'gate' phrases on one masked line (empty when the line passes)."""
    return [f"{word} {check_line[s:e]}" for s, e, word in bare_gate_spans(check_line)]


def scan_text(rel_path: str, text: str) -> list[Finding]:
    if rel_path in EXEMPT:
        return []
    findings: list[Finding] = []
    in_fence = False
    for idx, raw in enumerate(text.splitlines(), start=1):
        if raw.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        phrases = bare_gate_phrases(_mask_inline_code_and_link_targets(raw))
        if phrases:
            findings.append(Finding(file=rel_path, line=idx, phrase=phrases[0], text=raw.strip()))
    return findings


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--paths", nargs="*", help="Scan only these corpus files (baseline not applied).")
    parser.add_argument("--ignore-baseline", action="store_true", help="List every bare use, baselined or not.")
    parser.add_argument(
        "--write-baseline",
        action="store_true",
        help="Rewrite the shrink-only baseline (AUDIT-SCOPE-01) from the current findings.",
    )
    parser.add_argument("--report", action="store_true", help="Print the count of bare uses per file.")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    root = args.root.resolve()
    scope = list(binding_corpus_scope(root, include_support_docs=True))
    if args.paths:
        scope = [p for p in args.paths if p in set(scope)]
    findings: list[Finding] = []
    for rel_path in scope:
        path = root / rel_path
        if path.is_file():
            findings.extend(scan_text(rel_path, path.read_text(encoding="utf-8")))

    if args.report:
        counts = Counter(f.file for f in findings)
        for name, n in counts.most_common():
            print(f"{n:4d}  {name}")
        print(f"{len(findings):4d}  total")
        return 0

    use_baseline = not args.paths and not args.ignore_baseline
    baselined = 0
    stale: list[str] = []
    if use_baseline:
        seen: Counter = Counter()
        keyed = [(audit_baseline.make_key(f.file, f.text, seen), f.text, f) for f in findings]
        if args.write_baseline:
            audit_baseline.write(root, BASELINE_NAME, RULE, [(k, t) for k, t, _f in keyed])
            print(f"WROTE baseline: {len(keyed)} entries")
            return 0
        new, stale = audit_baseline.split(root, BASELINE_NAME, keyed)
        baselined = len(findings) - len(new)
        findings = new

    if not findings and not stale:
        extra = f"; {baselined} older use(s) in the shrink-only baseline" if baselined else ""
        print(f"PASS: {RULE} — no new bare 'gate'{extra}.")
        return 0
    print(f"FAIL: {RULE} — {len(findings)} bare 'gate' use(s), {len(stale)} stale baseline entr(ies).")
    for f in findings:
        print(f"  {f.file}:{f.line}: {RULE}: '{f.phrase}': {ADVICE}")
    for k in stale:
        print(f"  stale baseline entry (use fixed; remove it with --write-baseline): {k}")
    return 1


if __name__ == "__main__":
    sys.exit(main())

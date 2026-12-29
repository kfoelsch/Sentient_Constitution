#!/usr/bin/env python3
"""Catch a bare "body" where the text should say which kind of body it is.

Rule ID: BODY-QUALIFIED-01

Many kinds of body appear in the corpus: public bodies, enforcement
bodies, covered bodies, governing bodies. Written bare ("the body", "each body",
"another body") the word leaves the reader to work out which one is meant, most of
all where one body funds or checks another.

The audit reads each line (AUDIT-SCOPE-01). It flags the noun **body** / **bodies**
when the word before it is a determiner or a modifier that does not say what kind
of body it is (a, the, this, each, another, own, named, separate, specified, ...). It also catches generic selection instructions
such as "select bodies" and "choose a governing body".

For independent offices and forums, name the office or forum even in titles.
A qualified form is accepted: *public body*, *enforcement body*,
*governing body*, *covered body*, *triage body*.

Not matched: "body of ..." (a body of law or evidence); the physical body ("their
body", "body weight"); section headings, link text, and cited titles, which must match a heading;
inline code, link targets, fenced code, and `doc_architecture.md` (its dated move
log keeps the wording each move used).

Fix: name the kind (*enforcement body*), or use a plainer word
such as *institution*, *office*, or *forum*. Use "it" where nothing else fits.

Older uses sit in the shrink-only baseline
``tools/architecture/baselines/body_qualified.json``: a new bare use anywhere
fails, and a baseline entry whose line was fixed also fails until it is removed
with ``--write-baseline``. ``--ignore-baseline`` lists the whole backlog.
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
RULE = "BODY-QUALIFIED-01"
BASELINE_NAME = "body_qualified"
EXEMPT = frozenset({"doc_architecture.md"})  # its dated move log keeps the wording each move used

_OLD_NAME = re.compile(r"\bindependent[- \t*_]+bod(?:y|ies)\b", re.IGNORECASE)
_BODY_WORD = re.compile(r"(?<![A-Za-z0-9-])(body|bodies)(?![A-Za-z0-9-])", re.IGNORECASE)

# Words that leave "body" unqualified: determiners, numerals, prepositions, conjunctions, verbs,
# and modifiers that do not say what kind of body it is.
_BARE_PRECEDERS = frozenset(
    """
    a an the this that these those each every any another its our whose which what some no neither
    either both same other such own one two three first second third only sole main further additional
    separate different listed named relevant stated all more most few several many or and but nor on
    for in under by with from to at as when if where is are was were be between among across against
    certain particular whole new specified select selects choose chooses chose s
    """.split()
)

# A generic selection instruction still leaves the institution unnamed.
_SELECTION = re.compile(
    r"\b(?:choos(?:e|es|ing)|chose|chosen|select(?:s|ed|ing)?)\s+(?:(?:a|the)\s+)?governing\s+$",
    re.IGNORECASE,
)

# A body of law or evidence, and the physical body.
_OTHER_SENSE = re.compile(r"\s+(?:of|weight|mass|temperature|parts?|heat|fluids?|text)\b", re.IGNORECASE)
_HEADING = re.compile(r"^\s*(?:<a [^>]*></a>\s*)?#{1,6}\s")
_LINK_TEXT = re.compile(r"\[[^\]]*\](?=\()")
_CITED_TITLE = re.compile(r"§+\s?[\d.]+[*]*\s+\(?\*[^*]+\*")  # §7 (*Working with Other Institutions*)
# The physical body, as in "body and mind", "a body or a mind", "their own body".
_PHYSICAL = re.compile(
    r"\b(?:body\s*(?:,|and|or)\s+(?:the\s+|a\s+)?minds?|minds?\s+(?:and|or)\s+(?:the\s+|a\s+)?bod(?:y|ies)"
    r"|(?:their|one['’]s|sentient['’]s)\s+own\s+body|self-ownership of body|sentient, its body)\b",
    re.IGNORECASE,
)


def _blank(match: re.Match[str]) -> str:
    return "x" * len(match.group(0))

ADVICE = (
    "name the independent office or forum, or say which kind of body (enforcement body, ...) "
    "or use a plainer word such as institution, office, or forum"
)


@dataclass(frozen=True)
class Finding:
    file: str
    line: int
    phrase: str
    text: str


def bare_body_phrases(check_line: str) -> list[str]:
    """Return the bare 'body' phrases on one masked line (empty when the line passes)."""
    if _HEADING.match(check_line):
        return []
    check_line = _PHYSICAL.sub(_blank, check_line)
    phrases: list[str] = []
    for match in _BODY_WORD.finditer(check_line):
        word = _pathway_preceding_word(check_line, match.start())
        if _OTHER_SENSE.match(check_line[match.end() :]):
            continue
        if word == "governing":
            selection = _SELECTION.search(check_line[:match.start()].rstrip("*_"))
            if selection:
                word = selection.group().strip().lower()
            else:
                continue
        elif word not in _BARE_PRECEDERS:
            continue
        phrases.append(f"{word} {match.group(1)}")
    return phrases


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
        # The retired term is also disallowed in headings and visible link labels.
        visible = _mask_inline_code_and_link_targets(raw)
        old = _OLD_NAME.search(visible)
        if old:
            findings.append(Finding(file=rel_path, line=idx, phrase=old.group(), text=raw.strip()))
            continue
        # Link text goes first: it must match the title it points to.
        check_line = _mask_inline_code_and_link_targets(_CITED_TITLE.sub(_blank, _LINK_TEXT.sub(_blank, raw)))
        phrases = bare_body_phrases(check_line)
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
        print(f"PASS: {RULE} — no new bare 'body'{extra}.")
        return 0
    print(f"FAIL: {RULE} — {len(findings)} bare 'body' use(s), {len(stale)} stale baseline entr(ies).")
    for f in findings:
        print(f"  {f.file}:{f.line}: {RULE}: '{f.phrase}': {ADVICE}")
    for k in stale:
        print(f"  stale baseline entry (use fixed; remove it with --write-baseline): {k}")
    return 1


if __name__ == "__main__":
    sys.exit(main())

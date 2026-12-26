#!/usr/bin/env python3
"""Require a linked chapter or subcore cite to carry its title inside the link (CITE-TITLE-IN-LINK-01).

The corpus named linked cites two ways side by side, for example:

- ``[Subcore 7-D](subcore_07.040_public_information_office.md#…) (*Public Information Office*)``
- ``[Subcore 7-C Public Stewardship Office](subcore_07.030_public_stewardship_office.md#…)``

Both satisfy CHAPTER-CITE-NAME-01 and SUBCORE-CITE-02, so a reader saw two styles in one
paragraph. CITE-TITLE-IN-LINK-01 picks one: when a cite is a Markdown link, its title goes
inside the link text, as more than two thousand section cites already do
(``[Subcore 8-B §6.5.3 System Class Scaling and Escalation](…)``).

A finding is a link whose text starts with ``Chapter <Name>`` or ``Subcore N-X`` (optionally
bold, optionally followed by ``§…``, ``Part X`` or ``Article …``) and is followed directly by a
capitalized italic gloss ``(*Title*)``. A lowercase gloss such as ``(*what automation may
finish*)`` is a description, not a title, and passes. Unlinked cites (``Chapter Four
(*Foundational Rights*)``, ``**Chapter Two §19.5** (*…*)``) have no link text to hold the
title and keep the gloss form.

``--fix`` moves the gloss into the link text (``[Subcore 7-D Public Information Office](…)``),
or drops it when the link text already contains it. A gloss beside a link that already
carries a different title names an item inside the cited part (``[Chapter Seven §4 The
Bodies This Constitution Creates](…) (*Public Policy Office*)``) and passes.

The corpus was brought into line when the rule was added (908 cites moved), so the
shrink-only baseline ``tools/architecture/baselines/cite_title_in_link.json`` is not
needed and does not exist; ``--write-baseline`` stays for AUDIT-SCOPE-01 parity.
Headings, fenced code, inline code spans, footer navigation lines, and
``doc_architecture.md`` are out of scope.

CITE-FIRST-01 (same script, shrink-only baseline for legacy parenthetical rows): in a list
item that pairs a cite with a description, the cite comes first and the description follows
a colon, as in more than eight hundred rows already (``- [§4.1 The Materiality Threshold](#…):
which proposals must be evaluated;``). An item written the other way round — either a
lowercase description, a colon, then a lone chapter, subcore, Article, section, or
implementation-document cite (``- which proposals must be evaluated: [§4.1 The Materiality
Threshold](#…);``), or a lowercase description ending with that lone cite in parentheses
(``- the recertification wait ([**Article XIII-C**](…) (*Recertification for New Material
Authority*));``) — fails. The description may close with several cites joined by a comma, a
semicolon, ``and``, or ``or``, and the last cite may carry a note (``, its anti-pretext
floor``).

A labeled item is held to the same order: ``- **Procurement capture:** steering a procurement
toward a party ([Article XV-A](…) (*Non-Capture Structure*));`` fails, and the fixed form keeps
the label and puts the cite between it and the description, as in ``- **Procurement capture**
([Article XV-A](…) (*Non-Capture Structure*)): steering a procurement toward a party;``. A
Definitions Home link (``#def…``) counts as a cite here. A labeled item that runs to more than one
sentence, or whose text opens with a capital, is a rule with its source after it, not a
description of the cite, and passes.

``--fix`` swaps the two halves and keeps the trailing ``;``, ``.``,
``, and`` or ``; and``. A row whose link is a plain term (``- its outcome measure:
[Wellbeing](…)``) or a code path is a labeled field, not a cite, and is out of scope.

Rule IDs: CITE-TITLE-IN-LINK-01, CITE-FIRST-01
"""

from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from pathlib import Path

_TOOLS = Path(__file__).resolve().parent
if str(_TOOLS) not in sys.path:
    sys.path.insert(0, str(_TOOLS))

import audit_baseline  # noqa: E402
from corpus_paths import binding_corpus_scope  # noqa: E402

RULE = "CITE-TITLE-IN-LINK-01"
BASELINE_NAME = "cite_title_in_link"
EXEMPT = frozenset({"doc_architecture.md"})

CHAPTER_WORD = (
    r"Twenty-Four|Twenty-Three|Twenty-Two|Twenty-One|Twenty|"
    r"Nineteen|Eighteen|Seventeen|Sixteen|Fifteen|Fourteen|Thirteen|Twelve|Eleven|Ten|"
    r"Nine|Eight|Seven|Six|Five|Four|Three|Two|One|Zero"
)
# The cite label at the start of the link text, and any locator after it.
LABEL_RE = re.compile(
    rf"^(?P<open>[*_]*)(?P<label>(?:Chapters?\s+(?:{CHAPTER_WORD})|Subcores?\s+\d+-[A-Z]{{1,2}}))"
    r"(?P<loc>(?:\s*,?\s*(?:§+\s*[\d.]+[a-z]?|Part\s+[A-Z]\b|Articles?\s+[IVXL]+(?:\.\d+)*))*)"
    r"(?P<close>[*_]*)(?P<rest>.*)$",
    re.S,
)
# [text](url) followed directly by a capitalized italic gloss (*Title*) or (_Title_).
LINK_GLOSS_RE = re.compile(
    r"\[(?P<text>(?:[^\[\]]|\[[^\]]*\])*)\]\((?P<url>[^)\s]+)\)"
    r"(?P<gap>\s*)\((?P<mark>\*|_)(?P<gloss>[A-Z0-9][^*_()]*?)(?P=mark)\)"
)
FIRST_RULE = "CITE-FIRST-01"
_CITE_CORE = (
    r"(?:\[[*_]*(?:§|Chapters?\s|Subcores?\s|Articles?\s|(?:CJS|CS|CI|CF)-\d)[^\]]*\]\([^)\s]+\)"
    r"|\*\*(?:§|Chapters?\s|Subcores?\s|Articles?\s|(?:CJS|CS|CI|CF)-\d)[^*]*\*\*)"
    r"(?:\s*\((?:\*|_)[^()]*?(?:\*|_)\))?"
)
# - <lowercase description>: [<cite>](url) [(*Gloss*)]<tail>
DESC_FIRST_RE = re.compile(
    rf"^(?P<indent>\s*[-*+]\s+)(?P<desc>[a-z][^\[\]]*?):\s+"
    rf"(?P<cite>{_CITE_CORE})"
    r"(?P<tail>[;.,]?(?:\s+(?:and|or))?)\s*$"
)
# - <lowercase description> ([<cite>](url) [(*Gloss*)])<tail>
DESC_FIRST_PAREN_RE = re.compile(
    rf"^(?P<indent>\s*[-*+]\s+)(?P<desc>[a-z][^\[\]()]*?)\s+\("
    rf"(?P<cite>{_CITE_CORE})"
    r"\)(?P<tail>[;.,]?(?:\s+(?:and|or))?)\s*$"
)
# Several cites in one parenthesis, and a note on the last one (", its anti-pretext floor").
_CITE_JOIN = r"(?:\s*[,;]\s*(?:and\s+|or\s+)?|\s+(?:and|or)\s+)"
_CITE_NOTE = r"(?:,\s+[^()\[\]]+)?"
# - <lowercase description> (<cite> and <cite>[, note])<tail>
DESC_FIRST_CITES_RE = re.compile(
    rf"^(?P<indent>\s*[-*+]\s+)(?P<desc>[a-z][^\[\]()]*?)\s+\("
    rf"(?P<cite>{_CITE_CORE}(?:{_CITE_JOIN}{_CITE_CORE})*{_CITE_NOTE})"
    r"\)(?P<tail>[;.,]?(?:\s+(?:and|or))?)\s*$"
)
# - **Label:** <lowercase description> (<cite>[ and <cite>][, note])<tail>
_LABELED_CITE = rf"(?:{_CITE_CORE}|\[[^\]]+\]\([^)\s]*#def[^)\s]*\))"
LABELED_DESC_FIRST_RE = re.compile(
    r"^(?P<indent>\s*[-*+]\s+)(?P<mark>\*\*|\*)(?P<label>[^*]+?)(?P<colon>:?)(?P=mark)(?P<sep>:|\s+—)?\s+"
    r"(?P<desc>[a-z](?:[^\[\]()]|\[[^\[\]]*\]\([^()\s]+\)|\([^()\[\]]*\))*?)\s+\("
    rf"(?P<cite>{_LABELED_CITE}(?:{_CITE_JOIN}{_LABELED_CITE})*{_CITE_NOTE})"
    r"\)(?P<tail>[;.,]?(?:\s+(?:and|or))?)\s*$"
)
_SENTENCE_BREAK_RE = re.compile(r"[.?!][*_\"”]*\s+[*_\"“\[]*[A-Z]")


def _labeled_cite_first_fix(line: str) -> str | None:
    m = LABELED_DESC_FIRST_RE.match(line)
    # A label is set off by a colon or a dash; bold words that open a sentence are not one.
    if m is None or not (m.group("colon") or m.group("sep")):
        return None
    if _SENTENCE_BREAK_RE.search(m.group("desc")):
        return None
    mark = m.group("mark")
    return (
        f"{m.group('indent')}{mark}{m.group('label')}{mark} ({m.group('cite')}): "
        f"{m.group('desc').strip()}{m.group('tail')}"
    )


def cite_first_fix(line: str) -> str | None:
    """Return the line with the cite moved first, or None when the line passes."""
    labeled = _labeled_cite_first_fix(line)
    if labeled is not None:
        return labeled
    m = DESC_FIRST_RE.match(line) or DESC_FIRST_PAREN_RE.match(line) or DESC_FIRST_CITES_RE.match(line)
    if m is None:
        return None
    return f"{m.group('indent')}{m.group('cite')}: {m.group('desc').strip()}{m.group('tail')}"


SKIP_LINE_RE = re.compile(r"^\s*(\*\*(Previous|Next) file:\*\*|#{1,6} )")
CODE_SPAN_RE = re.compile(r"`[^`]*`")


def _norm(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", text.lower()).strip()


def _replacement(m: re.Match[str]) -> str | None:
    """Return the fixed cite for one finding, or None when a person must choose."""
    text, url, gloss = m.group("text"), m.group("url"), m.group("gloss").strip()
    lm = LABEL_RE.match(text)
    if lm is None:
        return None
    rest = lm.group("rest").strip(" —–:-")
    if rest:
        if _norm(gloss) in _norm(rest):
            return f"[{text}]({url})"
        return None
    # Keep the title inside any bold or italic around the label: [**Chapter Two Values**](…).
    return f"[{lm.group('open')}{lm.group('label')}{lm.group('loc')} {gloss}{lm.group('close')}]({url})"


def _iter_findings(line: str):
    masked = CODE_SPAN_RE.sub(lambda c: "\x00" * len(c.group(0)), line)
    for m in LINK_GLOSS_RE.finditer(masked):
        if "\x00" in m.group(0):
            continue
        lm = LABEL_RE.match(m.group("text"))
        if lm is None:
            continue
        rest = lm.group("rest").strip(" —–:-")
        if rest and _norm(m.group("gloss")) not in _norm(rest):
            # The link already carries its title; the gloss names something inside it.
            continue
        yield m


def _lines(text: str):
    in_fence = False
    for lineno, line in enumerate(text.splitlines(), 1):
        stripped = line.lstrip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            in_fence = not in_fence
            yield lineno, line, False
            continue
        yield lineno, line, not (in_fence or SKIP_LINE_RE.match(line))


def scan_text_detailed(rel: str, text: str) -> list[tuple[str, str, str]]:
    if rel in EXEMPT:
        return []
    findings: list[tuple[str, str, str]] = []
    seen: Counter[str] = Counter()
    for lineno, line, active in _lines(text):
        if not active:
            continue
        fixed_line = cite_first_fix(line)
        if fixed_line is not None:
            snippet = f"{FIRST_RULE} | {line.strip()[:120]}"
            key = audit_baseline.make_key(rel, snippet, seen)
            findings.append(
                (key, snippet, f"{rel}:{lineno}: {FIRST_RULE}: the description comes before its cite; write '{fixed_line.strip()[:160]}'")
            )
        for m in _iter_findings(line):
            cite = f"[{m.group('text')}](…) (*{m.group('gloss')}*)"
            snippet = f"{m.group('text')} | {m.group('gloss')}"
            key = audit_baseline.make_key(rel, snippet, seen)
            fixed = _replacement(m)
            hint = (
                f"write '{fixed.split('](')[0]}](…)'" if fixed else "put one title inside the link text and drop the gloss"
            )
            msg = f"{rel}:{lineno}: {RULE}: {cite} has its title outside the link: {hint}"
            findings.append((key, snippet, msg))
    return findings


def scan_text(rel: str, text: str) -> list[str]:
    return [msg for _k, _s, msg in scan_text_detailed(rel, text)]


def fix_text(rel: str, text: str) -> tuple[str, int]:
    """Move each fixable gloss into its link text. Returns (new_text, fixes)."""
    if rel in EXEMPT:
        return text, 0
    out: list[str] = []
    count = 0
    for _lineno, line, active in _lines(text):
        if active:
            pieces: list[str] = []
            pos = 0
            for m in _iter_findings(line):
                fixed = _replacement(m)
                if fixed is None:
                    continue
                pieces.append(line[pos : m.start()])
                pieces.append(fixed)
                pos = m.end()
                count += 1
            pieces.append(line[pos:])
            line = "".join(pieces)
            swapped = cite_first_fix(line)
            if swapped is not None:
                line = swapped
                count += 1
        out.append(line)
    new = "\n".join(out)
    if text.endswith("\n"):
        new += "\n"
    return new, count


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--root", default=".")
    ap.add_argument("--fix", action="store_true", help="Move fixable glosses into the link text.")
    ap.add_argument(
        "--write-baseline",
        action="store_true",
        help=f"Rewrite the shrink-only {RULE} baseline from a full scan.",
    )
    args = ap.parse_args(argv)
    root = Path(args.root).resolve()

    files = [
        rel
        for rel in binding_corpus_scope(root)
        if rel.endswith(".md") and (root / rel).exists()
    ]

    if args.fix:
        total = 0
        for rel in files:
            path = root / rel
            text = path.read_text(encoding="utf-8")
            new, n = fix_text(rel, text)
            if n:
                path.write_text(new, encoding="utf-8")
                total += n
                print(f"  {rel}: {n} cite(s) fixed")
        print(f"{RULE}/{FIRST_RULE}: fixed {total} cite(s).")
        return 0

    all_findings: list[tuple[str, str, str]] = []
    for rel in files:
        all_findings.extend(scan_text_detailed(rel, (root / rel).read_text(encoding="utf-8")))

    if args.write_baseline:
        entries = [(k, s) for k, s, _m in all_findings]
        audit_baseline.write(root, BASELINE_NAME, RULE, entries)
        print(f"Wrote {len(entries)} {RULE} baseline entry(ies).")
        return 0

    new_findings, stale = audit_baseline.split(root, BASELINE_NAME, all_findings)
    failed = False
    if new_findings:
        failed = True
        print(f"FAIL: {RULE}/{FIRST_RULE} — {len(new_findings)} cite(s) out of place.")
        for msg in new_findings:
            print("  " + msg)
    if stale:
        failed = True
        print(
            f"FAIL: {RULE} — {len(stale)} stale baseline entry(ies) in "
            f"{audit_baseline.BASELINE_DIR / (BASELINE_NAME + '.json')} (fixed; run --write-baseline to shrink)."
        )
        for k in stale[:20]:
            print("  " + k)
    if failed:
        return 2
    print(
        f"PASS: {RULE}/{FIRST_RULE} — every linked cite carries its title inside the link and leads its list item "
        f"({len(all_findings)} legacy baseline entry(ies) tracked)."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())

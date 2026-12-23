#!/usr/bin/env python3
"""Find ungrouped lists of provisions, and overlong provisions and sub-items, that are hard to read.

Rule ID: STRUCTURE-DENSITY-01 (shrink-only baseline gate)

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

Overlong prose paragraph. A non-table, non-blockquote operational prose paragraph (excluding
``*In plain terms:*`` lines) with more than PROSE_WORDS words should be broken into bullets or
shorter paragraphs.

Inline semicolon list. A list item or prose line with at least SEMICOLONS semicolons (4+ clauses
packed onto one line) should be broken into bullets or sub-items. Semicolons inside Markdown link
targets or HTML entities are not counted.

Not read: fenced code, the Trace and Definitions widgets (the ``<details>`` blocks), tables,
and ``doc_architecture.md``. A run that reads better ungrouped, or a provision that reads better whole, can carry the
marker ``<!-- structure-density: keep -->`` (on the run's first provision, or on that line).

The audit reads every file of the constitutional text (AUDIT-SCOPE-01). By default it enforces a
shrink-only baseline (``tools/architecture/baselines/structure_density.json``): any new ungrouped
list or overlong item exits 2, while legacy entries stay tracked in the baseline and reported on
an ``ADVISORY:`` summary line. ``--write-baseline`` refreshes the baseline from a full scan,
``--strict`` exits 1 when it finds any finding (ignoring the baseline), and ``--report`` prints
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

import audit_baseline  # noqa: E402
from corpus_paths import binding_corpus_scope  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
RULE = "STRUCTURE-DENSITY-01"
BASELINE_NAME = "structure_density"
MANY = 5
SOME = 4
LONG = 20
WORDS = 70
PROSE_WORDS = 100
SEMICOLONS = 3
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
    semicolons: int = 0  # set for an inline semicolon list in a bullet or prose line
    snippet: str = ""


_TARGET = re.compile(r"\]\([^)\s]+\)")
_ENTITY = re.compile(r"&[A-Za-z0-9#]+;")


def overlong(line: str) -> int:
    """Word count of the list item on this line when it is overlong, else 0."""
    words = len(re.findall(r"[A-Za-z0-9][\w'’-]*", _TARGET.sub("]", line)))
    return 0 if words <= WORDS or MARKER in line else words


def overlong_prose(line: str) -> int:
    """Word count of a prose paragraph when it exceeds PROSE_WORDS, else 0."""
    stripped = line.strip()
    if (
        MARKER in line
        or stripped.startswith("|")
        or stripped.startswith(">")
        or stripped.startswith("*In plain terms:")
    ):
        return 0
    words = len(re.findall(r"[A-Za-z0-9][\w'’-]*", _TARGET.sub("]", line)))
    return 0 if words <= PROSE_WORDS else words


def inline_semicolons(line: str) -> int:
    """Semicolon count on this line when it packs an inline list (>= SEMICOLONS), else 0."""
    if MARKER in line:
        return 0
    clean = _ENTITY.sub("", _TARGET.sub("]", line))
    count = clean.count(";")
    return count if count >= SEMICOLONS else 0


def scan_text(rel_path: str, text: str) -> list[Finding]:
    if rel_path in EXEMPT:
        return []
    findings: list[Finding] = []
    section = ""
    start = provisions = items = 0
    start_snippet = ""
    flat = False
    nested: list[list[int | bool | str]] = []  # [indent, start_line, count, kept, snippet]

    def flush_nested(min_indent: int = 0) -> None:
        while nested and int(nested[-1][0]) >= min_indent:
            _ind, n_start, n_count, n_kept, n_snip = nested.pop()
            if not n_kept and int(n_count) >= MANY:
                findings.append(Finding(rel_path, int(n_start), section, int(n_count), int(n_count), 0, 0, str(n_snip)))

    def close() -> None:
        nonlocal start, provisions, items, flat, start_snippet
        flush_nested(0)
        if not flat and (provisions >= MANY or (provisions >= SOME and items >= LONG)):
            findings.append(Finding(rel_path, start, section, provisions, items, 0, 0, start_snippet))
        start = provisions = items = 0
        start_snippet = ""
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
            flush_nested(0)
            if not provisions:
                start, flat, start_snippet = idx, MARKER in raw, stripped[:100]
            provisions += 1
            items += 1
            words = overlong(raw)
            if words:
                findings.append(Finding(rel_path, idx, section, 1, 1, words, 0, stripped[:100]))
            semis = inline_semicolons(raw)
            if semis:
                findings.append(Finding(rel_path, idx, section, 1, 1, 0, semis, stripped[:100]))
        elif raw[0].isspace():
            indent = len(raw) - len(raw.lstrip(" "))
            if _ITEM.match(raw):
                flush_nested(indent + 1)
                if nested and int(nested[-1][0]) == indent:
                    nested[-1][2] = int(nested[-1][2]) + 1
                else:
                    nested.append([indent, idx, 1, MARKER in raw, stripped[:100]])
                items += bool(provisions)
                words = overlong(raw)
                if words:
                    findings.append(Finding(rel_path, idx, section, 0, 1, words, 0, stripped[:100]))
                semis = inline_semicolons(raw)
                if semis:
                    findings.append(Finding(rel_path, idx, section, 0, 1, 0, semis, stripped[:100]))
            else:
                flush_nested(indent + 1)
        elif stripped.startswith("<a id="):
            continue
        else:
            close()
            if not stripped.startswith("|"):
                p_words = overlong_prose(raw)
                if p_words:
                    findings.append(Finding(rel_path, idx, section, 0, 0, p_words, 0, stripped[:100]))
                semis = inline_semicolons(raw)
                if semis:
                    findings.append(Finding(rel_path, idx, section, 0, 0, 0, semis, stripped[:100]))
    close()
    return findings


def _format_finding(f: Finding) -> str:
    if f.words:
        kind = "top-level item" if f.provisions else ("sub-item" if f.items else "prose paragraph")
        what = f"one {kind} of {f.words} words"
    elif f.semicolons:
        kind = "top-level item" if f.provisions else ("sub-item" if f.items else "prose line")
        what = f"inline semicolon list ({f.semicolons} semicolons) in {kind}"
    else:
        what = f"{f.provisions} top-level items, {f.items} list items, no group headings"
    return f"{f.file}:{f.line}: {RULE}: {what}: {f.section}"


def _detailed_findings(findings: list[Finding]) -> list[tuple[str, str, str]]:
    seen_by_file: dict[str, Counter[str]] = {}
    out: list[tuple[str, str, str]] = []
    for f in findings:
        seen = seen_by_file.setdefault(f.file, Counter())
        if f.words:
            kind = "overlong" if f.items else "overlong-prose"
        elif f.semicolons:
            kind = "inline-list"
        else:
            kind = "ungrouped"
        snippet = f"{kind} | {f.section} | {f.snippet}"
        key = audit_baseline.make_key(f.file, snippet, seen)
        out.append((key, snippet, _format_finding(f)))
    return out


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--paths", nargs="*", help="Scan only these corpus files.")
    parser.add_argument("--report", action="store_true", help="Print the count of findings per file.")
    parser.add_argument("--strict", action="store_true", help="Exit 1 when there is any finding (ignores baseline).")
    parser.add_argument(
        "--write-baseline",
        action="store_true",
        help="Rewrite the shrink-only STRUCTURE-DENSITY-01 baseline from a full scan.",
    )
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
    if args.write_baseline:
        detailed = _detailed_findings(findings)
        entries = [(k, s) for k, s, _m in detailed]
        audit_baseline.write(root, BASELINE_NAME, RULE, entries)
        print(
            f"Wrote {len(entries)} {RULE} baseline entry(ies) to "
            f"{audit_baseline.BASELINE_DIR / (BASELINE_NAME + '.json')}."
        )
        return 0
    if args.paths or args.strict:
        for f in sorted(findings, key=lambda f: (-f.items, -f.words, -f.semicolons)):
            print("  " + _format_finding(f))
        verdict = "PASS" if not findings else ("FAIL" if args.strict else "ADVISORY")
        ungrouped = sum(not f.words and not f.semicolons for f in findings)
        overlong_n = sum(bool(f.words and f.items) for f in findings)
        overlong_prose_n = sum(bool(f.words and not f.items) for f in findings)
        inline_n = sum(bool(f.semicolons) for f in findings)
        print(
            f"{verdict}: {RULE}: {ungrouped} ungrouped list(s), "
            f"{overlong_n} overlong item(s), "
            f"{overlong_prose_n} overlong prose paragraph(s), "
            f"{inline_n} inline semicolon list(s)."
        )
        return 1 if findings and args.strict else 0

    detailed = _detailed_findings(findings)
    new_findings, stale = audit_baseline.split(root, BASELINE_NAME, detailed)
    failed = False
    if new_findings:
        failed = True
        print(
            f"FAIL: {RULE} — {len(new_findings)} new ungrouped list(s), overlong item(s), "
            f"overlong prose paragraph(s), or inline semicolon list(s)."
        )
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
    ungrouped = sum(not f.words and not f.semicolons for f in findings)
    overlong_n = sum(bool(f.words and f.items) for f in findings)
    overlong_prose_n = sum(bool(f.words and not f.items) for f in findings)
    inline_n = sum(bool(f.semicolons) for f in findings)
    print(
        f"PASS: {RULE} — no new ungrouped lists, overlong items, overlong prose paragraphs, "
        f"or inline semicolon lists ({len(findings)} legacy baseline entry(ies) tracked)."
    )
    print(
        f"ADVISORY: {RULE}: {ungrouped} ungrouped list(s), "
        f"{overlong_n} overlong item(s), "
        f"{overlong_prose_n} overlong prose paragraph(s), "
        f"{inline_n} inline semicolon list(s) in shrink-only baseline."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())

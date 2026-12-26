#!/usr/bin/env python3
"""Require every bare 'Chapter <Name>' cite to carry a title or specific section/article.

Aligned with SECTION-CITE-NAME-01, ARTICLE-CITE-GLOSS-01, and SUBCORE-CITE-02:
a reader encountering ``Chapter Four`` in prose should not have to remember
which chapter number owns which topic.

CHAPTER-CITE-NAME-01 passes when ``Chapter <Name>``:
- cites a specific part, section, or article (``Chapter Four §3 …``,
  ``Chapter Four, Article VI …``, ``Chapter Four Part A …`` — checked by
  SECTION-CITE-NAME-01 / ARTICLE-CITE-GLOSS-01);
- carries a capitalized title in its link text (``[Chapter Four Foundational Rights](…)``
  or ``[Chapter Four — Foundational Rights](…)``);
- is followed by a capitalized title gloss (``Chapter Four (*Foundational Rights*)``,
  ``[Chapter Four](…) (*Foundational Rights*)``, or ``Chapter Four — Foundational Rights``); or
- directly modifies a capitalized constitutional term (``Chapter Four Rights Floor``,
  ``Chapter Ten Standing Record``).

Pre-existing bare ``Chapter <Name>`` cites are tracked in the shrink-only
baseline ``tools/architecture/baselines/chapter_cite_name.json`` (AUDIT-SCOPE-01).

Headings, fenced code, inline code spans, link URLs, footer navigation lines,
and ``doc_architecture.md`` are out of scope.

CHAPTER-LINK-NUMBER-01 (no baseline): a link that names one chapter must point at that
chapter's file. ``[Chapter Twenty-Eight](core_20.000_non_regression.md#…)`` and
``Chapters [Seventeen](core_11.000_….md) and [Eighteen](core_12.000_….md)`` are stale numbers
left by a renumbering. Chapter numbers come from ``tools/architecture/chapter_numbers.json``.
A range such as ``[Chapters Ten through Sixteen](core_01.000_constitutional_map.md#…)`` names
no single chapter and is out of scope.

Rule IDs: CHAPTER-CITE-NAME-01, CHAPTER-LINK-NUMBER-01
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

ROOT = Path(__file__).resolve().parents[1]
RULE = "CHAPTER-CITE-NAME-01"
BASELINE_NAME = "chapter_cite_name"
EXEMPT = frozenset({"doc_architecture.md"})

CHAPTER_WORD = (
    r"Twenty-Four|Twenty-Three|Twenty-Two|Twenty-One|Twenty|"
    r"Nineteen|Eighteen|Seventeen|Sixteen|Fifteen|Fourteen|Thirteen|Twelve|Eleven|Ten|"
    r"Nine|Eight|Seven|Six|Five|Four|Three|Two|One"
)
CHAPTER_RE = re.compile(rf"\bChapters?\s+(?:{CHAPTER_WORD})(?![-\w])")
LINK_RULE = "CHAPTER-LINK-NUMBER-01"
_ONES = ["One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine"]
WORD_NUMBER = {
    w.casefold(): i
    for i, w in enumerate(
        ["Zero", *_ONES, "Ten", "Eleven", "Twelve", "Thirteen", "Fourteen", "Fifteen", "Sixteen",
         "Seventeen", "Eighteen", "Nineteen", "Twenty"]
    )
}
WORD_NUMBER.update({f"twenty-{w.casefold()}": 21 + i for i, w in enumerate(_ONES)})
ANY_WORD = "|".join(sorted((w for w in WORD_NUMBER), key=len, reverse=True))
# [Chapter <Word> …](…core_NN….md…)
CHAPTER_LINK_RE = re.compile(
    rf"\[[*_]*Chapter\s+[*_]*(?P<word>{ANY_WORD})(?![-\w])(?P<rest>[^\]]*)\]\((?P<target>[^)\s#]*core_[^)\s#/]+\.md)",
    re.I,
)
# Chapters [<Word>](…core_NN….md) and [<Word>](…)
LIST_LINK_RE = re.compile(
    rf"\[[*_]*(?P<word>{ANY_WORD})[*_]*\]\((?P<target>[^)\s#]*core_[^)\s#/]+\.md)", re.I
)
LIST_LEAD_RE = re.compile(r"\bChapters\s+(?:\[[^\]]*\]\([^)]*\)[\s,]*(?:and|or)?\s*)*$")
RANGE_RE = re.compile(r"\b(?:through|to|and|or)\b|[–—-]\s*(?:Chapter|\w+teen|Twenty)", re.I)
_CHAPTER_OF: dict[str, int] | None = None


def chapter_of_file(root: Path) -> dict[str, int]:
    """Map each active core file name to its chapter number (chapter_numbers.json)."""
    global _CHAPTER_OF
    if _CHAPTER_OF is None:
        import json

        data = json.loads((root / "tools/architecture/chapter_numbers.json").read_text(encoding="utf-8"))
        _CHAPTER_OF = {
            row["destination_file"]: int(row["core_home"])
            for row in data["chapters"]
            if row.get("layer") == "CORE" and row.get("status") == "active" and row.get("destination_file")
        }
    return _CHAPTER_OF


def scan_link_numbers(rel: str, text: str, chapter_of: dict[str, int]) -> list[str]:
    """CHAPTER-LINK-NUMBER-01: a link naming one chapter points at that chapter's file."""
    if rel in EXEMPT:
        return []
    out: list[str] = []
    in_fence = False
    for lineno, line in enumerate(text.splitlines(), 1):
        if line.lstrip().startswith("```") or line.lstrip().startswith("~~~"):
            in_fence = not in_fence
            continue
        if in_fence or SKIP_LINE_RE.match(line):
            continue
        hits = []
        for m in CHAPTER_LINK_RE.finditer(line):
            if RANGE_RE.search(m.group("rest")):
                continue
            hits.append(m)
        for m in LIST_LINK_RE.finditer(line):
            if LIST_LEAD_RE.search(line[: m.start()]):
                hits.append(m)
        for m in hits:
            name = Path(m.group("target")).name
            actual = chapter_of.get(name)
            cited = WORD_NUMBER[m.group("word").casefold()]
            if actual is not None and actual != cited:
                out.append(
                    f"{rel}:{lineno}: {LINK_RULE}: link names Chapter {m.group('word')} ({cited}) "
                    f"but points at {name}, which is Chapter {actual}: fix the stale number"
                )
    return out
SKIP_LINE_RE = re.compile(r"^\s*(\*\*(Previous|Next) file:\*\*|#{1,6} )")
CODE_SPAN_RE = re.compile(r"`[^`]*`")
LINK_URL_RE = re.compile(r"\]\([^)\s]+\)")

# What may appear immediately after "Chapter <Name>" (after optional link/bold closing)
# to qualify as a named or specific cite:
AFTER_NAMED_RE = re.compile(
    r"^(?:"
    r"[\s*_]*(?:,\s*)?(?:§+|section\s+\d|Part\s+[A-G]\b|Articles?\s+[IVX]+\b)"
    r"|[\s*_]*[—–:]\s*[*_]*[A-Z]"
    r"|[\s*_]*\(\s*[*_]*[A-Z0-9][^*)]*[*_]*\s*\)"
    r"|\s+[*_]*[A-Z][A-Za-z0-9'-]*"
    r")"
)
# Inside a Markdown link: "[Chapter Four](url)" — skip the "(url)" when looking ahead.
CLOSE_LINK_RE = re.compile(r"^[\s*_]*\]\([^)\s]+\)")


def _mask_spans(line: str) -> str:
    """Mask inline code spans and link URLs so regex matches stay in visible prose."""
    out = CODE_SPAN_RE.sub(lambda m: " " * len(m.group(0)), line)
    return LINK_URL_RE.sub(lambda m: "]" + " " * (len(m.group(0)) - 1), out)


def _is_named(line: str, end: int) -> bool:
    rest = line[end:]
    # If inside a Markdown link "[Chapter Four](...)", check inside link text first,
    # and if the link closes immediately, check what follows the link.
    m_close = CLOSE_LINK_RE.match(rest)
    if m_close:
        after_link = rest[m_close.end() :]
        return bool(AFTER_NAMED_RE.match(after_link))
    return bool(AFTER_NAMED_RE.match(rest))


def scan_text_detailed(rel: str, text: str) -> list[tuple[str, str, str]]:
    if rel in EXEMPT:
        return []
    findings: list[tuple[str, str, str]] = []
    seen: Counter[str] = Counter()
    in_fence = False
    for lineno, line in enumerate(text.splitlines(), 1):
        if line.lstrip().startswith("```") or line.lstrip().startswith("~~~"):
            in_fence = not in_fence
            continue
        if in_fence or SKIP_LINE_RE.match(line):
            continue
        masked = _mask_spans(line)
        for m in CHAPTER_RE.finditer(masked):
            if _is_named(line, m.end()):
                continue
            cite = m.group(0)
            snippet = f"{cite} | {line.strip()[:120]}"
            key = audit_baseline.make_key(rel, snippet, seen)
            msg = (
                f"{rel}:{lineno}: {RULE}: bare '{cite}' is missing its chapter title: "
                f"put the title in the link text ('[{cite} <Title>](…)', CITE-TITLE-IN-LINK-01), "
                f"add '(*<Title>*)' to an unlinked cite, or cite a specific section/article"
            )
            findings.append((key, snippet, msg))
    return findings


def scan_text(rel: str, text: str) -> list[str]:
    return [msg for _k, _s, msg in scan_text_detailed(rel, text)]


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--root", default=".")
    ap.add_argument(
        "--write-baseline",
        action="store_true",
        help="Rewrite the shrink-only CHAPTER-CITE-NAME-01 baseline from a full scan.",
    )
    args = ap.parse_args(argv)
    root = Path(args.root).resolve()

    all_findings: list[tuple[str, str, str]] = []
    for rel in binding_corpus_scope(root):
        path = root / rel
        if path.suffix != ".md" or not path.exists():
            continue
        all_findings.extend(scan_text_detailed(rel, path.read_text(encoding="utf-8")))

    if args.write_baseline:
        entries = [(k, s) for k, s, _m in all_findings]
        audit_baseline.write(root, BASELINE_NAME, RULE, entries)
        print(
            f"Wrote {len(entries)} {RULE} baseline entry(ies) to "
            f"{audit_baseline.BASELINE_DIR / (BASELINE_NAME + '.json')}."
        )
        return 0

    chapter_of = chapter_of_file(root)
    link_findings: list[str] = []
    for rel in binding_corpus_scope(root):
        path = root / rel
        if path.suffix == ".md" and path.exists():
            link_findings.extend(scan_link_numbers(rel, path.read_text(encoding="utf-8"), chapter_of))

    new_findings, stale = audit_baseline.split(root, BASELINE_NAME, all_findings)
    failed = False
    if link_findings:
        failed = True
        print(f"FAIL: {LINK_RULE} — {len(link_findings)} chapter link(s) with a stale chapter number.")
        for msg in link_findings:
            print("  " + msg)
    if new_findings:
        failed = True
        print(f"FAIL: {RULE} — {len(new_findings)} bare Chapter cite(s) missing a title.")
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
        f"PASS: {RULE} — no new bare Chapter cites without a title "
        f"({len(all_findings)} legacy baseline entry(ies) tracked)."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())

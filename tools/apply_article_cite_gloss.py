#!/usr/bin/env python3
"""Add REF-ARTICLES-GLOSS parenthetical titles to bare Chapter Four article cites.

Default mode rewrites files. ``--check`` is the audit form: it reports bare
cites without writing and exits 1 on any finding. ``--check --changed-only``
limits the report to lines added versus HEAD (the form wired into
``make regression`` as ``article-cite-gloss-audit``) so legacy cites do not
block until those lines are edited.

The audit also reports a fifth kind, a cite glossed with the title of a
different Article (``**V-B** (*Resource Allocation, Dependencies, and Ecosystem
Funding*)``, which is Article V's title); default mode puts the label's own
title in its place. The audit reports four kinds of line: a bare cite with no title, a title
repeated right after itself (``(*Title*) (*Title*)``), a cite wrapped in
stray emphasis (``*Article V-B*`` or ``***Article V-B** (*Title*)*``), and a
plural cite (``Articles VI-A and VI-C``) whose named Articles do not each carry
their title in the singular format (REF-ARTICLES-LIST). Default mode fixes all
four. In a plural cite, each named Article is written in bold with its title,
``**Articles VI-A** (*Title*) and **VI-C** (*Title*)``; a span
(``Articles I–V``, ``III-A through III-F``, ``II-A to II-F``) names no single
Article and needs no title.
"""

from __future__ import annotations

import argparse
import pathlib
import re
import sys

from corpus_paths import binding_corpus_scope
from corpus_ref_name_audit import added_line_numbers

ROOT = pathlib.Path(__file__).resolve().parents[1]
PART_FILES = sorted(ROOT.glob("core_04.???_rights_part_*.md"))

HEADING_RE = re.compile(
    r"^#{3,5} Article ([IVXLCDM]+(?:-[A-Z](?:\.\d+)?)?): (.+?)\s*$"
)
LABEL_RE = r"[IVXLCDM]+(?:-[A-Z](?:\.\d+)?)?"
# Skip a bold cite that is already glossed, either directly after it or after
# the closing link: ``[**Article XI**](url) (*Title*)`` must not gain a second gloss.
BOLD_CITE_RE = re.compile(
    rf"\*\*Article ({LABEL_RE})\*\*(?!\s*\(\*)(?!\]\([^)]*\)\s*\(\*)"
)
# Repair links that already carry a gloss inside the link text and repeat it after.
DUP_LINK_GLOSS_RE = re.compile(
    r"(\[[^\]]*\(\*(?P<t>[^*()]+)\*\)\]\([^)]*\))\s*\(\*(?P=t)\*\)"
)
# A gloss repeated right after itself, with only whitespace or closing emphasis
# between the two: ``(*T*) (*T*)``, ``(*T*)* (*T*)``, ``(*T*)** (*T*)**``. The
# second gloss goes, and so does a copy of the closing emphasis that follows it.
DUP_GLOSS_RE = re.compile(
    r"(?P<first>\(\*(?P<t>[^*()]+)\*\))(?P<close>[*_]{0,3})\s*\(\*(?P=t)\*\)"
    r"(?:(?P=close)(?![*_]))?"
)
# A cite the author italicised (``*Article V-B*``) or bold-italicised
# (``***Article V-B***``). Glossing it in place leaves unbalanced emphasis, so
# the whole cite is rewritten as ``**Article V-B** (*Title*)``.
ITALIC_CITE_RE = re.compile(
    rf"(?<![*\w])(\*|\*\*\*)Article ({LABEL_RE})\1(?![*\w])(?!\s*\(\*)"
)
# The malformed shape older passes produced from an italic cite:
# ``***Article V-B** (*Title*)*``.
WRAPPED_GLOSSED_CITE_RE = re.compile(
    rf"\*\*\*Article ({LABEL_RE})\*\* (\(\*[^*()]+\*\))\*(?![*\w])"
)
LINK_CITE_RE = re.compile(
    rf"\[Article ({LABEL_RE})\]\(([^)]+)\)(?!\s*\(\*)"
)
BARE_CITE_RE = re.compile(
    rf"(?<!this )(?<!\[)(?<!\*\*)\bArticle ({LABEL_RE})\b(?!\s*\(\*)"
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root",
        default=".",
        help="Workspace root. Defaults to current directory.",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Audit mode: list bare article cites, write nothing, exit 1 if any.",
    )
    parser.add_argument(
        "--changed-only",
        action="store_true",
        help="With --check: only report lines added versus HEAD.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Report changes without writing files.",
    )
    return parser.parse_args()


def load_titles() -> dict[str, str]:
    titles: dict[str, str] = {}
    for path in PART_FILES:
        for line in path.read_text(encoding="utf-8").splitlines():
            match = HEADING_RE.match(line)
            if match:
                titles[match.group(1)] = match.group(2)
    return titles


def gloss_bold(match: re.Match[str], titles: dict[str, str]) -> str:
    label = match.group(1)
    title = titles.get(label)
    if not title:
        return match.group(0)
    return f"**Article {label}** (*{title}*)"


def gloss_link(match: re.Match[str], titles: dict[str, str]) -> str:
    label, url = match.group(1), match.group(2)
    title = titles.get(label)
    if not title:
        return match.group(0)
    return f"[Article {label}]({url}) (*{title}*)"


def gloss_italic(match: re.Match[str], titles: dict[str, str]) -> str:
    label = match.group(2)
    title = titles.get(label)
    if not title:
        return match.group(0)
    return f"**Article {label}** (*{title}*)"


def dedupe_glosses(line: str) -> str:
    """Drop a gloss that repeats the one right before it."""
    line = DUP_LINK_GLOSS_RE.sub(lambda m: m.group(1), line)
    return DUP_GLOSS_RE.sub(lambda m: m.group("first") + m.group("close"), line)


def repair_wrapped_cite(line: str) -> str:
    """Turn ``***Article X** (*T*)*`` into ``**Article X** (*T*)``."""
    return WRAPPED_GLOSSED_CITE_RE.sub(
        lambda m: f"**Article {m.group(1)}** {m.group(2)}", line
    )


def gloss_bare(match: re.Match[str], titles: dict[str, str]) -> str:
    label = match.group(1)
    title = titles.get(label)
    if not title:
        return match.group(0)
    return f"**Article {label}** (*{title}*)"


# REF-ARTICLES-LIST: a plural cite, ``Articles`` followed by a list of labels.
PLURAL_START_RE = re.compile(r"(?<![\[\w])(?P<lead>\*\*)?Articles\b")
_LABEL_TOKEN_RE = re.compile(rf"(\*\*)?({LABEL_RE})(\*\*)?(?![\w-])")
_STASHED_GLOSS_RE = re.compile(r"\s*\(\*\x00\d+\x00\*\)")
_SPAN_SEP_RE = re.compile(r"(\*\*)?(\s*[–—]\s*|\s+through\s+|\s+to\s+)(\*\*)?")
_LIST_SEP_RE = re.compile(r"(\*\*)?(,\s+and\s+|,\s+or\s+|,\s+|\s+and\s+|\s+or\s+|\s+/\s+)")


def _label_at(text: str, pos: int) -> tuple[str, int, int] | None:
    """Return (label, end, bold-marker count) for a label token at ``pos``."""
    m = _LABEL_TOKEN_RE.match(text, pos)
    if not m:
        return None
    bolds = (1 if m.group(1) else 0) + (1 if m.group(3) else 0)
    return m.group(2), m.end(), bolds


def plural_cites(text: str, titles: dict[str, str]) -> list[tuple[int, int, str]]:
    """Find plural Article cites in ``text`` (glosses already stashed).

    Return (start, end, canonical) for each cite whose named Articles do not
    all carry a title. A cite is left alone when its bold markers do not
    balance, when a label is unknown, or when it names only spans.
    """
    out: list[tuple[int, int, str]] = []
    for start_m in PLURAL_START_RE.finditer(text):
        # Inside an open bold run (a run-in label such as ``**What Articles I-B
        # and V-B require**``) the cite is part of a heading; leave it.
        if text.count("**", 0, start_m.start()) % 2:
            continue
        pos = start_m.end()
        ws = re.match(r"\s+", text[pos:])
        if not ws:
            continue
        pos += ws.end()
        bolds = 1 if start_m.group("lead") else 0
        entries: list[dict] = []
        seps: list[str] = []
        while True:
            first = _label_at(text, pos)
            if not first:
                break
            label, pos, b = first
            bolds += b
            entry: dict = {"labels": [label], "span": None, "gloss": None}
            span = _SPAN_SEP_RE.match(text, pos)
            if span:
                second = _label_at(text, span.end())
                if second:
                    entry["labels"].append(second[0])
                    entry["span"] = span.group(2)
                    bolds += (1 if span.group(1) else 0) + (1 if span.group(3) else 0) + second[2]
                    pos = second[1]
            g = _STASHED_GLOSS_RE.match(text, pos)
            if g:
                entry["gloss"] = g.group(0).strip()
                pos = g.end()
            entries.append(entry)
            sep = _LIST_SEP_RE.match(text, pos)
            if not sep or not _label_at(text, sep.end()):
                break
            # A list separator is only part of the cite when another label follows it.
            bolds += 1 if sep.group(1) else 0
            seps.append(sep.group(2))
            pos = sep.end()
        if not entries:
            continue
        end = pos
        if bolds % 2 and text.startswith("**", end):
            bolds += 1
            end += 2
        if bolds % 2:
            continue
        singles = [e for e in entries if e["span"] is None]
        if not singles or all(e["gloss"] for e in singles):
            continue
        if any(lab not in titles for e in entries for lab in e["labels"]):
            continue
        parts: list[str] = []
        for i, e in enumerate(entries):
            head = "Articles " if i == 0 else ""
            if e["span"] is not None:
                parts.append(f"**{head}{e['labels'][0]}{e['span']}{e['labels'][1]}**")
            else:
                gloss = e["gloss"] or f"(*{titles[e['labels'][0]]}*)"
                parts.append(f"**{head}{e['labels'][0]}** {gloss}")
            if i < len(seps):
                parts.append(seps[i])
        out.append((start_m.start(), end, "".join(parts)))
    return out


def gloss_plural(text: str, titles: dict[str, str]) -> str:
    for start, end, canonical in reversed(plural_cites(text, titles)):
        text = text[:start] + canonical + text[end:]
    return text


# A glossed cite: ``**Article X** (*T*)``, ``**Articles X** (*T*)``, a list
# continuation ``**X** (*T*)``, or ``[Article X](url) (*T*)``.
GLOSSED_CITE_RE = re.compile(
    rf"(?P<cite>\*\*(?:Articles? )?(?P<a>{LABEL_RE})\*\*"
    rf"|\[(?:\*\*)?Articles? (?P<b>{LABEL_RE})(?:\*\*)?\]\([^)]*\))"
    r"(?P<sp>\s*)\(\*(?P<t>[^*()]+)\*\)"
)


def fix_wrong_titles(line: str, titles: dict[str, str]) -> str:
    """Replace a gloss that is another Article's title with the label's own.

    Only a gloss that is exactly some Article's title counts, so a descriptive
    parenthetical such as ``(*Public-health requirements*)`` is left alone.
    """
    known = set(titles.values())

    def repl(m: re.Match[str]) -> str:
        label = m.group("a") or m.group("b")
        own = titles.get(label)
        t = m.group("t")
        if own is None or t == own or t not in known:
            return m.group(0)
        return f"{m.group('cite')}{m.group('sp')}(*{own}*)"

    return GLOSSED_CITE_RE.sub(repl, line)


GENERATED_LABEL_ROW_RE = re.compile(r"^\|\s*(?:CS|CI|CJS|CF)-\d+[A-Za-z]?(?:\.\d+)*:")
GLOSS_SPAN_RE = re.compile(r"\(\*.*?\*\)")
# A Mermaid diagram is not prose: its node labels are drawn as raw text, so a
# gloss there shows literal asterisks. Lines inside a ```mermaid fence are
# neither glossed nor reported; the box already names the Article and its title.
MERMAID_OPEN_RE = re.compile(r"^\s*```+\s*mermaid\b")
FENCE_RE = re.compile(r"^\s*```")


def mermaid_line_flags(lines: list[str]) -> list[bool]:
    """Return one flag per line: True for a line inside a ```mermaid fence."""
    flags: list[bool] = []
    inside = False
    for line in lines:
        if inside:
            flags.append(True)
            if FENCE_RE.match(line):
                inside = False
            continue
        if MERMAID_OPEN_RE.match(line):
            inside = True
            flags.append(True)
            continue
        flags.append(False)
    return flags


def gloss_line(line: str, titles: dict[str, str]) -> str:
    """Gloss bare Article cites in ``line``, skipping text inside ``(*...*)``.

    An existing gloss can legitimately mention an Article (for example the
    CI-4.240 name ``... Article VII-E (...) interface``); rewriting inside it
    would corrupt the gloss, and a name inserted by another tool would be
    re-flagged here forever. Glosses are swapped for ``(*\x00N\x00*)``
    placeholders so a cite followed by a gloss still reads as glossed.
    """
    if GENERATED_LABEL_ROW_RE.match(line):
        return line  # generated index rows carry a section title, not a cite
    line = fix_wrong_titles(repair_wrapped_cite(dedupe_glosses(line)), titles)
    saved: list[str] = []

    def stash(match: re.Match[str]) -> str:
        saved.append(match.group(0))
        return f"(*\x00{len(saved) - 1}\x00*)"

    text = GLOSS_SPAN_RE.sub(stash, line)
    text = gloss_plural(text, titles)
    text = ITALIC_CITE_RE.sub(lambda m: gloss_italic(m, titles), text)
    text = BOLD_CITE_RE.sub(lambda m: gloss_bold(m, titles), text)
    text = LINK_CITE_RE.sub(lambda m: gloss_link(m, titles), text)
    text = BARE_CITE_RE.sub(lambda m: gloss_bare(m, titles), text)
    return re.sub(r"\(\*\x00(\d+)\x00\*\)", lambda m: saved[int(m.group(1))], text)


def process_file(path: pathlib.Path, titles: dict[str, str], dry_run: bool) -> int:
    lines = path.read_text(encoding="utf-8").splitlines()
    changed = 0
    out: list[str] = []
    for line, in_mermaid in zip(lines, mermaid_line_flags(lines)):
        if in_mermaid or HEADING_RE.match(line):
            out.append(line)
            continue
        new_line = gloss_line(line, titles)
        if new_line != line:
            changed += 1
        out.append(new_line)
    if changed and not dry_run:
        path.write_text("\n".join(out) + "\n", encoding="utf-8")
    return changed


def check_file(
    path: pathlib.Path,
    titles: dict[str, str],
    only_lines: set[int] | None,
) -> list[tuple[int, str, str]]:
    """Return (line number, line, kind) for each line the fixer would change.

    ``kind`` is ``repeated`` (a title repeated right after itself),
    ``wrapped`` (a glossed cite inside stray emphasis), ``plural`` (a plural
    cite whose named Articles lack titles), or ``bare``.
    """
    findings: list[tuple[int, str, str]] = []
    lines = path.read_text(encoding="utf-8").splitlines()
    for number, (line, in_mermaid) in enumerate(zip(lines, mermaid_line_flags(lines)), 1):
        if only_lines is not None and number not in only_lines:
            continue
        if in_mermaid or HEADING_RE.match(line):
            continue
        new_line = gloss_line(line, titles)
        if new_line == line:
            continue
        if dedupe_glosses(line) != line:
            kind = "repeated"
        elif repair_wrapped_cite(line) != line:
            kind = "wrapped"
        elif fix_wrong_titles(line, titles) != line:
            kind = "mismatch"
        elif _has_plural_finding(line, titles):
            kind = "plural"
        else:
            kind = "bare"
        findings.append((number, line, kind))
    return findings


def _has_plural_finding(line: str, titles: dict[str, str]) -> bool:
    if GENERATED_LABEL_ROW_RE.match(line):
        return False
    return bool(plural_cites(GLOSS_SPAN_RE.sub("(*\x000\x00*)", line), titles))


FINDING_TEXT = {
    "mismatch": "cite glossed with another Article's title; use the label's own title",
    "plural": "plural Article cite; write each named Article as **Articles X** (*title*) and **Y** (*title*) (REF-ARTICLES-LIST)",
    "bare": "bare Article cite; add (*title*)",
    "repeated": "title repeated after its cite; keep one (*title*)",
    "wrapped": "cite wrapped in stray emphasis; write **Article X** (*title*)",
}


def run_check(root: pathlib.Path, titles: dict[str, str], changed_only: bool) -> int:
    scope = [p for p in binding_corpus_scope(root) if (root / p).is_file()]
    changed: dict[str, set[int]] | None = None
    if changed_only:
        changed = added_line_numbers(root, set(scope))
        scope = [p for p in scope if p in changed]
    total = 0
    for rel_path in scope:
        only = changed.get(rel_path) if changed is not None else None
        for number, _line, kind in check_file(root / rel_path, titles, only):
            print(f"  {rel_path}:{number}: REF-ARTICLES-GLOSS: {FINDING_TEXT[kind]} "
                  "(run tools/apply_article_cite_gloss.py to fix)")
            total += 1
    mode = "changed-only" if changed_only else "full"
    if total:
        print(f"FAIL: REF-ARTICLES-GLOSS ({mode}) — {total} line(s) with bare, repeated, wrapped, mismatched, or plural Article glosses.")
        return 1
    print(f"PASS: REF-ARTICLES-GLOSS ({mode}) — Article cites carry their titles once.")
    return 0


def main() -> int:
    args = parse_args()
    root = pathlib.Path(args.root).resolve()
    titles = load_titles()
    if args.check:
        return run_check(root, titles, args.changed_only)
    scope = binding_corpus_scope(root)
    total = 0
    for rel_path in scope:
        path = root / rel_path
        if not path.is_file():
            continue
        n = process_file(path, titles, args.dry_run)
        if n:
            print(f"{rel_path}: {n} lines updated")
            total += n
    print(f"total: {total} lines")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

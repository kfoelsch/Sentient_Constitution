#!/usr/bin/env python3
"""Flag lists of Articles that are not in Article order.

A run of sibling list items (same indent, same list) whose items each open with
an Article or subarticle cite must run in Article order: by the Article's roman
numeral, then by subarticle letter, with the whole Article before its
subarticles (``Article XVI`` before ``Article XVI-A``).

    - **Article XII-B** (*Non-Imposition and Consent in Association*);
    - **Article III-D** (*Safe Working Conditions*); and      <- out of order
    - **Article VI-C** (*Nondiscrimination*).

An item that does not open with an Article cite ends the run, so mixed lists
are checked only within each unbroken run of Article items. Items keep their
nested children when reordered.

Exception: where the order itself carries meaning (a priority or precedence
order, a sequence of steps, a cascade), put the marker
``<!-- article-order: REASON -->`` on its own line just before the run's first
item. The reason is required.

Out of scope: Articles cited inline in a sentence ("Articles X-B, VI-C, and
IX-A"); fenced code; Trace ``<details>`` blocks are in scope.

``--fix`` reorders flagged runs in place and rebuilds the ``;`` / ``; and`` /
``; or`` / ``.`` separators on single-line items. It leaves a run alone when an
item runs on into the next one (an item ending in "and", "in", "through", and so
on); reword those by hand.

Rule ID: ARTICLE-LIST-ORDER-01 (blocking; part of ``make regression``;
``--advisory`` reports without failing).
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
RULE = "ARTICLE-LIST-ORDER-01"

ITEM_RE = re.compile(r"^(?P<indent>\s*)(?P<bullet>[-*+]|\d+[.)])\s+(?P<text>.*)$")
LEAD_RE = re.compile(r"^[\[*_\s]*Article\s+(?P<num>[IVXLC]+)(?:-(?P<sub>[A-Z]))?\b(?!-)")
MARKER_RE = re.compile(r"^\s*<!--\s*article-order:\s*(?P<reason>\S.*?)\s*-->\s*$")
FENCE_RE = re.compile(r"^\s*(```|~~~)")
ROMAN = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100}
CONNECTIVE_RE = re.compile(r"[^;,\s]\s+(?:and|or|in|through|with|of|to|for|by|under|from)$")
SEP_RE = re.compile(r"(?P<sep>;\s+and|;\s+or|,\s+and|,\s+or|;|,|\.)\s*$")


def roman(value: str) -> int:
    total = 0
    for idx, char in enumerate(value):
        num = ROMAN[char]
        nxt = ROMAN[value[idx + 1]] if idx + 1 < len(value) else 0
        total += -num if nxt > num else num
    return total


def article_key(text: str):
    match = LEAD_RE.match(text)
    if not match:
        return None
    return (roman(match.group("num")), match.group("sub") or "")


@dataclass
class Item:
    start: int  # 0-based line index of the item line
    end: int  # exclusive
    key: tuple


@dataclass(frozen=True)
class Finding:
    file: str
    line: int
    order: str

    def format(self) -> str:
        return f"{self.file}:{self.line}: {RULE}: Articles listed out of order: {self.order}"


def indent_of(line: str) -> int:
    return len(line) - len(line.lstrip(" "))


def find_runs(lines: list[str]) -> list[list[Item]]:
    """Return every run of two or more sibling items that each open with an Article cite."""
    runs: list[list[Item]] = []
    in_fence = False
    open_runs: dict[int, list[Item]] = {}

    def close(min_indent: int) -> None:
        for ind in sorted(list(open_runs)):
            if ind >= min_indent:
                run = open_runs.pop(ind)
                if len(run) > 1:
                    runs.append(run)

    for idx, line in enumerate(lines):
        if FENCE_RE.match(line):
            in_fence = not in_fence
            close(0)
            continue
        if in_fence:
            continue
        match = ITEM_RE.match(line)
        if match:
            ind = len(match.group("indent"))
            close(ind + 1)
            key = article_key(match.group("text"))
            if key is None:
                close(ind)
            else:
                open_runs.setdefault(ind, []).append(Item(idx, idx + 1, key))
            continue
        if not line.strip():
            continue
        # a paragraph (indented or not) ends every run at its indent or deeper
        close(indent_of(line))
    close(0)
    for run in runs:
        for pos, item in enumerate(run):
            if pos + 1 < len(run):
                item.end = run[pos + 1].start
            else:
                item.end = item_end(lines, item.start)
            while item.end - 1 > item.start and not lines[item.end - 1].strip():
                item.end -= 1
    return runs


def item_end(lines: list[str], start: int) -> int:
    ind = indent_of(lines[start])
    idx = start + 1
    last = start + 1
    while idx < len(lines):
        line = lines[idx]
        if not line.strip():
            idx += 1
            continue
        if indent_of(line) > ind and not FENCE_RE.match(line[: ind + 1]):
            idx += 1
            last = idx
            continue
        break
    return last


def has_marker(lines: list[str], start: int) -> bool:
    idx = start - 1
    while idx >= 0 and not lines[idx].strip():
        idx -= 1
    return idx >= 0 and MARKER_RE.match(lines[idx]) is not None


def label(lines: list[str], item: Item) -> str:
    match = LEAD_RE.match(ITEM_RE.match(lines[item.start]).group("text"))
    return f"{match.group('num')}" + (f"-{match.group('sub')}" if match.group("sub") else "")


def scan_text(rel_path: str, text: str) -> list[Finding]:
    lines = text.splitlines()
    findings = []
    for run in find_runs(lines):
        keys = [item.key for item in run]
        if keys == sorted(keys) or has_marker(lines, run[0].start):
            continue
        findings.append(Finding(rel_path, run[0].start + 1, ", ".join(label(lines, i) for i in run)))
    return findings


def _split_sep(line: str) -> tuple[str, str]:
    match = SEP_RE.search(line)
    if not match:
        return line.rstrip(), ""
    return line[: match.start()].rstrip(), re.sub(r"\s+", " ", match.group("sep"))


def reorder(lines: list[str], run: list[Item]) -> list[str]:
    blocks = [lines[item.start:item.end] for item in run]
    gaps = []  # blank lines between items stay where they were
    for pos in range(len(run) - 1):
        gaps.append(lines[run[pos].end:run[pos + 1].start])
    order = sorted(range(len(run)), key=lambda i: run[i].key)
    new_blocks = [list(blocks[i]) for i in order]
    single = all(len(b) == 1 for b in blocks)
    if single:
        seps = [_split_sep(b[0])[1] for b in blocks]
        if len(seps) > 1 and all(s.startswith((";", ",")) for s in seps[:-1]):
            bodies = [_split_sep(b[0])[0] for b in new_blocks]
            new_seps = [seps[0].split(" ")[0]] * (len(bodies) - 1) + [seps[-1]]
            if " " in seps[-2]:
                new_seps[-2] = seps[-2]
            new_blocks = [[body + sep] for body, sep in zip(bodies, new_seps)]
    out = []
    for pos, block in enumerate(new_blocks):
        out.extend(block)
        if pos < len(gaps):
            out.extend(gaps[pos])
    return out


def fix_text(text: str) -> tuple[str, int]:
    lines = text.splitlines()
    trailing = "\n" if text.endswith("\n") else ""
    fixed = 0
    for run in sorted(find_runs(lines), key=lambda r: r[0].start, reverse=True):
        keys = [item.key for item in run]
        if keys == sorted(keys) or has_marker(lines, run[0].start):
            continue
        if any(CONNECTIVE_RE.search(lines[item.start].rstrip()) for item in run):
            continue  # an item runs on into the next one: reword by hand
        lines[run[0].start:run[-1].end] = reorder(lines, run)
        fixed += 1
    return "\n".join(lines) + trailing, fixed


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--advisory", action="store_true", help="Report findings but exit 0.")
    parser.add_argument("--fix", action="store_true", help="Reorder flagged runs in place.")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    root = args.root.resolve()
    scope = binding_corpus_scope(root, include_support_docs=False)
    if args.fix:
        total = 0
        for rel_path in scope:
            path = root / rel_path
            if not path.is_file():
                continue
            text = path.read_text(encoding="utf-8")
            new, count = fix_text(text)
            if count:
                path.write_text(new, encoding="utf-8")
                print(f"  {rel_path}: reordered {count} list(s)")
                total += count
        print(f"{RULE}: reordered {total} list(s).")
    findings = []
    for rel_path in scope:
        path = root / rel_path
        if path.is_file():
            findings.extend(scan_text(rel_path, path.read_text(encoding="utf-8")))
    if not findings:
        print(f"PASS: {RULE} — every list of Articles is in Article order.")
        return 0
    status = "ADVISORY" if args.advisory else "FAIL"
    print(f"{status}: {RULE} — {len(findings)} list(s) of Articles out of order.")
    for finding in findings:
        print(f"  {finding.format()}")
    return 0 if args.advisory else 1


if __name__ == "__main__":
    sys.exit(main())

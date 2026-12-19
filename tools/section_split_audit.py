#!/usr/bin/env python3
"""Flag numbered sections that hold several major groups but no numbered subsections (SECTION-SPLIT-01).

A numbered section (``### N. Title``) with no ``####`` subsections should not
carry two or more **major groups**. A major group is either:

* a bold label standing alone as a paragraph (``**Who sits:**``); or
* a top-level list item that is only a bold label ending in a colon
  (``- **What the office publishes:**``), with its content nested under it.

Such a section reads as several topics under one number. Split it into
numbered subsections (``#### N.1 Title``), one per group, each opening with a
lead-in sentence (MD-SECTION-LEAD-01). Section 1 (*Purpose, Role, and Scope*)
is exempt: its Scope and Out of scope lists are grouped by design.

Scope: every ``core_*`` and ``subcore_*`` file. Findings that existed when the
rule began are kept in the shrink-only baseline
``tools/architecture/baselines/section_split.json`` (AUDIT-SCOPE-01).
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import audit_baseline

ROOT = Path(__file__).resolve().parents[1]
RULE = "SECTION-SPLIT-01"
BASELINE = "section_split"
MIN_GROUPS = 2

SECTION_RE = re.compile(r"^###\s+(?:<a [^>]*></a>\s*)?(\d+)\.\s+(.*?)\s*$")
SUBSECTION_RE = re.compile(r"^####\s")
HIGHER_RE = re.compile(r"^#{1,3}\s")
FENCE_RE = re.compile(r"^(```|~~~)")
STANDALONE_LABEL_RE = re.compile(r"^\*\*([^*]+?):\*\*\s*$")
GROUP_ITEM_RE = re.compile(r"^- \*\*([^*]+?):\*\*\s*$")
EXEMPT_TITLE_RE = re.compile(r"^Purpose, Role, and Scope\b")


def corpus_files(root: Path) -> list[Path]:
    return sorted(
        p for pat in ("core_*.md", "subcore_*.md") for p in root.glob(pat)
        if p.is_file() and not re.search(r" \d+\.md$", p.name)
    )


def sections(text: str):
    """Yield (line, number, title, body lines as (line number, text)) for each ### N. section."""
    current = None
    depth = 0
    in_fence = False
    for n, raw in enumerate(text.splitlines(), start=1):
        line = raw.rstrip()
        stripped = line.strip()
        if FENCE_RE.match(stripped):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if stripped.startswith("<details"):
            depth += 1
            continue
        if stripped.startswith("</details"):
            depth = max(0, depth - 1)
            continue
        if depth:
            continue
        m = SECTION_RE.match(line)
        if m:
            if current:
                yield current
            current = [n, m.group(1), m.group(2), []]
            continue
        if HIGHER_RE.match(line):
            if current:
                yield current
            current = None
            continue
        if current is not None:
            current[3].append((n, line))
    if current:
        yield current


def check_text(rel: str, text: str) -> list[tuple[str, str, str]]:
    """Return (rel, stable signature, message) for each section that should be split."""
    out = []
    for line, number, title, body in sections(text):
        if EXEMPT_TITLE_RE.match(title):
            continue
        if any(SUBSECTION_RE.match(l) for _n, l in body):
            continue
        groups = []
        for _n, l in body:
            m = STANDALONE_LABEL_RE.match(l.strip()) if not l.startswith((" ", "-", ">")) else None
            m = m or GROUP_ITEM_RE.match(l)
            if m:
                groups.append(m.group(1).strip())
        if len(groups) >= MIN_GROUPS:
            labels = ", ".join(f"'{g}'" for g in groups[:6]) + (" ..." if len(groups) > 6 else "")
            signature = f"§{number} {title}: {len(groups)} groups"
            out.append((rel, signature,
                        f"{rel}:{line}: {RULE}: §{number} {title} has {len(groups)} major groups "
                        f"({labels}) and no numbered subsections; split it into §{number}.1, §{number}.2, ..."))
    return out


def collect(root: Path) -> list[tuple[str, str, str]]:
    messages = []
    for path in corpus_files(root):
        rel = path.relative_to(root).as_posix()
        messages += check_text(rel, path.read_text(encoding="utf-8"))
    return messages


def audit(root: Path, *, shrink: bool = False) -> list[str]:
    return audit_baseline.check_messages(root, BASELINE, collect(root), rule=RULE, shrink=shrink)


def write_initial_baseline(root: Path) -> None:
    """Record today's findings once, when the rule starts (never used to absorb new ones)."""
    from collections import Counter
    seen: Counter = Counter()
    entries = [(audit_baseline.make_key(rel, sig, seen), sig) for rel, sig, _m in collect(root)]
    audit_baseline.write(root, BASELINE, RULE, entries)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--write-baseline", action="store_true", help="rewrite the baseline (shrink only)")
    parser.add_argument("--list", action="store_true", help="list every candidate, baselined or not")
    args = parser.parse_args()
    root = args.root.resolve()
    if args.list:
        for path in corpus_files(root):
            for _rel, _sig, message in check_text(path.relative_to(root).as_posix(), path.read_text(encoding="utf-8")):
                print(message)
        return 0
    findings = audit(root, shrink=args.write_baseline)
    if findings:
        print(f"FAIL: {RULE} — {len(findings)} finding(s):")
        for f in findings:
            print(f"  {f}")
        return 1
    known = len(audit_baseline.load(root, BASELINE))
    print(f"PASS: {RULE} — no new section with several major groups and no subsections "
          f"({known} older section(s) in the shrink-only baseline).")
    return 0


if __name__ == "__main__":
    sys.exit(main())

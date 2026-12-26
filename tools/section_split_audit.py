#!/usr/bin/env python3
"""Flag numbered sections and subsections that hold several major groups and are not split (SECTION-SPLIT-01).

A numbered section (``### N. Title``) with no ``####`` subsections should not
carry two or more **major groups**. A major group is:

* a bold label standing alone as a paragraph (``**Who sits:**``);
* a top-level list item that is only a bold label ending in a colon
  (``- **What the office publishes:**``), with its content nested under it; or
* a paragraph that opens with a bold label (``**Gift register:** Each covered
  body keeps ...``). ``**Grounded in:**`` and the footer navigation lines are
  not groups.

Such a section reads as several topics under one number. Split it into
numbered subsections (``#### N.1 Title``), one per group, each opening with a
lead-in sentence (MD-SECTION-LEAD-01). Section 1 (*Purpose, Role, and Scope*)
is exempt: its Scope and Out of scope lists are grouped by design.

A numbered subsection (``#### N.M Title``) with no ``#####`` headings is held
to the same rule once it has three or more groups and at least 200 words, so a
short one stays whole. Split it into ``##### N.M.1 Title``, and so on.

``--list --focus <file>`` lists every candidate in one file, including those in
the baseline. The consistency check of a file starts there
(CONSISTENCY-CHECK-01), because a baselined section passes silently.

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
SUB_MIN_GROUPS = 3
SUB_MIN_WORDS = 200

SECTION_RE = re.compile(r"^###\s+(?:<a [^>]*></a>\s*)?(\d+)\.\s+(.*?)\s*$")
SUBSECTION_RE = re.compile(r"^####\s")
NUMBERED_SUBSECTION_RE = re.compile(r"^####\s+(?:<a [^>]*></a>\s*)?(\d+\.\d+)\.?\s+(.*?)\s*$")
MINOR_HEADING_RE = re.compile(r"^#####+\s")
HIGHER_RE = re.compile(r"^#{1,3}\s")
FENCE_RE = re.compile(r"^(```|~~~)")
STANDALONE_LABEL_RE = re.compile(r"^\*\*([^*]+?):\*\*\s*$")
GROUP_ITEM_RE = re.compile(r"^- \*\*([^*]+?):\*\*\s*$")
RUN_IN_LABEL_RE = re.compile(r"^\*\*(?!Previous file|Next file|Grounded in)([^*]+?):\*\*\s+\S")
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


def group_labels(body) -> tuple[list[str], int]:
    """Return the labels of the major groups in these lines, and how many are run-in paragraphs."""
    labels, run_in = [], 0
    for _n, l in body:
        m = STANDALONE_LABEL_RE.match(l) or GROUP_ITEM_RE.match(l)
        if m is None:
            m = RUN_IN_LABEL_RE.match(l)
            run_in += m is not None
        if m:
            labels.append(m.group(1).strip())
    return labels, run_in


def subsections(body):
    """Yield (line, number, title, body lines) for each #### N.M subsection of a section."""
    starts = [i for i, (_n, l) in enumerate(body) if SUBSECTION_RE.match(l)]
    for i, end in zip(starts, starts[1:] + [len(body)]):
        m = NUMBERED_SUBSECTION_RE.match(body[i][1])
        if m:
            yield body[i][0], m.group(1), m.group(2), body[i + 1:end]


def describe(rel: str, line: int, number: str, title: str, labels: list[str], run_in: int) -> tuple[str, str, str]:
    shown = ", ".join(f"'{g}'" for g in labels[:6]) + (" ..." if len(labels) > 6 else "")
    # Run-in groups are named in the signature so that older entries keep their keys.
    signature = f"§{number} {title}: {len(labels)} groups" + (f", {run_in} run-in" if run_in else "")
    return (rel, signature,
            f"{rel}:{line}: {RULE}: §{number} {title} has {len(labels)} major groups "
            f"({shown}) and no numbered subsections; split it into §{number}.1, §{number}.2, ...")


def check_text(rel: str, text: str) -> list[tuple[str, str, str]]:
    """Return (rel, stable signature, message) for each section that should be split."""
    out = []
    for line, number, title, body in sections(text):
        if EXEMPT_TITLE_RE.match(title):
            continue
        if any(SUBSECTION_RE.match(l) for _n, l in body):
            for sub_line, sub_number, sub_title, sub_body in subsections(body):
                if any(MINOR_HEADING_RE.match(l) for _n, l in sub_body):
                    continue
                labels, run_in = group_labels(sub_body)
                words = sum(len(l.split()) for _n, l in sub_body)
                if len(labels) >= SUB_MIN_GROUPS and words >= SUB_MIN_WORDS:
                    out.append(describe(rel, sub_line, sub_number, sub_title, labels, run_in))
            continue
        labels, run_in = group_labels(body)
        if len(labels) >= MIN_GROUPS:
            out.append(describe(rel, line, number, title, labels, run_in))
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
    parser.add_argument("--focus", metavar="FILE", help="with --list, only this file")
    args = parser.parse_args()
    if args.focus and not args.list:
        parser.error("--focus needs --list")
    root = args.root.resolve()
    if args.list:
        paths = corpus_files(root)
        if args.focus:
            paths = [p for p in paths if p.name == Path(args.focus).name]
            if not paths:
                parser.error(f"{args.focus} is not a core or subcore file")
        count = 0
        for path in paths:
            for _rel, _sig, message in check_text(path.relative_to(root).as_posix(), path.read_text(encoding="utf-8")):
                print(message)
                count += 1
        print(f"{RULE}: {count} section(s) or subsection(s) to split in {args.focus or 'the core and subcore'}.")
        return 0
    findings = audit(root, shrink=args.write_baseline)
    if findings:
        print(f"FAIL: {RULE} — {len(findings)} finding(s):")
        for f in findings:
            print(f"  {f}")
        return 1
    known = len(audit_baseline.load(root, BASELINE))
    print(f"PASS: {RULE} — no new section or subsection with several major groups left unsplit "
          f"({known} older section(s) in the shrink-only baseline).")
    return 0


if __name__ == "__main__":
    sys.exit(main())

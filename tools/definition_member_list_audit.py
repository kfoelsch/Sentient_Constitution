#!/usr/bin/env python3
"""Ensure definition cluster/topic-group member lists are categorized when long.

A ``**Topic group members.**`` or ``**Cluster members.**`` bullet list with
more than ``MAX_ITEMS`` (6) top-level sibling bullets is hard to scan and must
be organized into categories with nested sub-bullets. Likewise, no single
category inside a member list may hold more than ``MAX_ITEMS`` direct
sub-bullets.

Scans every file in ``binding_corpus_scope(root)`` (AUDIT-SCOPE-01).

Rule ID: DEF-MEMBER-LIST-01 (blocking; part of ``make regression``).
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
RULE = "DEF-MEMBER-LIST-01"
MAX_ITEMS = 6

MEMBER_INTRO_RE = re.compile(r"^\*\*(?:Topic group|Cluster) members\.\*\*")
FENCE_RE = re.compile(r"^(```|~~~)")
TOP_BULLET_RE = re.compile(r"^-\s+\S")
SUB_BULLET_RE = re.compile(r"^  -\s+\S")
DEEPER_OR_CONT_RE = re.compile(r"^  \s*\S")


@dataclass(frozen=True)
class Finding:
    file: str
    line: int
    message: str


def scan_text(rel_path: str, text: str) -> list[Finding]:
    lines = text.splitlines()
    findings: list[Finding] = []
    in_fence = False
    i = 0
    n = len(lines)

    while i < n:
        stripped = lines[i].strip()
        if FENCE_RE.match(stripped):
            in_fence = not in_fence
            i += 1
            continue
        if in_fence or not MEMBER_INTRO_RE.match(stripped):
            i += 1
            continue

        intro_line = i + 1
        j = i + 1
        while j < n and not lines[j].strip():
            j += 1

        top_count = 0
        current_cat_line = 0
        current_cat_label = ""
        current_sub_count = 0

        def flush_category() -> None:
            if current_sub_count > MAX_ITEMS:
                findings.append(
                    Finding(
                        rel_path,
                        current_cat_line,
                        f"category {current_cat_label!r} has {current_sub_count} direct sub-bullets (max {MAX_ITEMS}); split into smaller categories",
                    )
                )

        while j < n:
            raw = lines[j]
            if TOP_BULLET_RE.match(raw):
                flush_category()
                top_count += 1
                current_cat_line = j + 1
                current_cat_label = raw[2:].strip()[:60]
                current_sub_count = 0
                j += 1
            elif SUB_BULLET_RE.match(raw):
                current_sub_count += 1
                j += 1
            elif raw.strip() == "":
                # Stop at blank line unless the list continues with another bullet immediately?
                # Member lists are contiguous blocks without blank lines between items.
                break
            elif DEEPER_OR_CONT_RE.match(raw):
                j += 1
            else:
                break

        flush_category()
        if top_count > MAX_ITEMS:
            findings.append(
                Finding(
                    rel_path,
                    intro_line,
                    f"member list has {top_count} top-level bullets (max {MAX_ITEMS}); group into categories with sub-bullets",
                )
            )
        i = max(j, i + 1)

    return findings


def scan_file(root: Path, rel_path: str) -> list[Finding]:
    path = root / rel_path
    if not path.is_file():
        return []
    return scan_text(rel_path, path.read_text(encoding="utf-8"))


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=ROOT)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    root = args.root.resolve()
    scope = binding_corpus_scope(root)
    findings = [f for rel in scope for f in scan_file(root, rel)]
    if not findings:
        print(
            f"PASS: {RULE} — all definition member lists across {len(scope)} corpus files "
            f"have at most {MAX_ITEMS} top-level items and at most {MAX_ITEMS} sub-items per category."
        )
        return 0
    print(f"FAIL: {RULE} — {len(findings)} long definition member list finding(s).")
    for f in findings:
        print(f"  {f.file}:{f.line}: {RULE}: {f.message}")
    return 1


if __name__ == "__main__":
    sys.exit(main())

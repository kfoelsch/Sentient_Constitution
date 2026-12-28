#!/usr/bin/env python3
"""Check the standard first section of chapter leads and subcores.

CHAPTER-S1-PURPOSE-01 requires the exact heading followed by visible
Purpose, Role and Chapter scope (Subcore scope for subcores) in order.
The Preamble is not a numbered chapter.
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
from chapter_s2_why_audit import subcore_continuation_files  # noqa: E402
from corpus_paths import binding_corpus_scope, is_numbered_subcore  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
RULE = "CHAPTER-S1-PURPOSE-01"
HEADING = "### 1. Purpose, Role, and Scope"
BASELINE = "chapter_s1_purpose"

EXEMPT = {"core_00.000_preamble.md"}
LEAD_RE = re.compile(r"^core_\d\d\.000_.+\.md$")
TOP_RE = re.compile(r"^###\s+(\d+)\.\s+(.+?)\s*$")
FENCE_RE = re.compile(r"^(`{3,}|~{3,})")
ANCHOR_PREFIX_RE = re.compile(r"^(?:<a id=\"[^\"]*\"></a>)+")


@dataclass(frozen=True)
class Finding:
    file: str
    line: int
    message: str


def in_scope(rel_path: str, continuations: set[str] | None = None) -> bool:
    name = Path(rel_path).name
    if name in EXEMPT or (continuations and (name in continuations or rel_path in continuations)):
        return False
    return (name == rel_path and bool(LEAD_RE.match(name))) or is_numbered_subcore(rel_path)


def scan_text(rel_path: str, text: str) -> list[Finding]:
    scope_label = "Subcore scope" if is_numbered_subcore(rel_path) else "Chapter scope"
    labels = ("**Purpose:**", "**Role:**", f"**{scope_label}:**")
    lines = text.splitlines()
    start = None
    positions: dict[str, int] = {}
    fence = None
    depth = 0
    for i, line in enumerate(lines):
        stripped = line.strip()
        if fence:
            if stripped.startswith(fence) and not stripped.strip(fence[0]):
                fence = None
            continue
        marker = FENCE_RE.match(stripped)
        if marker:
            fence = marker.group()
            continue
        if depth or stripped.startswith("<details"):
            depth += stripped.count("<details") - stripped.count("</details>")
            continue
        m = TOP_RE.match(line)
        if m:
            if start is not None:
                break
            if m.group(1) != "1":
                return [Finding(rel_path, i + 1, f"first numbered section is not §1: '{stripped}'")]
            start = i
        elif start is not None:
            body = ANCHOR_PREFIX_RE.sub("", stripped).lstrip()
            for label in labels:
                if body.startswith(label):
                    positions.setdefault(label, i)
    if start is None:
        return [Finding(rel_path, 1, "no `### 1.` section")]
    findings: list[Finding] = []
    if lines[start].rstrip() != HEADING:
        findings.append(
            Finding(rel_path, start + 1, f"§1 heading is not `{HEADING}`: '{lines[start].strip()}'")
        )
    for label in labels:
        if label not in positions:
            findings.append(Finding(rel_path, start + 1, f"§1 has no `{label}` lead-in"))
    if len(positions) == len(labels) and tuple(positions) != labels:
        findings.append(
            Finding(rel_path, start + 1, f"§1 lead-ins are not in the order Purpose, Role, {scope_label}")
        )
    return findings


def scan_file(root: Path, rel_path: str, continuations: set[str] | None = None) -> list[Finding]:
    path = root / rel_path
    if not path.is_file():
        return []
    text = path.read_text(encoding="utf-8")
    return scan_text(rel_path, text) if in_scope(rel_path, continuations) else []


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--write-baseline", action="store_true", help="Remove resolved legacy findings")
    parser.add_argument("--ignore-baseline", action="store_true", help="Report every finding, ignoring the baseline")
    return parser.parse_args()


def _is_heading_finding(finding: Finding) -> bool:
    return (
        finding.message == "no `### 1.` section"
        or finding.message.startswith("first numbered section is not §1:")
        or finding.message.startswith("§1 heading is not ")
    )


def main() -> int:
    args = parse_args()
    root = args.root.resolve()
    scope = binding_corpus_scope(root)
    continuations = subcore_continuation_files(root)
    findings = [f for rel in scope for f in scan_file(root, rel, continuations)]
    if args.ignore_baseline:
        if not findings:
            leads = sum(in_scope(rel, continuations) for rel in scope)
            print(f"PASS: {RULE} — checked {leads} chapter leads and subcores across {len(scope)} files (0 findings).")
            return 0
        print(f"FAIL: {RULE} — {len(findings)} finding(s) (baseline ignored).")
        for f in findings:
            print(f"  {f.file}:{f.line}: {RULE}: {f.message}")
        return 1
    seen = Counter()
    keyed = [(audit_baseline.make_key(f.file, f.message, seen), f.message, f) for f in findings]
    new, stale = audit_baseline.split(root, BASELINE, keyed)
    if args.write_baseline and not new:
        audit_baseline.write(root, BASELINE, RULE, [(key, msg) for key, msg, _ in keyed])
        stale = []
    if not new and not stale:
        leads = sum(in_scope(rel, continuations) for rel in scope)
        heading_gaps = [f.file for f in findings if _is_heading_finding(f)]
        gap_note = (
            f"; {len(heading_gaps)} missing/non-standard §1 heading(s): {', '.join(heading_gaps)}"
            if heading_gaps
            else ""
        )
        print(f"PASS: {RULE} — checked {leads} chapter leads and subcores "
              f"across {len(scope)} files ({len(findings)} legacy findings{gap_note}).")
        return 0
    print(f"FAIL: {RULE} — {len(new)} new finding(s), {len(stale)} stale baseline entry(ies).")
    for f in new:
        print(f"  {f.file}:{f.line}: {RULE}: {f.message}")
    for key in stale:
        print(f"  {key}: resolved, run --write-baseline to shrink")
    return 1


if __name__ == "__main__":
    sys.exit(main())

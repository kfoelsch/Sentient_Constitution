#!/usr/bin/env python3
"""Check heading formatting across the binding corpus (MD-HEADING-FORMAT-01).

Catches two heading-format defects outside code fences and ``<details>`` widgets:
1. Markdown headings (``#`` through ``######``) ending in a trailing period
   (excluding ``...`` ellipses).
2. Standalone bold-numbered fake subsection headings such as
   ``**4.5. Reclassification requirement.**`` or ``**7.4. Title:**`` that
   should be real Markdown ``#### N.K Title`` headings.

Older legacy bold-numbered subsections sit in a shrink-only baseline at
``tools/architecture/baselines/heading_format.json``.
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
RULE = "MD-HEADING-FORMAT-01"
BASELINE = "heading_format"

FENCE_RE = re.compile(r"^(`{3,}|~{3,})")
HEADING_PERIOD_RE = re.compile(r"^#{1,6}\s+.*\.\s*$")
BOLD_SUBSECTION_RE = re.compile(r"^\*\*\d+\.\d+\.?\s+[^*]+\*\*\s*$")


@dataclass(frozen=True)
class Finding:
    file: str
    line: int
    signature: str
    message: str


def scan_text(rel_path: str, text: str) -> list[Finding]:
    findings: list[Finding] = []
    fence = None
    depth = 0
    for lineno, line in enumerate(text.splitlines(), start=1):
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
        if HEADING_PERIOD_RE.match(stripped) and not stripped.endswith("..."):
            sig = f"heading-period | {stripped}"
            findings.append(
                Finding(
                    rel_path,
                    lineno,
                    sig,
                    f"heading ends with a period: '{stripped}'",
                )
            )
        elif BOLD_SUBSECTION_RE.match(stripped):
            sig = f"bold-subsection | {stripped}"
            findings.append(
                Finding(
                    rel_path,
                    lineno,
                    sig,
                    f"bold-numbered subsection should be a Markdown heading (#### N.K Title): '{stripped}'",
                )
            )
    return findings


def scan_corpus(root: Path) -> list[Finding]:
    findings: list[Finding] = []
    for rel in binding_corpus_scope(root):
        path = root / rel
        if path.is_file():
            findings.extend(scan_text(rel, path.read_text(encoding="utf-8")))
    return findings


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--write-baseline", action="store_true", help="Write/shrink baseline from current findings")
    parser.add_argument("--ignore-baseline", action="store_true", help="Report every finding, ignoring the baseline")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    root = args.root.resolve()
    scope = binding_corpus_scope(root)
    findings = scan_corpus(root)
    if args.ignore_baseline:
        if not findings:
            print(f"PASS: {RULE} — checked {len(scope)} binding corpus files (0 findings).")
            return 0
        print(f"FAIL: {RULE} — {len(findings)} finding(s) (baseline ignored).")
        for f in findings:
            print(f"  {f.file}:{f.line}: {RULE}: {f.message}")
        return 1

    seen: Counter[str] = Counter()
    keyed = [(audit_baseline.make_key(f.file, f.signature, seen), f.signature, f) for f in findings]
    new, stale = audit_baseline.split(root, BASELINE, keyed)

    if args.write_baseline:
        if new and (root / audit_baseline.BASELINE_DIR / f"{BASELINE}.json").exists():
            print(f"FAIL: {RULE} — refusing to grow shrink-only baseline ({len(new)} new finding(s)).")
            for f in new:
                print(f"  {f.file}:{f.line}: {RULE}: {f.message}")
            return 1
        audit_baseline.write(root, BASELINE, RULE, [(k, s) for k, s, _ in keyed])
        print(f"Wrote {len(keyed)} {RULE} baseline entry(ies) to tools/architecture/baselines/{BASELINE}.json.")
        return 0

    if not new and not stale:
        print(
            f"PASS: {RULE} — checked {len(scope)} binding corpus files "
            f"(0 new findings; {len(findings)} legacy in shrink-only baseline)."
        )
        return 0

    print(f"FAIL: {RULE} — {len(new)} new finding(s), {len(stale)} stale baseline entry(ies).")
    for f in new:
        print(f"  {f.file}:{f.line}: {RULE}: {f.message}")
    for key in stale:
        print(f"  {key}: resolved, run --write-baseline to shrink")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())

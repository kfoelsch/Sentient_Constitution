#!/usr/bin/env python3
"""Check that every chapter lead file and every subcore file has a section 2 *why*.

Each core chapter lead file (``core_NN.000_*.md``) and each subcore lead file
(``subcore_*.md`` — the first file for each subcore ``display_id`` in
``tools/architecture/chapter_numbers.json``) must carry, as its section 2:

- a ``### 2. Why …`` heading (the section explains why the chapter or file
  exists); and
- inside that section, a ``**Grounded in:**`` label on its own line, followed by
  a bulleted list.

Exempt: the Preamble (not a chapter) and Chapter Two, whose §2 is principle text
(custodian's review of the section 2 drafts, 2026-11-20).

Rule ID: CHAPTER-S2-WHY-01 (blocking; part of ``make preflight``).
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path

_TOOLS = Path(__file__).resolve().parent
if str(_TOOLS) not in sys.path:
    sys.path.insert(0, str(_TOOLS))

from corpus_paths import binding_corpus_scope, is_numbered_subcore  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
RULE = "CHAPTER-S2-WHY-01"

EXEMPT = {
    "core_00.000_preamble.md",
    "core_02.000_values_principles.md",
}
LEAD_RE = re.compile(r"^core_\d\d\.000_.+\.md$")
SUBCORE_RE = re.compile(r"^subcore_.+\.md$")
TOP_RE = re.compile(r"^###\s+(\d+)\.\s+(.+?)\s*$")
FENCE_RE = re.compile(r"^(```|~~~)")
GROUNDED_RE = re.compile(r"^\*\*Grounded in:\*\*\s*$")
LIST_ITEM_RE = re.compile(r"^-\s+\S")


@dataclass(frozen=True)
class Finding:
    file: str
    line: int
    message: str


def subcore_continuation_files(root: Path) -> set[str]:
    """Return non-lead files of any multi-file subcore in chapter_numbers.json."""
    reg = root / "tools/architecture/chapter_numbers.json"
    if not reg.is_file():
        return set()
    data = json.loads(reg.read_text(encoding="utf-8"))
    rows = data if isinstance(data, list) else next(v for v in data.values() if isinstance(v, list))
    by_display: dict[str, list[str]] = {}
    for row in rows:
        if not isinstance(row, dict) or row.get("layer") != "SUBCORE":
            continue
        dest = row.get("destination_file", "")
        disp = row.get("display_id", "")
        if dest and disp:
            by_display.setdefault(disp, []).append(Path(dest).name)
    continuations: set[str] = set()
    for files in by_display.values():
        if len(files) > 1:
            continuations.update(sorted(files)[1:])
    return continuations


def in_scope(rel_path: str, continuations: set[str] | None = None) -> bool:
    name = Path(rel_path).name
    if (name != rel_path and not is_numbered_subcore(rel_path)) or name in EXEMPT:
        return False
    if continuations and name in continuations:
        return False
    return bool(LEAD_RE.match(name) or SUBCORE_RE.match(name))


def scan_text(rel_path: str, text: str) -> list[Finding]:
    lines = text.splitlines()
    in_fence = False
    depth = 0
    saw_s1 = False
    start = None
    title = ""
    end = len(lines)
    for i, line in enumerate(lines):
        stripped = line.strip()
        if FENCE_RE.match(stripped):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if depth or stripped.startswith("<details"):
            depth += stripped.count("<details") - stripped.count("</details>")
            continue
        m = TOP_RE.match(line)
        if not m:
            continue
        if start is None and m.group(1) == "1":
            saw_s1 = True
        elif start is None and m.group(1) == "2":
            start, title = i, m.group(2)
        elif start is not None:
            end = i
            break
    if start is None:
        return [Finding(rel_path, 1, "no `### 2.` section")]
    findings: list[Finding] = []
    if not saw_s1:
        findings.append(Finding(rel_path, start + 1, "§2 appears without a preceding `### 1.` section"))
    if not title.startswith("Why "):
        findings.append(
            Finding(rel_path, start + 1, f"§2 heading does not start with 'Why': '{title}'")
        )
    body = lines[start + 1 : end]
    label = None
    body_fence = False
    body_depth = 0
    for j, line in enumerate(body):
        stripped = line.strip()
        if FENCE_RE.match(stripped):
            body_fence = not body_fence
            continue
        if body_fence:
            continue
        if body_depth or stripped.startswith("<details"):
            body_depth += stripped.count("<details") - stripped.count("</details>")
            continue
        if GROUNDED_RE.match(stripped):
            label = j
            break
    if label is None:
        findings.append(Finding(rel_path, start + 1, "§2 has no `**Grounded in:**` label"))
        return findings
    following = next((line for line in body[label + 1 :] if line.strip()), "")
    if not LIST_ITEM_RE.match(following):
        findings.append(
            Finding(
                rel_path,
                start + label + 2,
                "`**Grounded in:**` is not followed by a bulleted list",
            )
        )
    return findings


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=ROOT)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    root = args.root.resolve()
    continuations = subcore_continuation_files(root)
    scope = []
    findings = []
    for rel in binding_corpus_scope(root):
        path = root / rel
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8")
        if in_scope(rel, continuations):
            scope.append(rel)
            findings.extend(scan_text(rel, text))
    if not findings:
        print(
            f"PASS: {RULE} — {len(scope)} chapter lead and subcore files have a "
            "§2 'Why …' with a Grounded in list."
        )
        return 0
    print(f"FAIL: {RULE} — {len(findings)} finding(s) in the section 2 standard.")
    for f in findings:
        print(f"  {f.file}:{f.line}: {RULE}: {f.message}")
    return 1


if __name__ == "__main__":
    sys.exit(main())

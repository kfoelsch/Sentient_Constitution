#!/usr/bin/env python3
"""PENDING-TESTS-01: report every form or template that is waiting for testing.

The ledger `tools/architecture/pending_tests.json` lists the files the custodian
has marked as waiting for testing and each form in them. This audit:

- fails when the ledger and the corpus disagree: a file carries the
  "Testing status: waiting for testing" line but is not in the ledger, a ledger
  file lacks the line or does not exist, a `## <ID> §N` section of a ledger file
  is not listed, or a listed section is not in the file;
- otherwise passes, and prints one ADVISORY line per pending form so that the
  audit report shows every pending test under "Advisory".
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from corpus_paths import binding_corpus_scope  # noqa: E402

LEDGER_REL = Path("tools/architecture/pending_tests.json")
MARKER_RE = re.compile(r"\*\*Testing status:\*\*\s*waiting for testing", re.IGNORECASE)
SECTION_RE = re.compile(r"^## ((?:CI|CS|CF|CJS)-\d+\.\d+ §\d+):\s*(.+?)\s*$", re.MULTILINE)
STATUSES = ("pending", "tested")


def file_sections(text: str) -> dict[str, str]:
    """Map each `## <ID> §N: Name` section in a file to its name."""
    return {m.group(1): m.group(2) for m in SECTION_RE.finditer(text)}


def has_marker(text: str) -> bool:
    return bool(MARKER_RE.search(text))


def check(ledger: dict, texts: dict[str, str]) -> tuple[list[str], list[str]]:
    """Return (problems, pending lines) for a ledger and a map of file -> text."""
    problems: list[str] = []
    pending: list[str] = []
    listed = {}
    for entry in ledger.get("files", []):
        rel = entry.get("file", "")
        listed[rel] = entry
        text = texts.get(rel)
        if text is None:
            problems.append(f"{rel}: listed in the ledger but not found in the corpus")
            continue
        if not has_marker(text):
            problems.append(f"{rel}: listed in the ledger but has no 'Testing status: waiting for testing' line")
        sections = file_sections(text)
        forms = entry.get("forms", [])
        seen = set()
        for form in forms:
            sec = form.get("section", "")
            seen.add(sec)
            status = form.get("status", "")
            if status not in STATUSES:
                problems.append(f"{rel}: {sec}: status must be one of {', '.join(STATUSES)}, not {status!r}")
            if sec not in sections:
                problems.append(f"{rel}: {sec} is in the ledger but not a section of the file")
            elif form.get("name") != sections[sec]:
                problems.append(f"{rel}: {sec} is named {form.get('name')!r} in the ledger but {sections[sec]!r} in the file")
            if status == "pending":
                pending.append(f"{sec} ({form.get('name')}): waiting for testing")
        for sec in sorted(set(sections) - seen):
            problems.append(f"{rel}: {sec} ({sections[sec]}) is a section of the file but not in the ledger")
        if forms and all(f.get("status") == "tested" for f in forms):
            problems.append(f"{rel}: every form is tested; remove the file entry and its status line together")
    for rel, text in texts.items():
        if has_marker(text) and rel not in listed:
            problems.append(f"{rel}: has a 'Testing status: waiting for testing' line but is not in the ledger")
    return problems, pending


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root", default=".")
    args = ap.parse_args(argv)
    root = Path(args.root).resolve()
    ledger = json.loads((root / LEDGER_REL).read_text(encoding="utf-8"))
    texts = {
        rel: (root / rel).read_text(encoding="utf-8")
        for rel in binding_corpus_scope(root)
        if (root / rel).exists()
    }
    problems, pending = check(ledger, texts)
    if problems:
        print(f"PENDING-TESTS-01: FAIL ({len(problems)} ledger problem(s))")
        for p in problems:
            print(f"  {p}")
        return 1
    files = sum(1 for e in ledger.get("files", []))
    print(f"PENDING-TESTS-01: PASS ({len(pending)} form(s) waiting for testing in {files} file(s))")
    for line in pending:
        print(f"ADVISORY: PENDING-TEST: {line}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

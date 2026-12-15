#!/usr/bin/env python3
"""Extract pinned Chapter Three staging blocks into a new draft directory."""
import argparse
import hashlib
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
DRAFTS = ROOT / "project/translation_drafts"
INPUT = DRAFTS / "2026-11-27/ch03_subcore_resync"
SOURCE = "core_03.000_definitions_home.md"
BASE = "da1576d8d"
LOCALES = {"id", "ja", "ko", "mr", "pt", "ru"}
MARKER = re.compile(r"^<!-- (?:Staging|Adição de staging)[^\n]* -->", re.M)
EXAMPLE = re.compile(r"<!-- ch3-example:start[^\n]* -->\n(.*?)<!-- ch3-example:end -->", re.S)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def extract(path, source):
    text = path.read_text(encoding="utf-8")
    if f"{SOURCE}: {sha(source)}" not in text or f"base commit {BASE}" not in text:
        raise ValueError(f"Source pin missing: {path.name}")
    markers = list(MARKER.finditer(text))
    if len(markers) != 7:
        raise ValueError(f"Expected seven staging markers: {path.name}")
    blocks = []
    for n, marker in enumerate(markers):
        if not re.search(r"§" + str(n + 1) + r"\b", marker[0]):
            raise ValueError(f"Unexpected section marker: {path.name} §{n+1}")
        end = markers[n+1].start() if n < 6 else len(text)
        block = text[marker.start():end]
        legacy = re.search(r"^# .+$", block, re.M)
        if legacy:
            block = block[:legacy.start()]
        if n == 6:
            ends = list(re.finditer(r"<!-- ch3-example:end -->", block))
            if len(ends) != 2:
                raise ValueError(f"Missing examples: {path.name}")
            block = block[:ends[-1].end()]
        block = re.sub(r"\n---\s*$", "", block).rstrip()
        blocks.append(block)
    body = "\n\n".join(blocks)
    examples = EXAMPLE.findall(body)
    if len(examples) != 2 or any(x not in source.decode() for x in examples):
        raise ValueError(f"Canonical example mismatch: {path.name}")
    if len(re.findall(r"^# ", body, re.M)):
        raise ValueError(f"Legacy heading retained: {path.name}")
    header = (f"<!-- Extracted historical staging; unreviewed, not ready for synchronization.\n"
              f"Input: {path.relative_to(ROOT)}\nInput SHA-256: {sha(path.read_bytes())}\n"
              f"Source: {SOURCE}; commit {BASE}; SHA-256 {sha(source)}\n-->\n\n")
    return header + body + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    dest = (ROOT / args.output).resolve()
    if not dest.is_relative_to(DRAFTS) or dest.exists():
        parser.error("Output must be a new directory under project/translation_drafts")
    source = subprocess.check_output(["git", "show", f"{BASE}:{SOURCE}"], cwd=ROOT)
    try:
        results = {}
        for locale in sorted(LOCALES):
            path = INPUT / f"{locale}__{SOURCE}"
            results[path.name] = extract(path, source)
        for name, body in results.items():
            print(name, sha(body.encode()))
        if args.write:
            dest.mkdir(parents=True, exist_ok=False)
            for name, body in results.items():
                with (dest / name).open("x", encoding="utf-8") as out:
                    out.write(body)
    except (OSError, ValueError) as exc:
        parser.exit(1, f"Extraction failed: {exc}\n")


if __name__ == "__main__":
    main()

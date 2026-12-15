#!/usr/bin/env python3
"""Extract Group B staging text to new draft-only files. Dry run by default."""
from __future__ import annotations

import argparse
import hashlib
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
DRAFTS = ROOT / "project/translation_drafts"
DEFAULT = DRAFTS / "2026-11-27/ch03_subcore_resync"
BASE = "da1576d8d"
SOURCES = {
    "subcore_03.010_definition_structure.md": 1,
    "subcore_03.020_definition_integrity.md": 2,
    "subcore_03.030_burden_traceability_verification.md": 7,
}
LOCALES = {"id", "ja", "ko", "mr", "pt", "ru"}
STAGE = re.compile(r"^<!-- Staging (?:addition|translation):? [^\n]* -->\s*$", re.M)
RAW = re.compile(r"^- Raw material: (translations/([a-z]{2})/[\w.-]+\.md)", re.M)


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def extract(path: Path) -> tuple[str, str]:
    name = re.fullmatch(r"([a-z]{2})__((?:core|subcore)_[\w.]+\.md)", path.name)
    if not name or name[1] not in LOCALES or name[2] not in SOURCES:
        raise ValueError(f"Unexpected input name: {path.name}")
    locale, source = name.groups()
    text = path.read_text(encoding="utf-8")
    raw = RAW.search(text)
    if not raw or raw[2] != locale:
        raise ValueError(f"Missing or mismatched raw provenance: {path.name}")
    raw_path = ROOT / raw[1]
    if not raw_path.resolve().is_relative_to(ROOT / "translations") or not raw_path.is_file():
        raise ValueError("Raw translation path outside translations or missing")
    source_bytes = subprocess.check_output(["git", "show", f"{BASE}:{source}"], cwd=ROOT)
    sha = digest(source_bytes)
    if f"{source}: {sha}" not in text or f"base commit {BASE}" not in text:
        raise ValueError(f"Source pin mismatch: {path.name}")
    markers = list(STAGE.finditer(text))
    expected = 6 if source.startswith("core_") and locale == "pt" else SOURCES[source]
    if len(markers) != expected:
        raise ValueError(f"Unexpected staging markers: {path.name}: {len(markers)}")
    raw_text = raw_path.read_text(encoding="utf-8")
    if source.startswith("subcore_03.010"):
        heading = re.search(r"^# .+$", raw_text, re.M)
        if not heading or text.count(heading[0]) != 1:
            raise ValueError(f"Legacy heading missing or ambiguous: {path.name}")
        boundary = text.index(heading[0])
        # Include the legacy anchor immediately before its heading.
        before = text[:boundary]
        anchor = re.search(r'<a id="[^"]+"></a>\n$', before)
        if anchor:
            boundary = anchor.start()
    else:
        heading = re.search(r"^### .+$", raw_text, re.M)
        if not heading or text.count(heading[0]) != 1:
            raise ValueError(f"Legacy section boundary missing or ambiguous: {path.name}")
        boundary = text.index(heading[0])
    if boundary <= markers[-1].end():
        # In Portuguese and Russian 3-C, §8 was inserted between legacy
        # sections 1 and 2. Extract only when both legacy headings are unique.
        if source != "subcore_03.030_burden_traceability_verification.md" or locale not in {"pt", "ru"}:
            raise ValueError(f"Legacy boundary overlaps staging: {path.name}")
        headings = re.findall(r"^### .+$", raw_text, re.M)
        if len(headings) < 2 or text.count(headings[1]) != 1:
            raise ValueError(f"Second legacy boundary ambiguous: {path.name}")
        second = text.index(headings[1])
        if not boundary < markers[-1].start() < markers[-1].end() < second:
            raise ValueError(f"Unexpected interleaving: {path.name}")
        body = text[markers[0].start():boundary].rstrip() + "\n\n" + text[markers[-1].start():second].rstrip()
    else:
        body = text[markers[0].start():boundary].rstrip()
    body = re.sub(r"\n---\s*$", "", body).rstrip()
    legacy_anchor = re.search(r'^<a id="([^"]+)"></a>\n### .+$', raw_text, re.M)
    if legacy_anchor:
        tag = f'<a id="{legacy_anchor[1]}"></a>'
        if tag in body:
            if body.count(tag) != 1:
                raise ValueError(f"Ambiguous legacy anchor: {path.name}")
            body = body.replace(tag + "\n", "", 1)
    if len(STAGE.findall(body)) != expected:
        raise ValueError(f"Staging block lost during extraction: {path.name}")
    header = ("<!-- Extracted staging only; AI-assisted, unreviewed, not ready for synchronization.\n"
              f"Input: {path.relative_to(ROOT)}\nInput SHA-256: {digest(path.read_bytes())}\n"
              f"Source: {source}; commit {BASE}; SHA-256 {sha}\n-->\n\n")
    return source, header + body + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=DEFAULT)
    parser.add_argument("--output", type=Path, required=True, help="New directory under project/translation_drafts")
    parser.add_argument("--write", action="store_true", help="Create output after all checks pass")
    args = parser.parse_args()
    src = (ROOT / args.input).resolve()
    dest = (ROOT / args.output).resolve()
    if not src.is_relative_to(DRAFTS) or not dest.is_relative_to(DRAFTS) or dest.exists():
        parser.error("Input must be under drafts and output must be a new directory under drafts")
    try:
        files = sorted(p for p in src.glob("*__*.md") if any(p.name.endswith("__" + s) for s in SOURCES))
        if len(files) != len(LOCALES) * len(SOURCES):
            raise ValueError("Expected exactly 18 Group B subcore draft files")
        results = [(p, extract(p)[1]) for p in files]
        for path, body in results:
            print(f"{path.name}: {digest(body.encode())}")
        if args.write:
            dest.mkdir(parents=True, exist_ok=False)
            for path, body in results:
                with (dest / path.name).open("x", encoding="utf-8") as out:
                    out.write(body)
        return 0
    except (ValueError, OSError, subprocess.CalledProcessError) as exc:
        parser.exit(1, f"Extraction failed: {exc}\n")


if __name__ == "__main__":
    raise SystemExit(main())

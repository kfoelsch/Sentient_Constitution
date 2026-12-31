#!/usr/bin/env python3
"""Plan translation remapping against a pinned Git source tree without editing translations.

Matches explicit anchors first, then unique normalized heading titles. Ambiguity
and changed text require review. Output is JSON Lines on stdout.
"""
from __future__ import annotations

from corpus_paths import numbered_subcore_paths

import argparse
from collections import Counter, defaultdict
from dataclasses import asdict, dataclass
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
HEADING = re.compile(r"^(#{1,6})\s+(.+?)\s*#*\s*$")
ANCHOR = re.compile(r'<a\s+[^>]*\bid=["\']([^"\']+)["\'][^>]*>\s*</a>', re.I)
NUMBER = re.compile(r"^\d+(?:\.\d+)*[.)]?\s+")
DRAFT_NAME = re.compile(r"^([a-z]{2,3})__((?:core|subcore)_\d+\.\d+_[\w-]+\.md)$")


def git(*args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True)


@dataclass(frozen=True)
class Section:
    file: str
    anchor: str
    title: str
    digest: str


def title_key(title: str) -> str:
    return " ".join(NUMBER.sub("", title).casefold().split())


def section_bodies(file: str, text: str) -> list[tuple[Section, str]]:
    """Extract heading-local text, ignoring headings inside fenced code."""
    lines = text.splitlines(keepends=True)
    starts = []
    fence = None
    pending = ""
    for i, line in enumerate(lines):
        stripped = line.strip()
        marker = re.match(r"^(`{3,}|~{3,})", stripped)
        if marker:
            token = marker.group(1)
            if fence is None:
                fence = token
            elif token[0] == fence[0] and len(token) >= len(fence):
                fence = None
            continue
        if fence:
            continue
        anchor = ANCHOR.fullmatch(stripped)
        if anchor:
            pending = anchor.group(1)
            continue
        heading = HEADING.match(stripped)
        if heading:
            title = heading.group(2)
            slug = re.sub(r"[^\w\- ]", "", title.casefold()).replace(" ", "-")
            starts.append((i, pending or slug, title))
            pending = ""
        elif stripped:
            pending = ""
    result = []
    for n, (start, anchor, title) in enumerate(starts):
        end = starts[n + 1][0] if n + 1 < len(starts) else len(lines)
        body = "".join(line for line in lines[start:end] if not ANCHOR.fullmatch(line.strip()))
        result.append((Section(file, anchor, title, hashlib.sha256(body.encode()).hexdigest()), body))
    return result


def sections(file: str, text: str) -> list[Section]:
    return [section for section, _ in section_bodies(file, text)]


def match_sections(old: list[Section], current: list[Section]) -> list[dict]:
    anchors = defaultdict(list)
    titles = defaultdict(list)
    for section in current:
        anchors[section.anchor].append(section)
        titles[title_key(section.title)].append(section)
    rows = []
    for source in old:
        candidates = anchors[source.anchor]
        method = "anchor"
        if not candidates:
            candidates = titles[title_key(source.title)]
            method = "title"
        # Prefer the same file when an anchor is repeated across files.
        local = [item for item in candidates if item.file == source.file]
        if len(local) == 1:
            candidates = local
        status = "unmapped" if not candidates else "ambiguous" if len(candidates) != 1 else (
            "unchanged" if source.digest == candidates[0].digest else "changed"
        )
        rows.append({"source": asdict(source), "status": status, "method": method if candidates else None,
                     "targets": [asdict(item) for item in candidates]})
    return rows


def draft_inventory(directory: Path, revision: str, paths: list[str],
                    current: list[Section]) -> list[dict]:
    """Inventory staged drafts with exact source names and verify their source pins.

    Files without an exact historical source name remain manual work. The
    inventory never treats a legacy body or staging block as a reviewed translation.
    """
    cache = {}
    rows = []
    for draft in sorted(directory.rglob("*.md")):
        match = DRAFT_NAME.fullmatch(draft.name)
        if not match:
            continue
        locale, source = match.groups()
        data = draft.read_bytes()
        row = {"draft": str(draft.relative_to(ROOT)), "locale": locale,
               "source": source, "draft_sha256": hashlib.sha256(data).hexdigest()}
        if source not in paths:
            row["status"] = "source-unresolved"
        else:
            if source not in cache:
                text = git("show", f"{revision}:{source}")
                cache[source] = (hashlib.sha256(text.encode()).hexdigest(),
                                 match_sections(sections(source, text), current))
            digest, mappings = cache[source]
            pin = re.search(re.escape(source) + r":\s*([0-9a-f]{64})", data.decode())
            row.update(source_sha256=digest, pin_status=(
                "matches" if pin and pin.group(1) == digest else
                "mismatch" if pin else "not-recorded"),
                section_status=dict(Counter(item["status"] for item in mappings)),
                targets=sorted({target["file"] for item in mappings for target in item["targets"]}),
                status="review-required")
        rows.append(row)
    return rows


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", required=True, help="Git revision containing the old English sources")
    parser.add_argument("--source", action="append", help="Historical source basename; repeat to limit scope")
    parser.add_argument("--draft-dir", type=Path,
                        help="Inventory exact-name staged drafts under this repository directory")
    args = parser.parse_args()
    try:
        revision = git("rev-parse", "--verify", args.base + "^{commit}").strip()
        paths = git("ls-tree", "-r", "--name-only", revision).splitlines()
        paths = [p for p in paths if "/" not in p and re.fullmatch(
            r"(?:core|subcore)_.*\.md", p)]
        if args.source:
            missing = set(args.source) - set(paths)
            if missing:
                parser.error("Sources absent from base: " + ", ".join(sorted(missing)))
            paths = [p for p in paths if p in args.source]
        current = []
        for path in sorted([*ROOT.glob("core_*.md"), *numbered_subcore_paths(ROOT)]):
            current.extend(sections(path.relative_to(ROOT).as_posix(), path.read_text(encoding="utf-8")))
        if args.draft_dir:
            directory = (ROOT / args.draft_dir).resolve()
            if not directory.is_relative_to(ROOT) or not directory.is_dir():
                parser.error("--draft-dir must be an existing directory in the repository")
            for row in draft_inventory(directory, revision, paths, current):
                row["base"] = revision
                print(json.dumps(row, ensure_ascii=False))
            return 0
        for path in paths:
            old = sections(path, git("show", f"{revision}:{path}"))
            for row in match_sections(old, current):
                row["base"] = revision
                print(json.dumps(row, ensure_ascii=False))
    except (OSError, subprocess.CalledProcessError) as exc:
        print(f"Cannot read source revision: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

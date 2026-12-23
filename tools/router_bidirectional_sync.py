#!/usr/bin/env python3
"""Keep CJS-0.105 §1 topic-routing Trace lines in step with the router table.

The router table decides which routes a section carries and what each one says. The corpus decides
where each line sits and whether its references are nested, so a route whose text already matches
is left exactly as it is. A route is rewritten in place when its text is out of date, added at the
end of the section's Trace when it is missing, and removed when the table no longer has it.
"""

from __future__ import annotations

import argparse
import re
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path

from router_table_lib import (
    CORPUS_FOLDERS,
    TOPIC_ROUTE_BULLET_RE,
    append_routing_to_trace,
    build_section_index,
    extract_section,
    load_router_rows,
    primary_owner_line,
    read_with_line,
    section_title,
)

ROUTE_KEY_RE = re.compile(
    r"Topic routing \((primary owner|mandatory read-with)\):\s+\*\*(CJS-R[^*]+)\*\*"
)
# A nested item that only names a group, such as ``**Institutions:**``.
GROUP_LABEL_RE = re.compile(r"^\*\*[^*]+:\*\*$")
# A topic shortened with an ellipsis; where exactly it was cut does not matter.
SHORT_TOPIC_RE = re.compile(r"\(\*([^*]{60})[^*]*…\*\)")
NESTED_REFERENCES = 4

RouteKey = tuple[str, str]


@dataclass
class RouteEntry:
    """One routing item in a file: its line range, indent, and text with any nesting flattened."""

    start: int
    end: int
    indent: str
    text: str
    key: RouteKey | None


def route_key(text: str) -> RouteKey | None:
    match = ROUTE_KEY_RE.search(text)
    return (match.group(1), match.group(2).strip()) if match else None


def route_entries(text: str) -> list[RouteEntry]:
    lines = text.splitlines()
    entries: list[RouteEntry] = []
    index = 0
    while index < len(lines):
        match = TOPIC_ROUTE_BULLET_RE.match(lines[index])
        if not match:
            index += 1
            continue
        indent = match.group("indent")
        end = index + 1
        while end < len(lines) and lines[end].strip():
            if len(lines[end]) - len(lines[end].lstrip()) <= len(indent):
                break
            end += 1
        parts = [re.sub(r"^\s*-\s+", "", line).strip() for line in lines[index:end]]
        parts = [part for part in parts if not GROUP_LABEL_RE.match(part)]
        flat = re.sub(r"\s+", " ", " ".join(parts))
        entries.append(RouteEntry(index, end, indent, flat, route_key(flat)))
        index = end
    return entries


def same_route(first: str, second: str) -> bool:
    """Whether two routes say the same thing, ignoring list punctuation and where a topic is cut."""

    def normal(text: str) -> str:
        return re.sub(r"[\s,;:.]+", " ", SHORT_TOPIC_RE.sub(r"(*\1…*)", text)).strip()

    return normal(first) == normal(second)


def route_lines(indent: str, text: str) -> list[str]:
    """Lay out one route, nesting its references when there are four or more."""
    match = re.match(r"(.*(?:Mandatory read-with|primary owners)):? (\*\*.*)\.$", text)
    items = re.split(r", (?=\*\*)", match.group(2)) if match else []
    if len(items) < NESTED_REFERENCES:
        return [f"{indent}- {text}"]
    nested = [f"{indent}  - {item};" for item in items]
    nested[-1] = nested[-1][:-1] + "."
    return [f"{indent}- {match.group(1)}:", *nested]


def sync_file(text: str, expected: dict[str, dict[RouteKey, str]]) -> str:
    """Return ``text`` with its routes matching ``expected`` (section ID -> route -> line)."""
    spans: dict[str, tuple[int, int]] = {}
    for section_id in expected:
        section = extract_section(text, section_id)
        if section is None:
            print(f"skip unextracted section {section_id}")
            continue
        first = text[: text.index(section)].count("\n")
        spans[section_id] = (first, first + section.count("\n") + 1)

    lines = text.splitlines()
    present: set[tuple[str, RouteKey]] = set()
    for entry in reversed(route_entries(text)):
        wanted = None
        for section_id, (first, last) in spans.items():
            if first <= entry.start < last and entry.key in expected[section_id]:
                wanted = expected[section_id][entry.key]
                present.add((section_id, entry.key))
        if wanted is None:
            del lines[entry.start : entry.end]
        elif not same_route(wanted, entry.text):
            lines[entry.start : entry.end] = route_lines(entry.indent, wanted)
    updated = "\n".join(lines) + ("\n" if text.endswith("\n") else "")

    for section_id in spans:
        missing = [
            line
            for key, route in sorted(expected[section_id].items())
            if (section_id, key) not in present
            for line in route_lines("", route)
        ]
        if missing:
            section = extract_section(updated, section_id)
            updated = updated.replace(section, append_routing_to_trace(section, missing), 1)
    return updated


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=".", help="Repository root.")
    parser.add_argument(
        "--write",
        action="store_true",
        help="Apply updates to corpus files.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    root = Path(args.root).resolve()
    rows = load_router_rows(root)
    index = build_section_index(root)
    title_cache: dict[str, str | None] = {}

    def namer(section_id: str) -> str | None:
        """Section or file title for the ``(*title*)`` gloss after a cited ID."""
        if section_id not in title_cache:
            path = index.get(section_id)
            title_cache[section_id] = (
                section_title(path.read_text(encoding="utf-8"), section_id) if path else None
            )
        return title_cache[section_id]

    expected: dict[Path, dict[str, dict[RouteKey, str]]] = defaultdict(lambda: defaultdict(dict))

    def expect(section_id: str, line: str) -> None:
        path = index.get(section_id)
        if path is None:
            print(f"skip missing section {section_id}")
            return
        key = route_key(line)
        assert key is not None, line
        expected[path][section_id][key] = line

    for row in rows:
        for attach in row.primary_attach:
            expect(attach, primary_owner_line(row, namer))
        for attach in row.read_with_attach:
            if attach not in row.primary_attach:
                expect(attach, read_with_line(row, namer))

    changes: dict[Path, str] = {}
    for folder in CORPUS_FOLDERS:
        for path in sorted((root / folder).glob("*.md")):
            original = path.read_text(encoding="utf-8")
            updated = sync_file(original, expected.get(path, {}))
            if updated != original:
                changes[path] = updated

    if args.write:
        for path, content in changes.items():
            path.write_text(content, encoding="utf-8")
            print(f"update {path.relative_to(root)}")
        print(f"Wrote {len(changes)} files.")
    else:
        for path in changes:
            print(f"would update {path.relative_to(root)}")
        print(f"Dry run: {len(changes)} files would change. Pass --write to apply.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

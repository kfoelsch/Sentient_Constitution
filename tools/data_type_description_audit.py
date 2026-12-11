#!/usr/bin/env python3
"""Flag known retired H/I descriptions and ambiguous pre-migration mappings.

This is a textual drift check, not a general semantic classifier. It scans the
binding corpus, including headings and table cells; it does not rewrite text.
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path
from collections import Counter

from corpus_paths import binding_corpus_scope

RULE = 'DATA-TYPE-DESCRIPTION-01'
TYPE_HEADING = re.compile(r'^#{1,6}\s+12\.\d+\s+Type\s+([A-Z])\s*:', re.M)
NUMBERS = {name: i for i, name in enumerate((
    'zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight',
    'nine', 'ten', 'eleven', 'twelve', 'thirteen', 'fourteen', 'fifteen',
    'sixteen', 'seventeen', 'eighteen', 'nineteen', 'twenty'))}
NUMBER = r'(?:\d+|' + '|'.join(NUMBERS) + r')'
EXHAUSTIVE = re.compile(r'\b(?:one or more of\s+(' + NUMBER + r')\s+(?:data\s+)?types|all\s+(' + NUMBER + r')\s+data\s+types)\b', re.I)
TYPE_IN_ITEM = re.compile(r'\bType\s+([A-Z])\b')


def canonical_types(text: str) -> set[str]:
    letters = TYPE_HEADING.findall(text)
    if not letters or len(letters) != len(set(letters)):
        raise ValueError('canonical Type headings are missing or duplicated')
    return set(letters)


def inventory_findings(text: str, expected: set[str]) -> list[tuple[int, str]]:
    """Check declared exhaustive counts and immediately following bullet inventories."""
    lines = text.splitlines()
    results = []
    for index, line in enumerate(lines):
        match = EXHAUSTIVE.search(line)
        if not match:
            continue
        raw = (match.group(1) or match.group(2)).lower()
        declared = int(raw) if raw.isdigit() else NUMBERS[raw]
        if declared != len(expected):
            results.append((index + 1, f'declares {declared} types; canonical source has {len(expected)}'))
        cursor = index + 1
        while cursor < len(lines) and not lines[cursor].strip():
            cursor += 1
        items = []
        first_item = cursor
        while cursor < len(lines) and re.match(r'^\s*[-*]\s+', lines[cursor]):
            plain = lines[cursor].replace('*', '').replace('_', '')
            items.extend(TYPE_IN_ITEM.findall(plain))
            cursor += 1
        if cursor > first_item:
            counts = Counter(items)
            missing = sorted(expected - counts.keys())
            unexpected = sorted(counts.keys() - expected)
            duplicates = sorted(letter for letter, count in counts.items() if count > 1)
            if missing or unexpected or duplicates:
                results.append((index + 1, f'inventory mismatch: missing={missing}, unexpected={unexpected}, duplicates={duplicates}'))
    return results

PATTERNS = (
    ('retired Type H title', re.compile(r'type\s+h\s*[:—-]\s*historical,?\s+relational,?\s+transactional,?\s+and\s+participation\s+data', re.I)),
    ('retired Type I title', re.compile(r'type\s+i\s*[:—-]\s*identity\s+and\s+attribution\s+data', re.I)),
    ('personal content ambiguously mapped to H, I, or N', re.compile(r'personal[^\n]{0,220}?(?:typed|keeps?\s+its|handled\s+as)[^\n]{0,40}?\bh\b\s*,\s*(?:type\s+)?i\b\s*,\s*(?:or\s+)?(?:type\s+)?n\b', re.I)),
    ('legacy H/I/N/S description', re.compile(r'type\s+h\s*,\s*type\s+i\s*,\s*(?:and\s+)?type\s+n\s*,\s*(?:and\s+)?type\s+s\s+data\s*[—-]\s*personal\s+records', re.I)),
)


def findings(text: str) -> list[tuple[int, str]]:
    results = []
    for number, line in enumerate(text.splitlines(), 1):
        plain = line.replace('*', '').replace('_', '')
        for label, pattern in PATTERNS:
            if pattern.search(plain):
                results.append((number, label))
    return results


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    root = parser.parse_args().root.resolve()
    count = 0
    try:
        expected = canonical_types((root / 'subcore_04.070_data_types.md').read_text(encoding='utf-8'))
    except (OSError, ValueError) as exc:
        print(f'FAIL: {RULE}: cannot read canonical type inventory: {exc}')
        return 1
    scope = binding_corpus_scope(root)
    for rel in scope:
        path = root / rel
        if not path.is_file():
            continue
        content = path.read_text(encoding='utf-8')
        for line, label in findings(content) + inventory_findings(content, expected):
            print(f'{rel}:{line}: {RULE}: {label}')
            count += 1
    if count:
        print(f'FAIL: {count} stale data-type description(s)')
        return 1
    print(f'PASS: {RULE}: scanned {len(scope)} corpus files; no known stale descriptions')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())

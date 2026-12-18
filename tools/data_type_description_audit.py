#!/usr/bin/env python3
"""Flag known retired H/I descriptions and ambiguous pre-migration mappings.

This is a textual drift check, not a general semantic classifier. It scans the
binding corpus and guides, including exhaustive inventories and marked diagrams; it does not rewrite text.
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path
from collections import Counter

from corpus_paths import binding_corpus_scope

RULE = 'DATA-TYPE-DESCRIPTION-01'
TYPE_HEADING = re.compile(r'^#{1,6}\s+\d+(?:\.\d+)*\.?\s+Type\s+([A-Z])\s*:', re.M)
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


def canonical_subtypes(text: str) -> set[tuple[str, str]]:
    """Find named Public/Private subtypes in the canonical type descriptions."""
    return set(re.findall(r'^\s*-\s*\*\*(Public|Private)\s+([A-Z])\*\*\s*[—-]', text, re.M))


def diagram_findings(text: str, expected: set[str], subtypes: set[tuple[str, str]]) -> list[tuple[int, str]]:
    """Check Mermaid TypeGrid subgraphs, which declare a complete type inventory."""
    lines = text.splitlines()
    results = []
    in_mermaid = False
    depth = 0
    start = 0
    letters: set[str] = set()
    found_subtypes: set[tuple[str, str]] = set()
    for number, line in enumerate(lines, 1):
        if not in_mermaid:
            if re.match(r'^\s*```mermaid\s*$', line):
                in_mermaid = True
            continue
        if re.match(r'^\s*```\s*$', line):
            if depth:
                results.append((start, 'unterminated TypeGrid diagram'))
            in_mermaid = False
            depth = 0
            continue
        if not depth:
            if re.match(r'^\s*subgraph\s+TypeGrid(?:\b|\[)', line):
                depth = 1
                start = number
                letters = set()
                found_subtypes = set()
            continue
        if re.match(r'^\s*subgraph\b', line):
            depth += 1
        elif re.match(r'^\s*end\s*$', line):
            depth -= 1
            if not depth:
                letters.update(letter for _, letter in found_subtypes)
                missing = sorted(expected - letters)
                unexpected = sorted(letters - expected)
                missing_subtypes = sorted(subtypes - found_subtypes)
                if missing or unexpected or missing_subtypes:
                    results.append((start, f'diagram mismatch: missing={missing}, unexpected={unexpected}, missing_subtypes={missing_subtypes}'))
        else:
            letters.update(TYPE_IN_ITEM.findall(line))
            found_subtypes.update(re.findall(r'\b(Public|Private)\s+([A-Z])\b', line))
    if depth:
        results.append((start, 'unterminated TypeGrid diagram'))
    return results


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
        # Subcore 4-A lists the types and their bands; Subcores 4-C to 4-E hold each type.
        dt_files = [root / name for name in (
            'subcore_04.010_data_types.md',
            'subcore_04.030_data_types_open_and_audit.md',
            'subcore_04.040_data_types_restricted_and_non_accessible.md',
            'subcore_04.050_data_types_creative_works_and_grants.md',
        ) if (root / name).is_file()]
        canonical = '\n\n'.join(p.read_text(encoding='utf-8') for p in dt_files)
        expected = canonical_types(canonical)
        subtypes = canonical_subtypes(canonical)
    except (OSError, ValueError) as exc:
        print(f'FAIL: {RULE}: cannot read canonical type inventory: {exc}')
        return 1
    scope = binding_corpus_scope(root)
    scope.extend(path.relative_to(root).as_posix() for path in sorted((root / 'guides').rglob('*.md')) if path.is_file())
    scope = list(dict.fromkeys(scope))
    for rel in scope:
        path = root / rel
        if not path.is_file():
            continue
        content = path.read_text(encoding='utf-8')
        for line, label in findings(content) + inventory_findings(content, expected) + diagram_findings(content, expected, subtypes):
            print(f'{rel}:{line}: {RULE}: {label}')
            count += 1
    if count:
        print(f'FAIL: {count} stale data-type description(s)')
        return 1
    print(f'PASS: {RULE}: scanned {len(scope)} binding-corpus and guide files; no known stale descriptions')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())

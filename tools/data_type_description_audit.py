#!/usr/bin/env python3
"""Flag known retired H/I descriptions and ambiguous pre-migration mappings.

This is a textual drift check, not a general semantic classifier. It scans the
binding corpus, including headings and table cells; it does not rewrite text.
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path

from corpus_paths import binding_corpus_scope

RULE = 'DATA-TYPE-DESCRIPTION-01'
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
    scope = binding_corpus_scope(root)
    for rel in scope:
        path = root / rel
        if not path.is_file():
            continue
        for line, label in findings(path.read_text(encoding='utf-8')):
            print(f'{rel}:{line}: {RULE}: {label}')
            count += 1
    if count:
        print(f'FAIL: {count} stale data-type description(s)')
        return 1
    print(f'PASS: {RULE}: scanned {len(scope)} corpus files; no known stale descriptions')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())

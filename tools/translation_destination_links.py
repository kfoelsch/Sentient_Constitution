#!/usr/bin/env python3
"""Inventory translation links from intended locale destinations. Writes JSONL to stdout."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r'(?<!!)\[([^\]\n]+)\]\(([^()\s]+)\)')


def registry_map(root):
    rows = json.loads((root / 'tools/architecture/chapter_numbers.json').read_text())['chapters']
    result = {}
    for row in rows:
        target = row.get('destination_file')
        if target and (root / target).is_file():
            for key in ('original_file', 'pre_consolidation_2026_11_24', 'pre_consolidation_original_file'):
                if row.get(key):
                    result.setdefault(row[key], set()).add(target)
    return result


def anchors(path):
    text = path.read_text(encoding='utf-8')
    ids = set(re.findall(r'<a\s+[^>]*id=["\']([^"\']+)', text, re.I))
    for heading in re.findall(r'^#{1,6}\s+(.+)$', text, re.M):
        ids.add(re.sub(r'[^\w\- ]', '', heading.casefold()).replace(' ', '-'))
    return ids


def inventory(root, directory):
    mapping = registry_map(root)
    cache = {}

    def ids(path):
        if path not in cache:
            cache[path] = anchors(path)
        return cache[path]

    rows = {}
    for draft in sorted(directory.glob('*__*.md')):
        locale, source = draft.name.split('__', 1)
        for _, url in LINK.findall(draft.read_text(encoding='utf-8')):
            if '://' in url or url.startswith('mailto:'):
                continue
            path, _, frag = url.partition('#')
            if not path:
                continue
            path = path.removeprefix('../../')
            if path.startswith('../'):
                continue
            candidate = root / path
            # Do not read outside the repository.
            if not candidate.resolve().is_relative_to(root.resolve()):
                continue
            if candidate.is_file():
                target = path
                status = 'verified-english' if not frag or frag in ids(candidate) else 'fragment-review'
            else:
                options = mapping.get(path, set())
                target = next(iter(options)) if len(options) == 1 else None
                status = ('mapped-english' if not frag or frag in ids(root / target)
                          else 'mapped-fragment-review') if target else 'unresolved'
            key = (source, url, target, status)
            rows.setdefault(key, Counter())[locale] += 1
    for (source, url, target, status), locales in sorted(rows.items(), key=lambda x: (x[0][0], x[0][1])):
        fragment = url.partition('#')[2]
        yield dict(source=source, original=url, english_target=target, status=status,
                   locale_occurrences=dict(locales),
                   destination_href=('../../' + target + ('#' + fragment if '#' in url else ''))
                   if target and status in ('verified-english', 'mapped-english') else None)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory', type=Path, help='Directory of locale__source.md drafts')
    args = parser.parse_args()
    for row in inventory(ROOT, args.directory):
        print(json.dumps(row, ensure_ascii=False))


if __name__ == '__main__':
    main()

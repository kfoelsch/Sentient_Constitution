"""Compare English source lines as a rough translation-work proxy, not measured usage."""
import argparse
import difflib
import json
import re
import subprocess

DEFAULT_FILES = [
    ('core_03.000_definitions_home.md', 'da1576d8d', 'core_03.000_definitions_home.md'),
    ('subcore_03.010_definition_structure.md', 'da1576d8d', 'subcore_03.010_definition_structure.md'),
    ('subcore_03.020_definition_integrity.md', 'da1576d8d', 'subcore_03.020_definition_integrity.md'),
    ('subcore_03.030_burden_traceability_verification.md', 'da1576d8d', 'subcore_03.030_burden_traceability_verification.md'),
    ('subcore_10.040_standing_measurement.md', '067ac0cdbd0178e154ee55a1d1c908818f4555dd', 'core_12.000_standing_measurement.md'),
]


def blob(revision, path):
    return subprocess.check_output(['git', 'show', revision + ':' + path], text=True)


def normalize(text):
    lines = []
    for line in text.splitlines():
        line = re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', line)
        line = re.sub(r'<[^>]+>', '', line)
        line = re.sub(r'^\s*#{1,6}\s*\d+(?:\.\d+)*[.)]?\s+', '', line)
        line = ' '.join(line.strip().split())
        if line:
            lines.append(line)
    return lines


def compare(source, old_revision, old_path, current_revision):
    old = blob(old_revision, old_path)
    new = blob(current_revision, source)
    before, after = normalize(old), normalize(new)
    matcher = difflib.SequenceMatcher(None, before, after, autojunk=False)
    changed = sum(len(' '.join(after[j:k])) for tag, i, h, j, k in matcher.get_opcodes() if tag != 'equal')
    total = sum(map(len, after))
    return dict(source=source, baseline_revision=old_revision, baseline_path=old_path,
                current_revision=current_revision, english_chars=len(new), normalized_chars=total,
                changed_normalized_chars=changed, changed_pct=round(100 * changed / total) if total else 0,
                lines=len(after))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--current', default='origin/work', help='Git revision for current English')
    parser.add_argument('--source', help='Evaluate one source path instead of the historical checkpoint set')
    parser.add_argument('--baseline', help='Git revision holding the source previously translated')
    parser.add_argument('--baseline-path', help='Historical path if the source was renamed')
    args = parser.parse_args()
    if bool(args.source) != bool(args.baseline) or (args.baseline_path and not args.source):
        parser.error('--source and --baseline must be provided together; --baseline-path requires --source')
    files = [(args.source, args.baseline, args.baseline_path or args.source)] if args.source else DEFAULT_FILES
    for source, revision, path in files:
        print(json.dumps(compare(source, revision, path, args.current)))


if __name__ == '__main__':
    main()

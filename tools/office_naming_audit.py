"""Check the category filenames and retired office citations after migration."""

from __future__ import annotations

import argparse
import re
from pathlib import Path

from corpus_paths import DEFINITIONS_DIR, OFFICES_DIR, discover_corpus_paths

CATEGORIES = frozenset({
    "finance", "living", "markets", "oversight", "planning", "records",
    "resilience", "security", "services", "technical",
})
FILENAME = re.compile(r"subcore_07\.([a-z]+)_([a-z]+(?:_[a-z]+)*)\.md\Z")
RETIRED_CITATION = re.compile(r"\b7-(?!A\b)[A-Z]{1,2}\b")
ELECTORAL_CITATION = re.compile(r"\b(?:Subcore|S)\s*7-A\s+Electoral\s+Office\b", re.I)
RETIRED_ANCHOR = re.compile(r"\bsubcore-7-(?!a-)[a-z]{1,2}-")
ELECTORAL_ANCHOR = re.compile(r"\bsubcore-7-a-electoral-office\b")
OLD_OFFICE_FILENAME = re.compile(r"\bsubcore_07\.\d{3}_[a-z_]*office\.md\b")
# Catalogs outside the corpus that cite the offices.
EXTRA_FILES = (
    "project/CONSTITUTIONAL_REGRESSION_SCENARIOS.md",
    "tools/architecture/regression_scenarios.json",
    "tools/time_reference_registry.json",
)


DEFINITION_CATEGORIES = frozenset({
    "apex", "accountability", "continuity", "integrative", "oversight",
    "participation",
})
DEFINITION_FILENAME = re.compile(r"subcore_03\.([a-z]+)_[a-z]+(?:_[a-z]+)*\.md\Z")


def definition_name_findings(root: Path) -> list[str]:
    """Every definition file is named subcore_03.<category>_<topic>.md (TIER-PLACE-01)."""
    errors = []
    for path in sorted((root / DEFINITIONS_DIR).glob("*.md")):
        match = DEFINITION_FILENAME.fullmatch(path.name)
        if not match or match.group(1) not in DEFINITION_CATEGORIES:
            errors.append(f"{path.relative_to(root)}: invalid definition category filename")
    return errors


def findings(root: Path) -> list[str]:
    errors = []
    office_dir = root / OFFICES_DIR
    offices = sorted(office_dir.glob("*.md"))
    if not offices:
        errors.append(f"{OFFICES_DIR}: no office files found")
    for path in offices:
        match = FILENAME.fullmatch(path.name)
        if not match or match.group(1) not in CATEGORIES:
            errors.append(f"{path.relative_to(root)}: invalid office category filename")
    extra = [root / name for name in EXTRA_FILES if (root / name).is_file()]
    for path in [*discover_corpus_paths(root), *extra]:
        rel = path.relative_to(root).as_posix()
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if any(pattern.search(line) for pattern in (
                RETIRED_CITATION, ELECTORAL_CITATION,
                RETIRED_ANCHOR, ELECTORAL_ANCHOR, OLD_OFFICE_FILENAME,
            )):
                errors.append(f"{rel}:{number}: retired Chapter Seven office citation")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path("."))
    args = parser.parse_args()
    errors = findings(args.root) + definition_name_findings(args.root)
    for error in errors:
        print(error)
    print(f"office naming audit: {len(errors)} finding(s)")
    return bool(errors)


if __name__ == "__main__":
    raise SystemExit(main())

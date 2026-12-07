#!/usr/bin/env python3
"""One-pass Part D Article renumbering for the 2026-12 migration.

Record of move 1345. Do not reuse as is: its companion renaming (by file name)
and its history link pass (by number) were wrong and were undone in move 1346.
For the next renumbering, follow project/plans/article_renumbering_procedure.md
and check the result with tools/article_renumber_check.py.

The script deliberately owns a narrow source scope. Generated files are rebuilt
by their generators; translations, drafts, evidence, archives, and dated
history wording are excluded. Run from the repository root.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MAP = {"XX": "XVIII", "XXI": "XIX", "XIX": "XX", "XVIII": "XXI"}
ROMANS = "XXI|XVIII|XIX|XX"
LOWER_ROMANS = "xxi|xviii|xix|xx"
CITE_RE = re.compile(rf"(?<![A-Za-z0-9_])(?<!RS-)({ROMANS})(?:-([A-Z]))?(?![A-Za-z0-9_])")
ANCHOR_RE = re.compile(rf"(?<![a-z0-9])(?P<prefix>article-|(?<=[#\"]))(?P<roman>{LOWER_ROMANS})(?P<sub>-[a-z])?(?=-|\"|\)|$|\s)")
SKIP_RE = re.compile(r"does not narrow XX/XX")
FILE_SKIP_PATTERNS = {
    "tools/test_implementation_prose_audit.py": re.compile(r"\bArticle XX\b"),
    "tools/test_article_list_order_audit.py": re.compile(r"\bArticle XXI-[DE]\b"),
    "tools/test_reference_audit.py": re.compile(r'\{"XXI": "Standing and Participation Status"\}'),
    "tools/test_reference_density_audit.py": re.compile(r"Articles XVI–XXI"),
}

HAND_TOOLS = {
    "tools/best_practices_check.py",
    "tools/ch1_ch6_alignment_audit.py",
    "tools/lexical_vocabulary_audit.py",
    "tools/reference_audit.py",
    "tools/test_implementation_prose_audit.py",
    "tools/test_article_list_order_audit.py",
    "tools/test_reference_audit.py",
    "tools/test_reference_density_audit.py",
}
HISTORY_PREFIXES = (
    "project/plans/", "project/reviews/", "project/analysis/", "project/trials/",
    "evaluation/results/", "evaluation/external_audit",
)
HISTORY_FILES = {"doc_architecture.md", "project/MEMLOG.md", "TODO.md"}
EXCLUDED_PREFIXES = (
    "translations/", "project/translation_drafts/", "archive/", "evidence/",
    "_local_backup/", "tools/core_reorganization_2026_11_20/",
    "tools/one_off/", "ai_corpus/indexes/", "doc_architecture/generated/",
)


def tracked_files() -> list[str]:
    out = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT)
    paths = {p.decode() for p in out.split(b"\0") if p}
    # Companion files have cyclic destination names; include the renamed
    # working-tree paths when producing the after-counter.
    paths.update(p.relative_to(ROOT).as_posix() for p in (ROOT / "project/plain_language").glob("Article_*_plain_language.md"))
    return sorted(paths)


def is_history(path: str) -> bool:
    return path in HISTORY_FILES or path.startswith(HISTORY_PREFIXES)


def in_scope(path: str) -> bool:
    if path.startswith(EXCLUDED_PREFIXES) or is_history(path):
        return False
    if path.startswith(("core_", "subcore_", "corpus_", "implementation/")):
        return path.endswith((".md", ".json", ".yaml", ".yml", ".csv"))
    if path in {"README.md", "guides/CONCEPTUAL_OVERVIEW.md"} or path in HAND_TOOLS:
        return True
    if path in {"project/CONSTITUTIONAL_REGRESSION_SCENARIOS.md", "tools/architecture/implementation_map.json", "tools/architecture/regression_scenarios.json"}:
        return True
    if path.startswith("project/plain_language/") and path.endswith(".md"):
        return True
    if path.startswith("evaluation/") and path.endswith(".md") and not path.startswith("evaluation/results/") and not path.startswith("evaluation/external_audit"):
        return True
    return False


def transform(text: str) -> str:
    text = SKIP_RE.sub("does not narrow ZZ_SKIP/ZZ_SKIP", text)
    def cite(m: re.Match[str]) -> str:
        return MAP.get(m.group(1), m.group(1)) + ("-" + m.group(2) if m.group(2) else "")

    text = CITE_RE.sub(cite, text)

    def anchor(m: re.Match[str]) -> str:
        return m.group("prefix") + MAP.get(m.group("roman").upper(), m.group("roman").upper()).lower() + (m.group("sub") or "")

    text = ANCHOR_RE.sub(anchor, text)
    return text.replace("does not narrow ZZ_SKIP/ZZ_SKIP", "does not narrow XX/XX")


def transform_history_links(text: str) -> str:
    # Change link destinations only; preserve every visible, dated label.
    def link(m: re.Match[str]) -> str:
        label, target = m.group(1), m.group(2)
        target = transform(target)
        target = re.sub(r"Article_(XXI|XVIII|XIX|XX)_plain_language", lambda x: "Article_" + MAP[x.group(1)] + "_plain_language", target)
        return f"[{label}]({target})"

    return re.sub(r"\[([^\]]*)\]\(([^)]*)\)", link, text)


def _protect_file_examples(text: str, rel: str) -> tuple[str, list[str]]:
    pattern = FILE_SKIP_PATTERNS.get(rel)
    if pattern is None:
        return text, []
    held: list[str] = []

    def hold(match: re.Match[str]) -> str:
        token = f"ZZPARTDSKIP{len(held)}ZZ"
        held.append(match.group(0))
        return token

    return pattern.sub(hold, text), held


def transform_source(text: str, rel: str = "") -> str:
    text, held = _protect_file_examples(text, rel)
    text = transform(text)

    def link(m: re.Match[str]) -> str:
        label, target = m.group(1), m.group(2)
        target = re.sub(r"Article_(XXI|XVIII|XIX|XX)_plain_language", lambda x: "Article_" + MAP[x.group(1)] + "_plain_language", target)
        return f"[{label}]({target})"

    text = re.sub(r"\[([^\]]*)\]\(([^)]*)\)", link, text)
    for index, original in enumerate(held):
        text = text.replace(f"ZZPARTDSKIP{index}ZZ", original)
    return text


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--counts", type=Path, help="write per-Article cite and anchor counts")
    args = parser.parse_args()
    paths = tracked_files()
    counts = {key: {"cites": 0, "anchors": 0} for key in ("XVIII", "XIX", "XX", "XXI")}
    changes: list[tuple[str, str]] = []
    for rel in paths:
        path = ROOT / rel
        allowed_suffixes = {".md", ".json", ".yaml", ".yml", ".csv"}
        if rel in HAND_TOOLS:
            allowed_suffixes.add(".py")
        if not path.is_file() or path.suffix not in allowed_suffixes:
            continue
        text = path.read_text(encoding="utf-8")
        if is_history(rel):
            new = transform_history_links(text)
        elif in_scope(rel):
            count_text, _ = _protect_file_examples(text, rel)
            count_text = SKIP_RE.sub("does not narrow ZZ_SKIP/ZZ_SKIP", count_text)
            for roman, sub in CITE_RE.findall(count_text):
                counts[roman]["cites"] += 1
            for m in ANCHOR_RE.finditer(count_text):
                counts[m.group("roman").upper()]["anchors"] += 1
            new = transform_source(text, rel)
        else:
            continue
        if new != text:
            changes.append((rel, new))
    if args.counts:
        out = args.counts if args.counts.is_absolute() else ROOT / args.counts
        out.write_text(json.dumps(counts, indent=2) + "\n", encoding="utf-8")
    for rel, _ in changes:
        print(rel)
    print(f"Files changed: {len(changes)}")
    if args.write:
        for rel, text in changes:
            (ROOT / rel).write_text(text, encoding="utf-8")
    elif not args.dry_run:
        parser.error("choose --dry-run or --write")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

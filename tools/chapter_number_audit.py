#!/usr/bin/env python3
"""Validate the chapter-number registry and current chapter homes.

New Trace findings and stale baseline entries block the gate. Pass --fail to
enforce all registry, file, and home invariants, including historical findings.
"""
from __future__ import annotations

from corpus_paths import DEFINITIONS_DIR



from corpus_paths import numbered_subcore_paths, DEFINITIONS_DIR, FORUM_DIR, INSTITUTIONS_DIR, JOINT_STRUCTURE_DIR, SYSTEMS_DIR, OFFICES_DIR
from office_naming_audit import CATEGORIES

import argparse
import audit_baseline
import json
import re
import sys
from pathlib import Path

REGISTRY = Path("tools/architecture/chapter_numbers.json")
PREFIX_DIR = {"CJS": JOINT_STRUCTURE_DIR, "CI": INSTITUTIONS_DIR, "CS": SYSTEMS_DIR, "CF": FORUM_DIR}
TRACE_RE = re.compile(r'<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>\s*\n(.*?)\n</details>', re.S)
LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
CORE_FILE_RE = re.compile(r"core_\d{2}\.\d{3}_[^/]+\.md$")
CHAPTER_OR_PART_RE = re.compile(r"\b(?:Chapter\s+(?:One|Two|Three|Four|Five|Six|Seven|Eight|Nine|Ten|Eleven|Twelve|Thirteen|Fourteen|Fifteen|Sixteen|Seventeen|Eighteen|Nineteen|Twenty-One|Twenty-Two|Twenty-Three|Twenty-Four|Twenty-Five|Twenty-Six|Twenty-Seven|Twenty-Nine|Twenty-Eight|Twenty|\d+)|Part\s+[A-E])\b", re.I)
D14_REFERENCE_RE = re.compile(r"\[[^\]]+\]\([^)]+\)|\*\*(?:Chapter\s+[A-Za-z0-9]+|(?:CF|CI|CJS|CS)-\d+(?:\.\d+)?(?:\s+§\s*\d+(?:\.\d+)*)?)\*\*", re.I)
CHAPTER_WORDS = (
    "Zero", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight",
    "Nine", "Ten", "Eleven", "Twelve", "Thirteen", "Fourteen", "Fifteen",
    "Sixteen", "Seventeen", "Eighteen", "Nineteen", "Twenty-One", "Twenty-Two",
    "Twenty-Three", "Twenty-Four", "Twenty-Five", "Twenty-Six", "Twenty-Seven",
    "Twenty-Eight", "Twenty-Nine", "Thirty", "Thirty-One",
)
CHAPTER_WORD_NUMBERS = {word.casefold(): n for n, word in enumerate(CHAPTER_WORDS)}
CHAPTER_LABEL_RE = re.compile(r"\bChapters?\s+(" + "|".join(re.escape(w) for w in sorted(CHAPTER_WORDS, key=len, reverse=True)) + r"|\d+)\b", re.I)
CHAPTER_RANGE_SPAN_RE = re.compile(
    r"\bChapters?\s+("
    + "|".join(re.escape(w) for w in sorted(CHAPTER_WORDS, key=len, reverse=True))
    + r"|\d+)(?:\s+(?:through|to|and|or|–|-)\s+("
    + "|".join(re.escape(w) for w in sorted(CHAPTER_WORDS, key=len, reverse=True))
    + r"|\d+))*\b",
    re.I,
)
CHAPTER_TOKEN_RE = re.compile(
    r"\b(" + "|".join(re.escape(w) for w in sorted(CHAPTER_WORDS, key=len, reverse=True)) + r"|\d+)\b",
    re.I,
)
HISTORICAL_CHAPTER_NOTE_RE = re.compile(r"Until 202\d-|\|\s*2026-08-")
LEGACY_SUBCORE_ID_RE = re.compile(r"^\s*\((\d{1,2}\.\d{3})(?:\s+§[^)]*)?\)")


def display(number: str) -> str:
    return f"{int(number[:2])}.{number[2:]}"


def named_office_problems(row: dict) -> list[str]:
    """Validate a title-based office row without weakening numbered subcores."""
    title = row.get("office_title", "")
    category = row.get("office_category", "")
    destination = row.get("destination_file", "")
    problems = []
    if (row.get("core_home") != "07" or not row.get("machine_number", "").startswith("07")
            or category not in CATEGORIES
            or not re.fullmatch(r"(?:Public )?[A-Z][A-Za-z -]* Office", title)):
        return [f"{destination}: invalid named office title, category, or chapter"]
    key = re.sub(r"[ -]+", "_", re.sub(r"^Public ", "", title).removesuffix(" Office").lower())
    expected = f"{OFFICES_DIR}/subcore_07.{category}_{key}.md"
    if destination != expected:
        problems.append(f"{destination}: office filename must be {expected}")
    if row.get("display_id") != title:
        problems.append(f"{destination}: office display id must be its title")
    return problems


def run(root: Path, fail: bool, *, shrink: bool = False) -> int:
    root = root.resolve()
    data = json.loads((root / REGISTRY).read_text())
    rows = data.get("chapters", [])
    problems: list[str] = []
    if data.get("filename_number_format") != "CC.LSS":
        problems.append("registry filename_number_format must be CC.LSS")
    seen_numbers: set[str] = set()
    seen_files: set[str] = set()
    core_display = {
        row.get("destination_file", ""): row.get("display_id", "")
        for row in rows
        if row.get("layer") == "CORE"
    }
    subcore_rows = {
        row.get("destination_file", ""): row
        for row in rows
        if row.get("layer") == "SUBCORE"
    }
    # A shared topic can carry entries from several historical band numbers.
    from collections import defaultdict
    by_band = defaultdict(set)
    apex_homes = {}
    for path in sorted((root / DEFINITIONS_DIR).glob("*.md")):
        rel = path.relative_to(root).as_posix()
        content = path.read_text(encoding="utf-8")
        for ident in re.findall(r"^#+ (Def\.[A-Z]\^) ", content, re.M):
            if ident in apex_homes:
                problems.append(f"Duplicate apex ID {ident}")
            apex_homes[ident] = rel
        for letter in re.findall(r"^### Def\.([ACIOP])(?:-[SI])?\d+ ", content, re.M):
            by_band[letter].add(rel)
    registered = set()
    subcore_rows = {dest: row for dest, row in subcore_rows.items() if not row.get("definition_band")}
    for row in rows:
        layer = row.get("layer")
        number = row.get("machine_number", "")
        machine_id = row.get("machine_id", "")
        destination = row.get("destination_file", "")
        original = row.get("original_file", "")
        if not re.fullmatch(r"\d{5}", number):
            problems.append(f"{machine_id}: machine number must be five digits")
            continue
        if layer == "SUBCORE":
            # Subcore files (2026-11-20): numbered inside their chapter's home, displayed as S<chapter>-<letter>.
            if machine_id != f"SUB-{number}":
                problems.append(f"{number}: subcore machine id should be SUB-{number}")
            named_office = "office_title" in row
            if named_office:
                problems.extend(named_office_problems(row))
            elif not re.fullmatch(rf"S{int(number[:2])}-[A-Z]{{1,2}}", row.get("display_id", "")):
                problems.append(f"{machine_id}: subcore display id must be S<chapter>-<letter>")
            band = row.get("definition_band")
            apex = row.get("apex_id")
            if band:
                if (row["core_home"] != "03" or destination != "core_03.000_definitions_home.md"
                        or original != f"core_05_band_{band.lower()}.md"
                        or not (root / destination).is_file() or not by_band[band[0]]
                        or row.get("topic_files") != sorted(by_band[band[0]])):
                    problems.append(f"{machine_id}: incorrect topic map for {band}")
                for topic in row.get("topic_files", []):
                    registered.add(topic)
                    subcore_rows[topic] = row
                continue
            if apex:
                if (row["core_home"] != "03" or apex_homes.get(apex) != destination
                        or not destination.startswith((f"{DEFINITIONS_DIR}/apex_", f"{DEFINITIONS_DIR}/subcore_03.apex_"))):
                    problems.append(f"{machine_id}: invalid apex home for {apex}")
                registered.add(destination)
            elif not named_office and not Path(destination).name.startswith(f"subcore_{number[:2]}.{number[2:]}_"):
                problems.append(f"{destination}: filename must start with subcore_{number[:2]}.{number[2:]}_")
            if destination in seen_files:
                problems.append(f"{destination}: duplicate destination file")
            seen_files.add(destination)
            if not (root / destination).is_file():
                problems.append(f"{machine_id}: destination not present: {destination}")
            continue
        expected_id = number if layer == "CORE" else f"{layer}-{number}"
        if machine_id != expected_id:
            problems.append(f"{number}: machine id should be {expected_id}")
        expected_display=display(number) if layer == 'CORE' else f"{layer}-{display(number)}"
        if row.get("display_id") != expected_display:
            problems.append(f"{machine_id}: dotted display id disagrees with formatter")
        layer_prefix = {"CORE": "core", "CJS": "cjs", "CI": "ci", "CS": "cs", "CF": "cf"}.get(layer)
        expected_filename_prefix = f"{layer_prefix}_{number[:2]}.{number[2:]}_" if layer_prefix else ""
        if not expected_filename_prefix or not Path(destination).name.startswith(expected_filename_prefix):
            problems.append(f"{destination}: filename must start with {expected_filename_prefix} (layer_CC.LSS_)")
        if number in seen_numbers:
            problems.append(f"{number}: duplicate number across layers")
        seen_numbers.add(number)
        if destination in seen_files:
            problems.append(f"{destination}: duplicate destination file")
        seen_files.add(destination)
        if layer != "CORE":
            if data.get("layer_digits", {}).get(layer) != number[2]:
                problems.append(f"{machine_id}: layer digit does not match registry")
            if number[:2] != row.get("core_home"):
                problems.append(f"{machine_id}: first two digits disagree with Core home")
            if Path(destination).parent.as_posix() != PREFIX_DIR.get(layer):
                problems.append(f"{destination}: layer folder mismatch")
        source_exists = (root / original).is_file()
        destination_exists = (root / destination).is_file()
        if not source_exists and not destination_exists:
            problems.append(f"{machine_id}: neither source nor destination exists ({original})")
        if source_exists and not destination_exists:
            problems.append(f"PENDING {machine_id}: destination not present: {destination}")
        elif layer != "CORE":
            text = (root / destination).read_text(errors="replace")
            if f"Core home: {row['core_home']}" not in text:
                problems.append(f"{machine_id}: missing Core home declaration")
            manifest_path = root / "ai_corpus/indexes/section_manifest.json"
            if manifest_path.is_file():
                manifest = json.loads(manifest_path.read_text()).get("files", {})
                headings = [section.get("header", "") for section in manifest.get(destination, {}).get("sections", [])]
                if row.get("legacy_section_ids") and not any(header.startswith(row["display_id"]) for header in headings):
                    problems.append(f"{destination}: no manifest heading carries {row['display_id']}")
    # Linked subcore citations must use their current Chapter home. A historical
    # chapter number in the link label or its adjacent dotted citation survived
    # the 2026 consolidation in ordinary prose, outside the original Trace-only
    # check, so inspect all local Markdown links in the binding corpus.
    candidates = list(root.glob("core_*.md")) + numbered_subcore_paths(root) + list((root / DEFINITIONS_DIR).glob("*.md"))
    for folder in PREFIX_DIR.values():
        candidates.extend((root / folder).glob("*.md"))
    for path in candidates:
        source_rel = path.relative_to(root).as_posix()
        text = path.read_text(encoding="utf-8", errors="replace")
        for link in LINK_RE.finditer(text):
            label, target = link.groups()
            target_path = target.split("#", 1)[0]
            if not target_path:
                continue
            resolved = (path.parent / target_path).resolve()
            try:
                rel_target = resolved.relative_to(root).as_posix()
            except ValueError:
                continue
            row = subcore_rows.get(rel_target)
            if not row:
                continue
            current_home = int(row["core_home"])
            for chapter_match in CHAPTER_LABEL_RE.finditer(label):
                token = chapter_match.group(1)
                number = int(token) if token.isdigit() else CHAPTER_WORD_NUMBERS[token.casefold()]
                if number != current_home:
                    line_no = text.count("\n", 0, link.start()) + 1
                    problems.append(
                        f"{source_rel}:{line_no}: subcore link to {rel_target} labels it Chapter {token}; current home is Chapter {CHAPTER_WORDS[current_home]}"
                    )
            # Dotted chapter IDs were temporary navigation labels, not stable
            # subcore identities. Flag one only when it immediately follows the
            # link and exactly matches this row's recorded pre-consolidation ID.
            tail = text[link.end():]
            legacy_match = LEGACY_SUBCORE_ID_RE.match(tail)
            legacy_id = row.get("pre_consolidation_display_id")
            if (legacy_match and legacy_id and legacy_match.group(1) == legacy_id
                    and int(legacy_match.group(1).split(".", 1)[0]) != current_home):
                line_no = text.count("\n", 0, link.end()) + 1
                problems.append(
                    f"{source_rel}:{line_no}: subcore link to {rel_target} retains historical chapter ID ({legacy_id})"
                )

    # Out-of-range chapter number check: no live corpus, front-door, guide, or
    # implementation file may cite a chapter number above the highest active
    # CORE chapter in chapter_numbers.json (catches stale unlinked prose and
    # plural ranges left behind by chapter-consolidation migrations).
    max_core_chapter = max(
        (int(row["machine_number"][:2]) for row in rows if row.get("layer") == "CORE" and re.fullmatch(r"\d{5}", row.get("machine_number", ""))),
        default=0,
    )
    range_candidates: list[Path] = (
        list(root.glob("core_*.md"))
        + numbered_subcore_paths(root) + list((root / DEFINITIONS_DIR).glob("*.md"))
        + list(root.glob("corpus_*.md"))
    )
    for folder in PREFIX_DIR.values():
        range_candidates.extend((root / folder).glob("*.md"))
    for door in ("README.md", "START_HERE.md", "CONTRIBUTING.md"):
        if (root / door).is_file():
            range_candidates.append(root / door)
    for extra_dir in ("guides", "implementation"):
        if (root / extra_dir).is_dir():
            range_candidates.extend((root / extra_dir).rglob("*.md"))
    for path in range_candidates:
        source_rel = path.relative_to(root).as_posix()
        for line_no, line in enumerate(path.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            if HISTORICAL_CHAPTER_NOTE_RE.search(line):
                continue
            for span in CHAPTER_RANGE_SPAN_RE.finditer(line):
                for tok_match in CHAPTER_TOKEN_RE.finditer(span.group(0)):
                    tok = tok_match.group(1)
                    num = int(tok) if tok.isdigit() else CHAPTER_WORD_NUMBERS[tok.casefold()]
                    if num > max_core_chapter:
                        problems.append(
                            f"{source_rel}:{line_no}: cites nonexistent Chapter {tok} (highest active chapter is {max_core_chapter})"
                        )

    # D13: named core chapter/part links in Trace widgets carry the source
    # file's registry number and, where present, the linked section suffix.
    trace_findings = []
    candidates = [*root.glob("core_*.md"), *numbered_subcore_paths(root)]
    for folder in PREFIX_DIR.values():
        candidates.extend((root / folder).glob("*.md"))
    for path in candidates:
        try:
            source_rel = path.relative_to(root)
        except ValueError:
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        for widget in TRACE_RE.finditer(text):
            body = widget.group(1)
            for line_no, line in enumerate(body.splitlines(), 1):
                if line.startswith("- ") and len(D14_REFERENCE_RE.findall(line)) >= 4:
                    trace_findings.append((str(source_rel), line, f"{source_rel}: Trace line {line_no} has four or more inline references; D14 requires sub-bullets"))
            for link in LINK_RE.finditer(body):
                label, target = link.groups()
                target_path = target.split("#", 1)[0]
                if not target_path or not CORE_FILE_RE.fullmatch(Path(target_path).name) or not CHAPTER_OR_PART_RE.search(label):
                    continue
                resolved = (path.parent / target_path).resolve()
                try:
                    rel_target = resolved.relative_to(root).as_posix()
                except ValueError:
                    continue
                number = core_display.get(rel_target)
                if not number:
                    problems.append(f"{source_rel}: Trace link targets unregistered core file {rel_target}")
                    continue
                section = re.search(r"§+\s*(\d+(?:\.\d+)*)", label)
                expected = f"({number}{f' §{section.group(1)}' if section else ''})"
                tail = body[link.end():]
                if not tail.lstrip().startswith(expected):
                    trace_findings.append((str(source_rel), link.group(0) + expected, f"{source_rel}: Trace link to {rel_target} must carry {expected}"))
    # The migration report remains complete. New Trace regressions fail even
    # in report mode, while --fail still covers all historical problems.
    trace_errors = audit_baseline.check_messages(root, "chapter_trace", trace_findings, rule="CHAPTER-NUMBER-01", shrink=shrink)
    problems.extend(message for _, _, message in trace_findings)
    problems.extend(error for error in trace_errors if error.startswith("chapter_trace:"))
    disk = {path.relative_to(root).as_posix() for path in (root / DEFINITIONS_DIR).glob("*.md")}
    if disk != registered:
        problems.append(f"Definition registry paths disagree with disk: {sorted(disk ^ registered)}")
    core_homes = {int(row["core_home"]) for row in rows if row.get("layer") == "CORE" and row.get("status") == "active"}
    if core_homes and core_homes != set(range(max(core_homes) + 1)):
        problems.append(f"Core chapter homes must be consecutive from zero: missing {sorted(set(range(max(core_homes) + 1)) - core_homes)}")
    counts = {layer: sum(1 for row in rows if row.get("layer") == layer) for layer in ("CORE", "SUBCORE")}
    corpus = len(rows) - counts["CORE"] - counts["SUBCORE"]
    expected = (data.get("expected_core_count"), data.get("expected_subcore_count"), data.get("expected_corpus_count"))
    if (counts["CORE"], counts["SUBCORE"], corpus) != expected:
        problems.append(f"registry has {counts['CORE']} core, {counts['SUBCORE']} subcore and {corpus} corpus rows; expected {expected[0]}, {expected[1]} and {expected[2]}")
    if trace_errors:
        print("Trace regressions requiring attention:")
        for message in trace_errors:
            print(f"  {message}")
    print(f"CHAPTER-NUMBER-01: {len(rows)} registry rows; {len(problems)} findings")
    for problem in problems:
        print(f"  {problem}")
    if trace_errors or (fail and problems):
        return 1
    return 0


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--fail", action="store_true", help="return nonzero when findings remain")
    parser.add_argument("--write-baseline", action="store_true")
    args = parser.parse_args()
    return run(args.root, args.fail, shrink=args.write_baseline)


if __name__ == "__main__":
    raise SystemExit(main())

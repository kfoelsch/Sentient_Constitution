#!/usr/bin/env python3
"""Report current translation draft coverage and published review status."""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import hashlib
import json
import os
from pathlib import Path
import re
import sys

from translation_remap import sections
from corpus_paths import numbered_subcore_paths

ROOT = Path(__file__).resolve().parents[1]
DRAFTS = Path("project/translation_drafts")
REPORT = DRAFTS / "TRANSLATION_STATUS.md"
LOCALES = "ar bn es fa fr hi id ja ko mr pt ru ta te th tr ur vi zh".split()
LANGUAGE_NAMES = dict(zip(LOCALES, (
    "Arabic", "Bengali", "Spanish", "Persian", "French", "Hindi", "Indonesian",
    "Japanese", "Korean", "Marathi", "Portuguese", "Russian", "Tamil", "Telugu",
    "Thai", "Turkish", "Urdu", "Vietnamese", "Chinese",
)))
SOURCE_NAME = re.compile(r"^(core|subcore)_(\d+)\.\d+_[\w.-]+\.md$")
FULL = {"drafted_unreviewed", "reviewed", "reviewed_current"}
PARTIAL = {"drafted_partial_unreviewed", "partial"}


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def safe_child(parent, name):
    if not isinstance(name, str) or not name:
        return None
    path = (parent / name).resolve()
    return path if path.is_relative_to(parent.resolve()) else None


def collect(root, locales=LOCALES):
    """Count complete, hash-verified drafts for matching current headings."""
    root = root.resolve()
    issues, cache, sources = [], {}, {}

    def file_hash(path):
        if path not in cache:
            cache[path] = hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None
        return cache[path]

    for path in sorted([*root.glob("core_*.md"), *numbered_subcore_paths(root)]):
        match = SOURCE_NAME.fullmatch(path.name)
        if not match or not path.is_file():
            continue
        source_path = path.relative_to(root).as_posix()
        heads = sections(source_path, path.read_text(encoding="utf-8"))
        anchors = defaultdict(list)
        for index, head in enumerate(heads):
            anchors[head.anchor.lstrip("#")].append(index)
        sources[source_path] = {
            "chapter": int(match[2]), "kind": match[1], "heads": heads,
            "anchors": anchors, "records": defaultdict(list),
            "coverage": set(), "pin_changed": False, "unmatched": 0,
        }

    draft_root = root / DRAFTS
    for path in sorted(draft_root.rglob("coverage.json")):
        if path.parent == draft_root / "definitions":
            continue
        try:
            data = read_json(path)
            for key, section in data.get("sections", {}).items():
                filename = section.get("source_file") or data.get("source_file")
                if filename not in sources:
                    issues.append(f"{path.relative_to(root)}: unknown source {filename!r}")
                    continue
                source = sources[filename]
                source["coverage"].add(path.relative_to(root).as_posix())
                pin = section.get("source_file_sha256") or data.get("source_file_sha256")
                if pin != file_hash(root / filename):
                    source["pin_changed"] = True
                matches = source["anchors"].get(str(section.get("source_anchor", "")).lstrip("#"), [])
                if len(matches) != 1:
                    source["unmatched"] += 1
                    continue
                index = matches[0]
                current = source["heads"][index].digest == section.get("source_section_sha256")
                for locale, record in section.get("locales", {}).items():
                    if locale not in locales:
                        continue
                    state = "stale" if not current else "missing"
                    if current and isinstance(record, dict):
                        draft = record.get("draft")
                        target = safe_child(root if isinstance(draft, str) and draft.startswith("project/") else path.parent, draft)
                        if target is None or not file_hash(target) or file_hash(target) != record.get("draft_sha256"):
                            state = "invalid"
                            issues.append(f"{filename} / {key} / {locale}: missing or changed draft")
                        elif record.get("status") in FULL:
                            state = "full"
                        elif record.get("status") in PARTIAL:
                            state = "partial"
                        else:
                            state = "unknown"
                    source["records"][(index, locale)].append(state)
        except (OSError, ValueError, TypeError, AttributeError) as exc:
            issues.append(f"{path.relative_to(root)}: {exc}")

    rows = []
    for filename, source in sources.items():
        counts = {locale: Counter() for locale in locales}
        for index in range(len(source["heads"])):
            for locale in locales:
                states = source["records"].get((index, locale), [])
                state = "duplicate" if len(states) > 1 else states[0] if states else "missing"
                counts[locale][state] += 1
                if state == "duplicate":
                    issues.append(f"{filename} / {source['heads'][index].anchor} / {locale}: duplicate coverage")
        totals = sum(counts.values(), Counter())
        expected = len(source["heads"]) * len(locales)
        if not source["coverage"]:
            status = "untracked"
        elif expected and totals["full"] == expected:
            status = "complete"
        elif totals["full"] or totals["partial"]:
            status = "partial"
        else:
            status = "recheck"
        rows.append({
            "source": filename, "chapter": source["chapter"], "kind": source["kind"],
            "title": source["heads"][0].title if source["heads"] else filename,
            "headings": len(source["heads"]), "expected": expected,
            "status": status, "counts": dict(totals),
            "locales": {k: dict(v) for k, v in counts.items()},
            "pin_changed": source["pin_changed"], "unmatched": source["unmatched"], "coverage": sorted(source["coverage"]),
        })
    rows.sort(key=lambda r: (r["chapter"], r["kind"] != "core", r["source"]))

    published = Counter()
    manifest = root / "translations/review_status.json"
    if manifest.is_file():
        try:
            for record in read_json(manifest).get("files", []):
                translation = safe_child(root, record.get("translation_file"))
                source = safe_child(root, record.get("source_file"))
                if (translation is None or source is None or
                    not file_hash(translation) or not file_hash(source) or
                    file_hash(translation) != record.get("translation_sha256") or
                    file_hash(source) != record.get("source_sha256")):
                    published["changed_or_missing"] += 1
                elif record.get("reviewer") and record.get("reviewed_at"):
                    published["reviewed_current"] += 1
                else:
                    published["unreviewed_current"] += 1
        except (OSError, ValueError, TypeError, AttributeError) as exc:
            issues.append(f"translations/review_status.json: {exc}")

    definitions = Counter()
    definition_path = draft_root / "definitions/coverage.json"
    if definition_path.is_file():
        try:
            for values in read_json(definition_path).values():
                definitions.update(r.get("status", "unknown") for r in values.values())
        except (OSError, ValueError, TypeError, AttributeError) as exc:
            issues.append(f"{definition_path.relative_to(root)}: {exc}")
    return {"rows": rows, "locales": list(locales), "published": dict(published),
            "definitions": dict(definitions), "issues": sorted(set(issues))}


def aggregate(rows):
    counts = sum((Counter(r["counts"]) for r in rows), Counter())
    states = Counter(r["status"] for r in rows)
    return sum(r["expected"] for r in rows), counts, states


def chapter_name(group):
    title = next((r["title"] for r in group if r["kind"] == "core"), group[0]["title"])
    return title.title().replace("|", "\\|")


def chapter_groups(rows):
    groups = defaultdict(list)
    for row in rows:
        groups[row["chapter"]].append(row)
    return sorted(groups.items())


def attention(rows):
    return sum(bool(r["pin_changed"] or r["unmatched"] or r["counts"].get("stale") or
                    r["counts"].get("invalid") or r["counts"].get("duplicate")) for r in rows)


def summary_lines(rows):
    expected, counts, states = aggregate(rows)
    return [
        f"Source files: {len(rows)} · Complete {states['complete']} · Partial {states['partial']} · "
        f"Recheck {states['recheck']} · No tracked draft {states['untracked']}",
        f"Current complete draft units: {counts['full']}/{expected} "
        f"({100 * counts['full'] / expected if expected else 0:.1f}%; heading × language); partial {counts['partial']}, stale {counts['stale']}, "
        f"invalid {counts['invalid']}, missing {counts['missing']}, "
        f"other/duplicate {counts['unknown'] + counts['duplicate']}",
        f"Files with source or draft reconciliation flags: {attention(rows)}",
    ]


def render_text(data, rows, details=False):
    out = ["Translation status report", *summary_lines(rows), "",
           "Chapter  files complete partial recheck untracked  current/total units  flags"]
    for chapter, group in chapter_groups(rows):
        total, counts, states = aggregate(group)
        out.append(f"{chapter:>7}  {len(group):>5} {states['complete']:>8} {states['partial']:>7} "
                   f"{states['recheck']:>7} {states['untracked']:>9}  {counts['full']:>7}/{total:<7} {attention(group):>5}")
        if details:
            for row in group:
                out.append(f"  {row['status']:<9} {row['counts'].get('full', 0):>5}/{row['expected']:<5} "
                           f"{'PIN/INTEGRITY ' if attention([row]) else ''}{row['source']}")
    out += ["", "Complete means drafted for current headings in every language.",
            "Review and publication are separate. No tracked draft may still have historical excerpts."]
    if data["issues"] and len(rows) == len(data["rows"]):
        out += ["", f"Integrity findings ({len(data['issues'])}):", *("  " + x for x in data["issues"][:20])]
    return "\n".join(out) + "\n"


def relative_link(path):
    return os.path.relpath(path, REPORT.parent).replace(os.sep, "/")


def render_markdown(data):
    rows = data["rows"]
    out = ["# Translation status report", "",
           "Generated from current English sources and recorded draft coverage. "
           "Refresh with `make translation-status-update`. For the terminal view run "
           "`make translation-status-report`.", "",
           "## At a glance", "", *("- " + x for x in summary_lines(rows)), "",
           "A unit is one source heading in one language. Complete drafts are hash-verified "
           "and match the current heading. A complete file covers every heading in all 19 languages. "
           "Partial drafts do not count as complete. A changed source-file pin can require "
           "reconciliation even when individual headings still match.", "",
           "## Where to work next", "",
           "- Start with **No tracked draft** or **Partial** files in the source details. Check the work ledger for historical excerpts before drafting.",
           "- **Recheck** and flagged files need source reconciliation or draft verification. A stale unit no longer matches the current heading.",
           "- Complete drafts still need independent fluent review before publication.", "",
           "## Chapters", "",
           "| Chapter | Files | Complete | Partial | Recheck | No tracked draft | Current draft units | Flags |",
           "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |"]
    for chapter, group in chapter_groups(rows):
        total, counts, states = aggregate(group)
        out.append(f"| {chapter:02} · {chapter_name(group)} | {len(group)} | {states['complete']} | {states['partial']} | "
                   f"{states['recheck']} | {states['untracked']} | {counts['full']}/{total} | {attention(group)} |")
    out += ["", "## Languages", "",
            "| Language | Current complete units | Partial | Stale | Missing | Invalid or duplicate |",
            "| --- | ---: | ---: | ---: | ---: | ---: |"]
    for locale in data["locales"]:
        counts = sum((Counter(r["locales"][locale]) for r in rows), Counter())
        out.append(f"| {LANGUAGE_NAMES.get(locale, locale)} ({locale}) | {counts['full']} | "
                   f"{counts['partial']} | {counts['stale']} | {counts['missing']} | {counts['invalid'] + counts['duplicate']} |")
    pub = data["published"]
    out += ["", "## Published translations and review", "",
            f"The [published review manifest]({relative_link('translations/review_status.json')}) "
            f"records {pub.get('reviewed_current', 0)} reviewed with matching pins, "
            f"{pub.get('unreviewed_current', 0)} unreviewed with matching pins, and "
            f"{pub.get('changed_or_missing', 0)} changed or missing entries. "
            "These manifest entries are separate from draft coverage. A draft does not imply review.", "",
            "## Definitions", "",
            f"The separate [definition tracker](definitions/progress.md) records "
            f"{sum(data['definitions'].values())} definition-language entries "
            f"({', '.join(str(n) + ' ' + k for k, n in sorted(data['definitions'].items())) or 'none'}). "
            "Definition IDs use a different unit and are excluded from chapter totals.", "",
            "## Source details", "",
            "Expand a chapter to see its files and evidence. **Recheck** means recorded drafts "
            "could not be matched to current headings. **No tracked draft** means no heading "
            "coverage record was found here. Consult the [work ledger](TRANSLATION_PROGRESS.md) "
            "for older excerpts and historical comparisons. Flags include changed source pins "
            "and draft integrity findings.", ""]
    for chapter, group in chapter_groups(rows):
        out += [f"<details><summary>Chapter {chapter:02} · {chapter_name(group)} · {len(group)} source files</summary>", "",
                "| Source | Status | Current units | Evidence |",
                "| --- | --- | ---: | --- |"]
        for row in group:
            evidence = ", ".join(f"[coverage]({relative_link(p)})" for p in row["coverage"]) or "—"
            flags = " · pin changed" if row["pin_changed"] else ""
            if row["unmatched"]:
                flags += f" · {row['unmatched']} unmatched headings"
            if row["counts"].get("invalid") or row["counts"].get("duplicate"):
                flags += " · integrity"
            title = row["title"].replace("|", "\\|")
            out.append(f"| [{title}]({relative_link(row['source'])}) | {row['status']}{flags} | "
                       f"{row['counts'].get('full', 0)}/{row['expected']} | {evidence} |")
        out += ["", "</details>", ""]
    if data["issues"]:
        out += ["## Integrity findings", "", *("- " + x for x in data["issues"]), ""]
    return "\n".join(out)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--chapter", type=int, help="show one chapter in the terminal")
    parser.add_argument("--details", action="store_true", help="show source files in terminal output")
    parser.add_argument("--strict", action="store_true", help="exit with failure for integrity findings")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--markdown", action="store_true", help="print the full Markdown report")
    mode.add_argument("--write", action="store_true", help=f"refresh {REPORT}")
    mode.add_argument("--json", action="store_true", help="print machine-readable results")
    args = parser.parse_args(argv)
    if args.chapter is not None and (args.markdown or args.write or args.json):
        parser.error("--chapter is for terminal summaries only")
    data = collect(args.root)
    if args.write:
        (args.root / REPORT).write_text(render_markdown(data), encoding="utf-8")
        print(f"Updated {REPORT}")
    elif args.markdown:
        print(render_markdown(data))
    elif args.json:
        print(json.dumps(data, ensure_ascii=False, indent=2))
    else:
        rows = [r for r in data["rows"] if args.chapter is None or r["chapter"] == args.chapter]
        print(render_text(data, rows, args.details), end="")
    return 1 if args.strict and data["issues"] else 0


if __name__ == "__main__":
    sys.exit(main())

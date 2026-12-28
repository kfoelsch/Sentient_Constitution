"""Report Chapter Three translation coverage from the repository root."""
import argparse
import csv
import hashlib
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path
from corpus_paths import DEFINITIONS_DIR

DRAFTS = Path("project/translation_drafts")
HERE = DRAFTS / "definitions"
LANGS = "ar bn es fa fr hi id ja ko mr pt ru ta te th tr ur vi zh".split()
HEADING = re.compile(r'^#+ (Def\.\S+)\s+(.+)$', re.M)
ANCHOR = re.compile(r'<a id="([^"]+)"></a>')
HISTORY = re.compile(r'^(?:#+ .*?anchor `([^`]+)`|<a id="([^"]+)"></a>)', re.M)


def digest(body):
    return hashlib.sha256(body.encode()).hexdigest()


def entries(path):
    body = path.read_text()
    heads = list(HEADING.finditer(body))
    if not heads:
        raise ValueError(f"No definition IDs in {path}")
    starts = []
    for head in heads:
        before = body[:head.start()].splitlines(keepends=True)
        start = head.start()
        while before and (not before[-1].strip() or ANCHOR.fullmatch(before[-1].strip())):
            start -= len(before.pop())
        starts.append(start)
    # Include front matter and all surrounding text so no change is lost.
    starts[0] = 0
    starts.append(len(body))
    for head, start, end in zip(heads, starts, starts[1:]):
        yield head[1], body[start:end], body.count("\n", 0, head.start()) + 1


def historical(aliases):
    hits = defaultdict(set)
    for path in sorted(DRAFTS.rglob("*.md")):
        if HERE in path.parents or path.stem.endswith(" 2"):
            continue
        locales = set(path.parts) & set(LANGS)
        prefix = re.match(r"([a-z]{2})[_-]", path.name)
        if prefix and prefix[1] in LANGS:
            locales.add(prefix[1])
        if len(locales) != 1:
            continue
        lang = locales.pop()
        for match in HISTORY.finditer(path.read_text()):
            for key in aliases.get(match[1] or match[2], ()):
                hits[key, lang].add(str(path))
    return hits


def migrated_inventory(paths, sources):
    """Separate mapped translations from retired or unrecognized IDs for review."""
    mapped = defaultdict(list)
    unmapped = defaultdict(list)
    for path in sorted(paths):
        for key, body, line in entries(path):
            location = f"{path}:{line}"
            if key not in sources:
                unmapped[key].append(location)
            else:
                mapped[key, path.parts[1]].append(location)
    return mapped, unmapped


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--snapshot", action="store_true", help="refresh the Markdown table")
    args = parser.parse_args()
    sources = {}
    aliases = defaultdict(set)
    for path in sorted(Path(DEFINITIONS_DIR).glob("*.md")):
        for key, body, line in entries(path):
            if key in sources:
                raise ValueError(f"Duplicate English ID {key}")
            sources[key] = (path, digest(body), line)
            for anchor in ANCHOR.findall(body):
                aliases[anchor].add(key)
    prior = historical(aliases)
    migrated, unmapped = migrated_inventory(
        Path("translations").glob("*/definitions/*.md"), sources
    )
    baseline = json.loads((HERE / "migration.json").read_text())
    records = json.loads((HERE / "coverage.json").read_text())
    rows = []
    table = ["# Chapter Three draft coverage", "",
             "See [status meanings and refresh instructions](README.md).", "",
             "| Source | ID | " + " | ".join(LANGS) + " |",
             "|---|---|" + "---|" * len(LANGS)]
    for key, (path, sha, line) in sources.items():
        cells = []
        for lang in LANGS:
            candidates = migrated[key, lang]
            old = sorted(prior[key, lang])
            rec = records.get(key, {}).get(lang)
            status = "candidate" if candidates or old else "missing"
            pin = baseline.get(key, "") if candidates else ""
            draft = ""
            if rec:
                pin = rec["source_sha256"]
                draft = HERE / rec["draft"]
                status = rec["status"]
                if status not in ("partial", "awaiting review", "current"):
                    raise ValueError(status)
                if not draft.exists() or digest(draft.read_text()) != rec["draft_sha256"]:
                    status = "check draft"
            if pin and pin != sha:
                status = "changed"
            cells.append({"candidate":"?", "missing":"–", "partial":"P",
                          "awaiting review":"R", "current":"✓", "check draft":"!",
                          "changed":"Δ"}[status])
            rows.append((key, lang, status, path, line, sha, pin, draft,
                         " | ".join(candidates), " | ".join(old)))
        table.append(f"| [{path.stem}](../../../{path}#L{line}) | {key} | " +
                     " | ".join(cells) + " |")
    obsolete = records.keys() - sources.keys()
    if obsolete:
        raise ValueError(f"Reconcile retired draft IDs {sorted(obsolete)}")
    retired_pins = baseline.keys() - sources.keys()
    if retired_pins:
        table.extend(["", "## Retired migration pins", "",
                      "These historical pins have no current English ID.", ""])
        for key in sorted(retired_pins):
            table.append(f"- `{key}` — `{baseline[key]}`")
        print(f"Retired migration pins: {len(retired_pins)}", file=sys.stderr)
    if unmapped:
        table.extend(["", "## Unmapped migrated IDs", "",
                      "These entries have no current English ID and need manual reconciliation.", ""])
        for key, locations in sorted(unmapped.items()):
            for location in locations:
                table.append(f"- `{key}` in `{location}`")
                rows.append((key, Path(location.split(":", 1)[0]).parts[1], "unmapped",
                             "", "", "", "", "", location, ""))
        print(f"Unmapped migrated IDs: {len(unmapped)}", file=sys.stderr)
    print(Counter(row[2] for row in rows), file=sys.stderr)
    if args.snapshot:
        (HERE / "progress.md").write_text("\n".join(table) + "\n")
    else:
        writer = csv.writer(sys.stdout)
        writer.writerow("id locale status source line sha256 pin draft migrated historical".split())
        writer.writerows(rows)


if __name__ == "__main__":
    main()

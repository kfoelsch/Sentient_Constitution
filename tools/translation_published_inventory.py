#!/usr/bin/env python3
"""Plan published translation remapping from recorded English source pins.

The review manifest supplies candidate historical source locations. A pin is
usable only when the Git blob matches its recorded hash. Output is JSON Lines.
No translation or review metadata is modified.
"""
from __future__ import annotations

from corpus_paths import numbered_subcore_paths

import argparse
from collections import Counter
from functools import lru_cache
import hashlib
import json
from pathlib import Path
import re
import subprocess

from translation_remap import ROOT, match_sections, sections


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def source_blob(revision: str, name: str) -> bytes | None:
    # Restrict Git object expressions to a full commit ID and a root source file.
    if not re.fullmatch(r"[0-9a-f]{40}", revision or ""):
        return None
    if not re.fullmatch(r"(?:core|subcore)_[\w.\-]+\.md", name or ""):
        return None
    proc = subprocess.run(["git", "show", f"{revision}:{name}"], cwd=ROOT,
                          stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    return proc.stdout if proc.returncode == 0 else None


class HistoricalSources:
    """Recover a renamed source only by an exact SHA-256 match at its pin."""

    def __init__(self, history=None):
        self.indexes = {}
        self.history = history or {}

    @lru_cache(maxsize=None)
    def resolve(self, revision: str, name: str, expected: str):
        blob = source_blob(revision, name)
        if blob is not None and digest(blob) == expected:
            return name, blob, "recorded"
        if not re.fullmatch(r"[0-9a-f]{40}", revision or ""):
            return None, None, "source-unavailable"
        if revision not in self.indexes:
            index = {}
            proc = subprocess.run(["git", "ls-tree", "-r", "--name-only", revision],
                                  cwd=ROOT, capture_output=True, text=True)
            if proc.returncode:
                return None, None, "source-unavailable"
            for candidate in proc.stdout.splitlines():
                if "/" in candidate or not re.fullmatch(r"(?:core|subcore)_[\w.\-]+\.md", candidate):
                    continue
                data = source_blob(revision, candidate)
                if data is not None:
                    index.setdefault(digest(data), []).append(candidate)
            self.indexes[revision] = index
        matches = self.indexes[revision].get(expected, [])
        if len(matches) != 1:
            if expected in self.history:
                candidate, blob = self.history[expected]
                return candidate, blob, "recovered-from-history-by-hash"
            return None, None, "source-ambiguous" if matches else "source-pin-unresolved"
        recovered = matches[0]
        return recovered, source_blob(revision, recovered), "recovered-by-hash"


def search_history(wanted: set[str]) -> dict[str, tuple[str, bytes]]:
    """Find exact source hashes in reachable Git blobs without changing refs."""
    listing = subprocess.check_output(["git", "rev-list", "--objects", "--all"],
                                      cwd=ROOT, text=True)
    candidates = []
    for line in listing.splitlines():
        oid, _, name = line.partition(" ")
        if re.fullmatch(r"(?:core|subcore)_[\w.\-]+\.md", name):
            candidates.append((oid, name))
    found = {}
    process = subprocess.Popen(["git", "cat-file", "--batch"], cwd=ROOT,
                               stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    try:
        for oid, name in candidates:
            if len(found) == len(wanted):
                break
            process.stdin.write((oid + "\n").encode())
            process.stdin.flush()
            header = process.stdout.readline().split()
            if len(header) != 3:
                raise RuntimeError("Unexpected Git object response")
            size = int(header[2])
            data = process.stdout.read(size)
            if len(data) != size or process.stdout.read(1) != b"\n":
                raise RuntimeError("Incomplete Git object response")
            if header[1] == b"blob":
                key = digest(data)
                if key in wanted:
                    found[key] = (name, data)
    finally:
        process.stdin.close()
        process.stdout.close()
        process.wait()
    return found


def inventory(records: list[dict], current: list, root: Path = ROOT,
              resolver=None) -> list[dict]:
    resolver = resolver or HistoricalSources().resolve
    cache = {}
    result = []
    for record in records:
        name = record.get("translation_file", "")
        path = (root / name).resolve()
        safe = path.is_relative_to((root / "translations").resolve())
        row = {"translation": name, "locale": record.get("locale"),
               "source": record.get("source_file"), "revision": record.get("source_revision")}
        if not safe or not path.is_file():
            row["status"] = "missing-or-invalid-translation"
            result.append(row)
            continue
        row["translation_pin"] = ("matches" if digest(path.read_bytes()) ==
                                  record.get("translation_sha256") else "changed")
        key = (record.get("source_revision"), record.get("source_file"), record.get("source_sha256"))
        if key not in cache:
            revision, source, expected = key
            historical, blob, resolution = resolver(revision, source, key[2])
            if blob is None:
                cache[key] = {"status": resolution}
            elif digest(blob) != expected:
                cache[key] = {"status": "source-pin-mismatch"}
            else:
                routes = match_sections(sections(historical, blob.decode("utf-8")), current)
                cache[key] = {
                    "status": "review-required",
                    "historical_source": historical,
                    "source_resolution": resolution,
                    "section_status": dict(Counter(route["status"] for route in routes)),
                    "targets": sorted({target["file"] for route in routes for target in route["targets"]}),
                }
        row.update(cache[key])
        result.append(row)
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--locale", help="Limit output to one locale")
    parser.add_argument("--summary", action="store_true", help="Print counts instead of individual rows")
    parser.add_argument("--search-history", action="store_true",
                        help="Search reachable source blobs for unresolved exact hashes")
    parser.add_argument("--group-sources", action="store_true",
                        help="Group locale records by their recorded English source pin")
    parser.add_argument("--section-routes", action="store_true",
                        help="Include section routes in grouped source records")
    args = parser.parse_args()
    if args.section_routes and (not args.group_sources or args.summary):
        parser.error("--section-routes requires --group-sources without --summary")
    manifest = json.loads((ROOT / "translations/review_status.json").read_text(encoding="utf-8"))
    records = manifest["files"]
    if args.locale:
        records = [r for r in records if r.get("locale") == args.locale]
        if not records:
            parser.error("Unknown locale")
    current = []
    for path in sorted([*ROOT.glob("core_*.md"), *numbered_subcore_paths(ROOT)]):
        current.extend(sections(path.relative_to(ROOT).as_posix(), path.read_text(encoding="utf-8")))
    history = {}
    if args.search_history:
        wanted = {r["source_sha256"] for r in records}
        history = search_history(wanted)
    resolver = HistoricalSources(history).resolve
    rows = inventory(records, current, resolver=resolver)
    if args.summary:
        print(json.dumps({"records": len(rows), "status": dict(Counter(r["status"] for r in rows)),
                          "translation_pin": dict(Counter(r.get("translation_pin", "unknown") for r in rows))},
                         indent=2))
    elif args.group_sources:
        groups = {}
        for record, row in zip(records, rows):
            key = (record.get("source_revision"), record.get("source_file"),
                   record.get("source_sha256"))
            if key not in groups:
                groups[key] = {k: v for k, v in row.items()
                               if k not in {"translation", "translation_pin", "locale"}}
                groups[key]["source_sha256"] = key[2]
                groups[key]["translations"] = []
                if args.section_routes and row["status"] == "review-required":
                    historical, blob, _ = resolver(*key)
                    groups[key]["sections"] = match_sections(
                        sections(historical, blob.decode("utf-8")), current)
            groups[key]["translations"].append({
                "file": row["translation"], "locale": row["locale"],
                "pin": row.get("translation_pin", "unknown"),
            })
        for group in groups.values():
            print(json.dumps(group, ensure_ascii=False))
    else:
        for row in rows:
            print(json.dumps(row, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

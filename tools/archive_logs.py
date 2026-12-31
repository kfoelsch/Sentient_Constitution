#!/usr/bin/env python3
"""Archive old move-log entries and checked TODO items (MOVE-LOG-ARCHIVE-01).

Move log: keeps the newest ``--keep`` numbered entries (default 50) in
``doc_architecture.md`` and moves the older ones to
``archive/DOC_ARCHITECTURE_MOVES_<first>-<last>_ARCHIVED_<date>.md``, leaving a
``**Historical moves ...**`` pointer line. When a move archive for the same date
already exists, the newly moved entries are appended to it and the file is
renamed to the new range (one set of files per date, as the archive procedure
requires).

TODO: moves every checked item (``- [x]``, with its indented continuation lines)
from ``TODO.md`` to ``archive/TODO_RESOLVED_<date>.md`` and lists the file under
``## Archives`` in ``TODO.md``.

Relative repository links in moved text are prefixed with ``../`` so they still
resolve from ``archive/``. Nothing is deleted without being archived first, and
no wording is changed. Run with ``--check`` to report without writing.
"""
from __future__ import annotations

import argparse
import datetime as dt
import re
import subprocess
import sys
from pathlib import Path

DOC = "doc_architecture.md"
TODO = "TODO.md"
NEXT_FILE = "**Next file:** [README.md](README.md)"

UNITS = {
    "zero": 0, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6,
    "seven": 7, "eight": 8, "nine": 9, "ten": 10, "eleven": 11, "twelve": 12,
    "thirteen": 13, "fourteen": 14, "fifteen": 15, "sixteen": 16,
    "seventeen": 17, "eighteen": 18, "nineteen": 19, "twenty": 20,
    "thirty": 30, "forty": 40, "fifty": 50, "sixty": 60, "seventy": 70,
    "eighty": 80, "ninety": 90,
}
ORDINALS = {
    "first": "one", "second": "two", "third": "three", "fourth": "four",
    "fifth": "five", "sixth": "six", "seventh": "seven", "eighth": "eight",
    "ninth": "nine", "tenth": "ten", "eleventh": "eleven", "twelfth": "twelve",
    "thirteenth": "thirteen", "fourteenth": "fourteen", "fifteenth": "fifteen",
    "sixteenth": "sixteen", "seventeenth": "seventeen",
    "eighteenth": "eighteen", "nineteenth": "nineteen", "twentieth": "twenty",
    "thirtieth": "thirty", "fortieth": "forty", "fiftieth": "fifty",
    "sixtieth": "sixty", "seventieth": "seventy", "eightieth": "eighty",
    "ninetieth": "ninety", "hundredth": "hundred", "thousandth": "thousand",
}
ENTRY_RE = re.compile(r"^\*\*([A-Z][a-z]+(?:[ -][a-z]+)*?) move \(")
POINTER_RE = re.compile(r"^\*\*Historical moves ")
LINK_RE = re.compile(r"\]\((?!https?:|mailto:|#|\.\./|/)([^)\s]+)\)")


def words_to_int(text: str) -> int | None:
    """Turn 'One thousand five hundred and seventy-second' into 1572."""
    words = re.split(r"[ -]+", text.lower())
    words = [ORDINALS.get(w, w) for w in words if w != "and"]
    total, current = 0, 0
    for w in words:
        if w in UNITS:
            current += UNITS[w]
        elif w == "hundred":
            current = (current or 1) * 100
        elif w == "thousand":
            total += (current or 1) * 1000
            current = 0
        else:
            return None
    return total + current


def relink(text: str) -> str:
    return LINK_RE.sub(lambda m: "](../" + m.group(1) + ")", text)


def base_commit(root: Path) -> str:
    try:
        out = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=root,
                             capture_output=True, text=True, check=True)
        return out.stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return "unknown"


def split_entries(lines: list[str]):
    """Return (start, end, number) for each move entry, in file order."""
    starts = [i for i, l in enumerate(lines) if ENTRY_RE.match(l)]
    entries = []
    for k, s in enumerate(starts):
        end = starts[k + 1] if k + 1 < len(starts) else len(lines)
        for j in range(s + 1, end):
            if lines[j].startswith(NEXT_FILE) or POINTER_RE.match(lines[j]):
                end = j
                break
        entries.append((s, end, words_to_int(ENTRY_RE.match(lines[s]).group(1))))
    return entries


def archive_moves(root: Path, keep: int, date: str, write: bool) -> str | None:
    doc = root / DOC
    lines = doc.read_text(encoding="utf-8").split("\n")
    entries = split_entries(lines)
    if len(entries) <= keep:
        return None
    old = entries[: len(entries) - keep]
    first_line, last_line = old[0][0], old[-1][1]
    # Only archive a contiguous block: stop at anything that is not an entry.
    block = lines[first_line:last_line]
    nums = [n for _, _, n in old if n is not None]
    lo, hi = min(nums), max(nums)
    open_hits = [n for s, e, n in old
                 if re.search(r"\b(not done|still open|remains open|pending)\b",
                              " ".join(lines[s:e]), re.I)]

    arch_dir = root / "archive"
    same_day = sorted(arch_dir.glob(f"DOC_ARCHITECTURE_MOVES_*_ARCHIVED_{date}.md"))
    body = relink("\n".join(block).strip("\n"))
    old_name = None
    if same_day:
        prev = same_day[-1]
        old_name = prev.name
        m = re.match(r"DOC_ARCHITECTURE_MOVES_(\d+)-(\d+)_", prev.name)
        lo = min(lo, int(m.group(1)))
        text = prev.read_text(encoding="utf-8").rstrip("\n") + "\n\n" + body + "\n"
        text = re.sub(r"^# Archived doc_architecture move history: moves \S+",
                      f"# Archived doc_architecture move history: moves {lo}–{hi}", text, count=1)
    else:
        text = (f"# Archived doc_architecture move history: moves {lo}–{hi}\n\n"
                f"Archived on {date} by `tools/archive_logs.py` (MOVE-LOG-ARCHIVE-01). "
                "Links are relative to this folder.\n\n---\n\n" + body + "\n")
    new_name = f"DOC_ARCHITECTURE_MOVES_{lo}-{hi}_ARCHIVED_{date}.md"
    pointer = (f"**Historical moves {lo}–{hi}:** Archived {date} in "
               f"[archive/{new_name}](archive/{new_name}) (base commit `{base_commit(root)}`). "
               "Entries retain their original wording.")

    rest = lines[:first_line] + lines[last_line:]
    if old_name:
        rest = [pointer if (POINTER_RE.match(l) and old_name in l) else l for l in rest]
    else:
        ptrs = [i for i, l in enumerate(rest[:first_line]) if POINTER_RE.match(l)]
        at = ptrs[-1] + 1 if ptrs else first_line
        rest[at:at] = ["", pointer]
    out = re.sub(r"\n{3,}", "\n\n", "\n".join(rest))

    msg = f"move log: archived moves {min(nums)}–{hi} to archive/{new_name}; {keep} entries kept"
    if open_hits:
        msg += f"\n  check for open work (wording matched): moves {', '.join(map(str, open_hits))}"
    if write:
        (arch_dir / new_name).write_text(text, encoding="utf-8")
        # A merge can bring back an earlier copy of the day's archive. Drop it once the new file holds every line.
        held = set(text.split("\n"))
        for copy in same_day:
            if copy.name not in (old_name, new_name) and held.issuperset(copy.read_text(encoding="utf-8").split("\n")[1:]):
                copy.unlink()
        if old_name and old_name != new_name:
            (arch_dir / old_name).unlink()
            for rel in (DOC, TODO, "project/MEMLOG.md"):
                p = root / rel
                if p.exists() and rel != DOC:
                    p.write_text(p.read_text(encoding="utf-8").replace(old_name, new_name), encoding="utf-8")
            out = out.replace(old_name, new_name)
        doc.write_text(out, encoding="utf-8")
    return msg


def archive_todo(root: Path, date: str, write: bool) -> str | None:
    todo = root / TODO
    lines = todo.read_text(encoding="utf-8").split("\n")
    moved, keep_lines, i = [], [], 0
    archives_at = next((k for k, l in enumerate(lines) if l.strip() == "## Archives"), len(lines))
    while i < len(lines):
        l = lines[i]
        if i < archives_at and re.match(r"^\s*- \[[xX]\] ", l):
            ind = len(l) - len(l.lstrip())
            item = [l]
            i += 1
            while i < len(lines) and lines[i].strip() and (len(lines[i]) - len(lines[i].lstrip())) > ind:
                item.append(lines[i])
                i += 1
            moved.append("\n".join(item))
            continue
        keep_lines.append(l)
        i += 1
    if not moved:
        return None
    name = f"TODO_RESOLVED_{date}.md"
    path = root / "archive" / name
    block = relink("\n".join(moved))
    if path.exists():
        text = path.read_text(encoding="utf-8").rstrip("\n") + "\n" + block + "\n"
    else:
        text = (f"# Resolved TODO items, {date}\n\nMoved from `TODO.md` by `tools/archive_logs.py` "
                f"(base commit `{base_commit(root)}`). Links are relative to this folder.\n\n" + block + "\n")
    out = "\n".join(keep_lines)
    entry = f"- **{date} resolved TODO items:** [archive/{name}](archive/{name})"
    if f"archive/{name}" not in out:
        out = out.replace("## Archives\n\n", "## Archives\n\n" + entry + "\n", 1)
    out = re.sub(r"\n{3,}", "\n\n", out)
    if write:
        path.write_text(text, encoding="utf-8")
        todo.write_text(out, encoding="utf-8")
    return f"TODO: archived {len(moved)} checked item(s) to archive/{name}"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--root", default=".")
    ap.add_argument("--keep", type=int, default=50, help="move-log entries to keep (default 50)")
    ap.add_argument("--date", default=dt.date.today().isoformat())
    ap.add_argument("--check", action="store_true", help="report only; exit 1 if anything is due")
    a = ap.parse_args()
    root = Path(a.root).resolve()
    msgs = [m for m in (archive_moves(root, a.keep, a.date, not a.check),
                        archive_todo(root, a.date, not a.check)) if m]
    for m in msgs:
        print(("DUE: " if a.check else "") + m)
    if not msgs:
        print(f"archive-logs: nothing to archive (move log within {a.keep} entries; no checked TODO items)")
    return 1 if (a.check and msgs) else 0


if __name__ == "__main__":
    sys.exit(main())

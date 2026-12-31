#!/usr/bin/env python3
"""Require a visible, binding owner line in every corpus file.

Rules: **OWNER-OPENING-01** (core and subcore files), **OWNER-OPENING-02**
(pre-section-1 chapter openings), **OWNER-OPENING-04** (no restated claim), **OWNER-OPENING-03** (``definitions/*.md``
files), and **NAV-IMPL-SUBFILE-01** (CJS, CS, CI, and CF subfiles) in
``doc_architecture.md``.

Core and subcore files
    The first lines outside a collapsed ``<details>`` widget carry one claim:

    * ``Chapter <N>[, Part <X> | , <band or leg>] is the constitutional owner of
      **<domain>**`` (``The Preamble is …`` for the Preamble); or
    * for an illustration or vignette file that adds no rule, a line that
      says it ``owns no rule``.

    The claim sits before the first ``*In plain terms:*`` gloss and before the
    first section heading, names the chapter the file name says it is (and the
    Part letter, when the file name has one), and does not end in "where
    material".

Adopted-implementation subfiles (``corpus_*/*.md``)
    A visible line ``This file is the <layer> implementation home for **<ID>**
    (*<name>*)`` before the first ``##`` heading. The layer word and the ID
    prefix match the folder, and every ID in the first sentence is a heading ID
    in the same file.

Chapter openings before section 1 (``core_*.md`` and ``subcore_*.md``)
    **OWNER-OPENING-02**: in a file that has a ``### 1.`` heading, the only
    visible text before that heading is ownership/front matter: the ``#``
    title, anchors, an optional ``*Non-operative subtitle:*`` line, collapsed
    widgets, ``<br>``, ``---``, ``Part`` headings, HTML comments, and the owner
    paragraph (with a list directly under it). Anything else, including an
    ``*In plain terms:*`` gloss, belongs inside section 1 or later. The
    Preamble is exempt (``PRE_S1_EXEMPT``): its opening text is binding prose.

Restated claims (``core_*.md`` and ``subcore_*.md``)
    **OWNER-OPENING-04**: the owner claim is stated once. A later line that
    names the same owner and repeats "is the constitutional owner of" (for
    example a ``**Role:**`` paragraph in section 1) fails; the paragraph keeps
    only its other text (``**Role:** Where it sits:``).

Placement is never grandfathered (``core_*.md`` and ``subcore_*.md``)
    A claim that sits inside section 1, or after the first gloss, fails in
    every file. The ``owner_parity`` baseline may hold only two kinds of older
    finding: a subcore file with no claim yet (``MISSING_CLAIM``), and "this
    chapter" used for a subcore.

Institution files (``subcore_07.*.md``)
    The Chapter Seven offices and their requirements (Subcore 7-A) are never
    grandfathered by the baseline: every OWNER-OPENING-01 finding in them
    fails the gate.

Both
    No two files claim the same ID (and Part letter). A claim that sits only in
    a collapsed widget does not count.

Two implementation files state their role another way and are listed in
``IMPL_EXEMPT`` with the reason.
"""

from __future__ import annotations

from corpus_paths import JOINT_STRUCTURE_DIR, FORUM_DIR

from corpus_paths import (DEFINITIONS_DIR, FORUM_DIR, INSTITUTIONS_DIR, JOINT_STRUCTURE_DIR, SYSTEMS_DIR, is_numbered_subcore, numbered_subcore_paths)

import argparse
import audit_baseline
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

CHAPTER_WORDS = {
    0: "Preamble", 1: "One", 2: "Two", 3: "Three", 4: "Four", 5: "Five", 6: "Six",
    7: "Seven", 8: "Eight", 9: "Nine", 10: "Ten", 11: "Eleven", 12: "Twelve",
    13: "Thirteen", 14: "Fourteen", 15: "Fifteen", 16: "Sixteen",
    17: "Seventeen", 18: "Eighteen", 19: "Nineteen", 20: "Twenty", 21: "Twenty-One", 22: "Twenty-Two", 23: "Twenty-Three", 24: "Twenty-Four", 25: "Twenty-Five", 26: "Twenty-Six", 27: "Twenty-Seven", 28: "Twenty-Eight", 29: "Twenty-Nine", 30: "Thirty", 31: "Thirty-One",
}

# Files that add no rule: they must say so instead of claiming ownership.
# None at present: the Chapter Ten application vignettes moved to CJS-14.105.
CORE_NON_OWNER: set[str] = set()
# Chapter Four Part A carries the chapter-level claim and does not name "Part A".
CORE_PART_OPTIONAL = {"core_04.000_rights_part_a.md"}

LAYERS = {
    FORUM_DIR: ("forum", "CF"),
    INSTITUTIONS_DIR: ("institutional", "CI"),
    SYSTEMS_DIR: ("systems", "CS"),
    JOINT_STRUCTURE_DIR: ("joint-structure", "CJS"),
}

# path -> (regex a visible line must match, why the standard sentence is not used)
IMPL_EXEMPT = {
    f"{JOINT_STRUCTURE_DIR}/cjs_reader_guide.md": (
        r"reader guidance only",
        "reader guide: says it adds no duty",
    ),
    f"{FORUM_DIR}/cf_15.475_sentience_status_record.md": (
        r"^This file is the designated implementation text for ",
        "Chapter Three's definition names it the designated implementation text",
    ),
}

OWNER_RE = re.compile(r"\bis the constitutional owner of\b")
NON_OWNER_RE = re.compile(r"\bowns? no rule\b")
IMPL_RE = re.compile(
    r"^This file is the ([a-z\-]+) implementation home for (.*)$"
)
GLOSS_RE = re.compile(r"^\*In plain terms")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*)$")
PART_HEADING_RE = re.compile(r"^#{2,6}\s+Part [A-Z]\b")
ID_RE = re.compile(r"\b(CF|CI|CS|CJS)-\d+(?:\.\d+)*\b")
LINK_TARGET_RE = re.compile(r"\]\([^)]*\)")


def visible_lines(text: str) -> list[tuple[int, str]]:
    """Lines outside collapsed ``<details>`` widgets, as (1-based number, text)."""
    out: list[tuple[int, str]] = []
    depth = 0
    for number, raw in enumerate(text.splitlines(), start=1):
        stripped = raw.strip()
        if stripped.startswith("<details"):
            depth += 1
            continue
        if stripped.startswith("</details"):
            depth = max(0, depth - 1)
            continue
        if depth == 0:
            out.append((number, raw))
    return out


def first_stop(vis: list[tuple[int, str]]) -> int:
    """Line number of the first gloss or section heading (the claim must come first)."""
    for number, raw in vis:
        line = raw.strip()
        if GLOSS_RE.match(line):
            return number
        m = HEADING_RE.match(line)
        if m and len(m.group(1)) >= 2 and not PART_HEADING_RE.match(line):
            return number
    return 10**9


def strip_markup(line: str) -> str:
    return line.replace("**", "").replace("*", "")


LABEL_RE = re.compile(r"^(?:\*\*[A-Z][A-Za-z -]*:\*\*\s*)")
CLAIM_HEAD_RE = re.compile(
    r"^(The Preamble|Chapter [A-Za-z-]+(?:, Part [A-Z],?)?|Subcore \d+-[A-Z]+|(?:Public )?[A-Z][A-Za-z -]* Office)\s+is the constitutional owner of\b"
)


def claim_head(line: str) -> str | None:
    """The owner named by a claim line ('Subcore 7-C'), after a run-in label and link markup."""
    plain = LABEL_RE.sub("", line.strip())
    plain = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", plain)
    plain = strip_markup(plain).strip()
    m = CLAIM_HEAD_RE.match(plain)
    return m.group(1).rstrip(",") if m else None


def chapter_and_part(name: str, text: str = "") -> tuple[int | None, str | None]:
    m = re.match(r"core_(\d\d)\.\d{3}(?:_([a-e])_|_rights_part_([a-e])\b)?", name)
    if not m:
        # Keep the helper useful for legacy-format audit fixtures and archived samples.
        m = re.match(r"core_(\d\d)(?:_([a-e])_|_rights_part_([a-e])\b)?", name)
    if not m:
        return None, None
    part = m.group(2) or m.group(3)
    if part is None:
        # The live file heading owns its current Part. Registry original_file is
        # historical and may predate later splits or moves of the same file.
        heading = re.search(r"^#\s+CHAPTER\s+(\d+),\s*PART\s+([A-Z])\b", text, re.I | re.M)
        if heading and int(heading.group(1)) == int(m.group(1)):
            part = heading.group(2)
    if part is None:
        registry = ROOT / "tools/architecture/chapter_numbers.json"
        if registry.is_file():
            try:
                rows = json.loads(registry.read_text(encoding="utf-8"))["chapters"]
                row = next((r for r in rows if r.get("destination_file") == name), None)
                original = row.get("original_file", "") if row else ""
                original_match = re.match(r"core_(\d+)_([a-e])_", original)
                # The original file's letter names the Part; the chapter number may have moved since
                # (2026-11-20 renumbering), so only the letter is read.
                part = original_match.group(2) if original_match else None
                if part and sum(1 for r in rows if r.get("core_home") == m.group(1) and r.get("layer") == "CORE") <= 1:
                    part = None  # Parts only where the chapter still has several files (Chapters 2 and 4)
            except (OSError, KeyError, ValueError):
                pass
    return int(m.group(1)), part.upper() if part else None


def check_core(rel: str, text: str, subcore_id: str | None = None) -> list[str]:
    name = Path(rel).name
    vis = visible_lines(text)
    stop = first_stop(vis)
    want_owner = name not in CORE_NON_OWNER
    pattern = OWNER_RE if want_owner else NON_OWNER_RE
    claims = [(n, l) for n, l in vis if pattern.search(l)]
    findings: list[str] = []
    if not claims:
        what = "a visible 'is the constitutional owner of' line" if want_owner else (
            "a visible line saying the file 'owns no rule'")
        return [f"{rel}: OWNER-OPENING-01: needs {what} (a claim inside a collapsed widget does not count)"]
    number, line = claims[0]
    if number > stop:
        findings.append(
            f"{rel}:{number}: OWNER-OPENING-01: the owner line must come before the "
            f"first gloss or section heading (line {stop})"
        )
    if want_owner:
        # Check the raw line before strip_markup hides markup damage: a leftover
        # "Chapter Nine**, is the ..." from a removed "**Part X**" label.
        if line.count("**") % 2:
            findings.append(
                f"{rel}:{number}: OWNER-OPENING-01: unbalanced '**' on the owner line "
                "(a stray bold marker is left over, for example 'Chapter Nine**, is the ...')"
            )
        raw_head = line.split("is the constitutional owner of", 1)[0].strip()
        if re.fullmatch(r"(?:Chapter [A-Za-z-]+|Subcore [0-9]+-[A-Z]+|The Preamble),", strip_markup(raw_head)):
            findings.append(
                f"{rel}:{number}: OWNER-OPENING-01: stray comma before 'is the constitutional owner of' "
                "(write 'Chapter Nine is the ...' when no Part or band is named)"
            )
        plain = strip_markup(line).strip()
        chapter, part = chapter_and_part(name, text)
        if name.startswith("subcore_"):
            head = (subcore_id if subcore_id and subcore_id.endswith(" Office")
                    else f"Subcore {subcore_id}" if subcore_id else "Subcore")
            if not re.match(re.escape(head) + r"(?:\s|,|$)", plain):
                findings.append(f"{rel}:{number}: OWNER-OPENING-01: the line must start '{head}' for {name}")
        elif chapter == 0:
            if not plain.startswith("The Preamble is the constitutional owner of"):
                findings.append(f"{rel}:{number}: OWNER-OPENING-01: the Preamble line must start 'The Preamble is the constitutional owner of'")
        elif chapter is not None:
            head = f"Chapter {CHAPTER_WORDS[chapter]}"
            if not plain.startswith(head):
                findings.append(f"{rel}:{number}: OWNER-OPENING-01: the line must start '{head}' for {name}")
            if part and name not in CORE_PART_OPTIONAL and not re.search(rf"\bPart {part}\b", plain.split(" is the constitutional owner of")[0]):
                findings.append(f"{rel}:{number}: OWNER-OPENING-01: the line must name 'Part {part}' (the file is Part {part})")
        if "where material" in plain.lower():
            findings.append(f"{rel}:{number}: OWNER-OPENING-01: do not append 'where material' to the owner claim")
        tail = [line.split("is the constitutional owner of", 1)[1]]
        later = [l for n, l in vis if n > number]
        for l in later:  # a domain list straight under the line may carry the bold
            if l.strip() and not l.lstrip().startswith("- "):
                break
            tail.append(l)
        if not any("**" in t for t in tail):
            findings.append(f"{rel}:{number}: OWNER-OPENING-01: put the owner domain in bold")
        extra = [n for n, l in vis if OWNER_RE.search(l) and n != number and n < stop]
        if extra:
            findings.append(f"{rel}:{extra[0]}: OWNER-OPENING-01: state the owner claim once at the opening")
        # OWNER-OPENING-04: the opening claim is not repeated later, for
        # example in the §1 **Role:** paragraph ("**Role:** Subcore 7-C is the
        # constitutional owner of ... Where it sits:"). §1 keeps only the rest.
        own_head = claim_head(line)
        for n, l in vis:
            if n != number and own_head and claim_head(l) == own_head:
                findings.append(
                    f"{rel}:{n}: OWNER-OPENING-04: restates the owner claim of line {number}; "
                    "state it once at the opening and keep only the rest of the paragraph "
                    "(for example '**Role:** Where it sits:')"
                )
    return findings


# The institution files (the Chapter Seven Independent Offices and Forums, Subcores 7-A
# to 7-AN) are never grandfathered: their owner line must sit at the opening,
# after the Corpus placement widget and before section 1 (OWNER-OPENING-01).
INSTITUTION_RE = re.compile(r"^subcore_07\.(?:\d{3}|[a-z]+)_")

# The only check_core finding the owner_parity baseline may hold: a subcore
# file that has no claim yet. A claim that exists but is misplaced or malformed
# always fails, so it can never be recorded as accepted.
MISSING_CLAIM = "OWNER-OPENING-01: needs a visible"


PRE_S1_EXEMPT = {"core_00.000_preamble.md"}
S1_RE = re.compile(r"^###\s+(?:<a [^>]*></a>\s*)?1\.\s")
FENCE_RE = re.compile(r"^(```|~~~)")
FRONT_MATTER_RES = [re.compile(p) for p in (
    r"^(?:<a id=\"[^\"]*\"></a>\s*)+$",   # anchors
    r"^# ",                                   # chapter title
    r"^\*Non-operative subtitle:",          # optional subtitle
    r"^<br\s*/?>$",
    r"^-{3,}$",
    r"^#{2,6}\s+Part [A-Z]\b",              # part heading in a part file
    r"^<!--.*-->$",
)]


def check_pre_s1(rel: str, text: str) -> list[str]:
    """OWNER-OPENING-02: only ownership/front matter may sit before section 1."""
    if Path(rel).name in PRE_S1_EXEMPT:
        return []
    vis = visible_lines(text)
    stop = next((n for n, l in vis if S1_RE.match(l.strip())), None)
    if stop is None:
        return []
    findings: list[str] = []
    bad: list[tuple[int, str]] = []
    state = "outside"  # "owner" = in the owner paragraph; "after" = blank line after it
    in_fence = False
    for number, raw in vis:
        if number >= stop:
            break
        line = raw.strip()
        if FENCE_RE.match(line):
            in_fence = not in_fence
            if in_fence:
                findings.append(f"{rel}:{number}: OWNER-OPENING-02: code or chart block before section 1 (line {stop}); move it into section 1 or a widget")
            state = "outside"
            continue
        if in_fence:
            continue
        if not line:
            if state == "owner":
                state = "after"
            continue
        if OWNER_RE.search(line) or NON_OWNER_RE.search(line):
            state = "owner"
            continue
        if state == "owner":
            continue  # same paragraph as the owner claim (for example a sibling-part pointer)
        if state == "after" and (line.startswith("- ") or raw.startswith("  ")):
            continue  # a domain list directly under the owner line
        state = "outside"
        if any(rx.match(line) for rx in FRONT_MATTER_RES):
            continue
        bad.append((number, line))
    if bad:
        number, line = bad[0]
        what = "an *In plain terms* gloss" if GLOSS_RE.match(line) else "non-ownership text"
        snippet = line if len(line) <= 70 else line[:67] + "..."
        more = f" (+{len(bad) - 1} more line(s))" if len(bad) > 1 else ""
        findings.append(
            f"{rel}:{number}: OWNER-OPENING-02: {what} before section 1 (line {stop}){more}; "
            f"only the owner line and front matter may come first: {snippet}"
        )
    return findings


def chapter_files(root: Path) -> list[str]:
    return sorted(
        p.relative_to(root).as_posix() for p in [*root.glob("core_*.md"), *numbered_subcore_paths(root), *(root / DEFINITIONS_DIR).glob("*.md")]
        if p.is_file() and not re.search(r" \d+\.md$", p.name)
    )


def first_sentence(rest: str) -> str:
    rest = LINK_TARGET_RE.sub("]", rest)
    cut = rest.find(". ")
    return rest if cut < 0 else rest[: cut + 1]


def heading_texts(text: str) -> list[str]:
    return [m.group(2) for l in text.splitlines() if (m := HEADING_RE.match(l))]


def id_in_headings(id_: str, headings: list[str]) -> bool:
    pat = re.compile(rf"(?<![\w.]){re.escape(id_)}(?![\w]|\.\d)")
    return any(pat.search(h) for h in headings)


def check_impl(rel: str, text: str) -> tuple[list[str], list[tuple[str, str | None]]]:
    """Return (findings, claim keys)."""
    folder = rel.split("/", 1)[0]
    layer_word, prefix = LAYERS[folder]
    vis = visible_lines(text)
    if rel in IMPL_EXEMPT:
        rx, _why = IMPL_EXEMPT[rel]
        if not any(re.search(rx, l) for _n, l in vis):
            return [f"{rel}: NAV-IMPL-SUBFILE-01: exempt file lost its role sentence (/{rx}/)"], []
        return [], []
    stop = 10**9
    for number, raw in vis:
        m = HEADING_RE.match(raw.strip())
        if m and len(m.group(1)) >= 2:
            stop = number
            break
    hit = next(((n, IMPL_RE.match(l.strip())) for n, l in vis if IMPL_RE.match(l.strip())), None)
    if not hit:
        return [f"{rel}: NAV-IMPL-SUBFILE-01: needs a visible 'This file is the {layer_word} implementation home for **{prefix}-…**' sentence"], []
    number, m = hit
    findings: list[str] = []
    if number > stop:
        findings.append(f"{rel}:{number}: NAV-IMPL-SUBFILE-01: the owner sentence must come before the first '##' heading (line {stop})")
    if m.group(1) != layer_word:
        findings.append(f"{rel}:{number}: NAV-IMPL-SUBFILE-01: layer word is '{m.group(1)}'; the folder is the {layer_word} layer")
    sentence = first_sentence(m.group(2))
    # The opening sentence may describe related files after naming this file's
    # owner. Only its first identifier is the ownership claim; subsequent IDs
    # in that sentence are contextual references, not duplicate file claims.
    ids = sorted(set(mm.group(0) for mm in ID_RE.finditer(sentence)))
    ids = ids[:1]
    if not ids:
        findings.append(f"{rel}:{number}: NAV-IMPL-SUBFILE-01: the sentence names no {prefix}-ID")
    headings = heading_texts(text)
    for id_ in ids:
        if not id_.startswith(prefix + "-"):
            findings.append(f"{rel}:{number}: NAV-IMPL-SUBFILE-01: {id_} is not a {prefix} ID")
        elif not id_in_headings(id_, headings):
            findings.append(f"{rel}:{number}: NAV-IMPL-SUBFILE-01: the sentence claims {id_}, which is not a heading in this file")
    pm = re.search(r"\bPart ([A-Z])\b", strip_markup(sentence))
    part = pm.group(1) if pm else None
    return findings, [(i, part) for i in ids]


def core_files(root: Path) -> list[str]:
    return sorted(
        p.name for p in root.glob("core_*.md")
        if p.is_file() and not re.search(r" \d+\.md$", p.name)
    )


def impl_files(root: Path) -> list[str]:
    out: list[str] = []
    for folder in LAYERS:
        base = root / folder
        if base.is_dir():
            out += [p.relative_to(root).as_posix() for p in sorted(base.glob("*.md"))
                    if not re.search(r" \d+\.md$", p.name)]
    return out


def definition_files(root: Path) -> list[str]:
    base = root / DEFINITIONS_DIR
    if not base.is_dir():
        return []
    return [
        p.relative_to(root).as_posix()
        for p in sorted(base.glob("*.md"))
        if p.is_file() and not re.search(r" \d+\.md$", p.name)
    ]


DEF_OWNER_RE = re.compile(
    r"^This file is the constitutional owner of definitions on \*\*[^*]+\*\* under "
)
APEX_OWNER_RE = re.compile(r"\bis the constitutional owner of\b")


def check_definition(rel: str, text: str) -> list[str]:
    """OWNER-OPENING-03: every definitions/*.md file must open with a visible ownership statement."""
    vis = visible_lines(text)
    name = Path(rel).name
    if name.startswith(("apex_", "subcore_03.apex_")):
        claim = next((n for n, line in vis if APEX_OWNER_RE.search(line)), None)
        if claim is None:
            return [
                f"{rel}: OWNER-OPENING-03: apex definition file needs a visible "
                f"'is the constitutional owner of' statement outside collapsed widgets"
            ]
        stop = first_stop(vis)
        if claim > stop:
            return [
                f"{rel}:{claim}: OWNER-OPENING-03: the ownership statement must come before "
                f"the first gloss or section heading (line {stop})"
            ]
        return []
    stop = len(text.splitlines()) + 1
    for number, raw in vis:
        m = HEADING_RE.match(raw.strip())
        if m and len(m.group(1)) >= 2:
            stop = number
            break
    hit = next(((n, line) for n, line in vis if DEF_OWNER_RE.match(line.strip())), None)
    if not hit:
        return [
            f"{rel}: OWNER-OPENING-03: needs a visible "
            f"'This file is the constitutional owner of definitions on **<topic>** under [Chapter Three](...)' "
            f"statement before the first section heading"
        ]
    number, _line = hit
    if number > stop:
        return [
            f"{rel}:{number}: OWNER-OPENING-03: the ownership statement must come before "
            f"the first section heading (line {stop})"
        ]
    return []


def subcore_ids(root: Path) -> dict[str, str]:
    registry = root / "tools/architecture/chapter_numbers.json"
    if not registry.is_file():
        return {}
    return {row["destination_file"]: row.get("office_title") or row["display_id"][1:]
            for row in json.loads(registry.read_text(encoding="utf-8"))["chapters"]
            if row.get("layer") == "SUBCORE" and (row.get("office_title") or row.get("display_id", "").startswith("S"))}


def audit(root: Path, *, shrink: bool = False) -> list[str]:
    findings: list[str] = []
    ids = subcore_ids(root)
    added = []
    for rel in chapter_files(root):
        text = (root / rel).read_text(encoding="utf-8")
        findings += check_pre_s1(rel, text)
        if not (rel.startswith("core_") or is_numbered_subcore(rel)):
            continue
        subcore = is_numbered_subcore(rel)
        institution = bool(INSTITUTION_RE.match(Path(rel).name))
        for message in check_core(rel, text, ids.get(rel)):
            if subcore and not institution and MISSING_CLAIM in message:
                signature = re.sub(r"\(line \d+\)", "", message.split("OWNER-OPENING-01: ")[-1])
                added.append((rel, signature, message))
            else:
                findings.append(message)
        wrong, right = ("chapter", "Subcore") if subcore else ("subcore", "chapter")
        for n, line in enumerate(text.splitlines(), 1):
            prose = re.sub(r"\x60[^\x60]*\x60", "", line)
            if re.search(rf"\bthis {wrong}\b", prose, re.I):
                added.append((rel, line, f"{rel}:{n}: OWNER-OPENING-01: use 'this {right}' for self-reference"))
    findings += audit_baseline.check_messages(root, "owner_parity", added, rule="OWNER-OPENING-01", shrink=shrink)
    for rel in definition_files(root):
        findings += check_definition(rel, (root / rel).read_text(encoding="utf-8"))
    claims: dict[tuple[str, str | None], list[str]] = {}
    for rel in impl_files(root):
        f, keys = check_impl(rel, (root / rel).read_text(encoding="utf-8"))
        findings += f
        for key in keys:
            claims.setdefault(key, []).append(rel)
    for (id_, part), files in sorted(claims.items(), key=lambda kv: (kv[0][0], kv[0][1] or "")):
        if len(files) > 1:
            label = f"{id_}, Part {part}" if part else id_
            findings.append(
                f"NAV-IMPL-SUBFILE-01: {label} is claimed by {len(files)} files "
                f"({', '.join(files)}); each family number has one home"
            )
    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--write-baseline", action="store_true")
    args = parser.parse_args()
    root = args.root.resolve()
    findings = audit(root, shrink=args.write_baseline)
    if findings:
        print(f"FAIL: OWNER-LINE audit — {len(findings)} problem(s).")
        for line in findings:
            print(f"  {line}")
        return 2
    print(
        f"PASS: owner lines — {len(core_files(root))} core files, {len(subcore_ids(root))} subcores, "
        f"{len(definition_files(root))} definition files and {len(impl_files(root))} implementation files. "
        f"{len(audit_baseline.load(root, 'owner_parity'))} legacy findings."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())

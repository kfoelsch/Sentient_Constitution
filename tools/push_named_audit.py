#!/usr/bin/env python3
"""Catch a numbered Adoption Transition push cited without its name in parentheses.

Rule ID: PUSH-NAMED-01

Subcore 4-G sets five numbered pushes for an Adoption Transition. A bare "Push 3" tells
the reader nothing, so every numbered push carries its name in a parenthetical right
after the number:

    **Push 3** (*Build Constitutional Public Institutions*)

The names are the Subcore 4-G section headings ("### 6. Push 3: Build Constitutional
Public Institutions"). The audit reads them from the headings, so a renamed heading
makes every old name fail, and the names cannot drift from the source.

Accepted forms:

* ``Push N (*Name*)`` in prose, with or without bold on the number. Inside a sentence
  that is already italic, the name has no italic markers of its own.
* ``Push N: Name`` in a heading, a link label, or a chart label.

Failing forms:

* a number with no name;
* a number whose parenthetical or label holds anything other than the exact name; and
* a grouped number ("Pushes 1, 3, and 4"), which must name each push separately.

The audit reads each line (AUDIT-SCOPE-01) of every corpus file, including charts.

Not matched: the words without a number ("all five pushes"), the verb "push", inline
code, link targets, chart colors and links, and ``doc_architecture.md`` (its dated move
log keeps the wording each move used).

The audit also fails when Subcore 4-G does not give exactly one heading for each of
Pushes 1 to 5.

Fix: add the name, or run ``python3 tools/push_named_audit.py --fix`` to insert it after
every number that has neither a parenthetical nor a label. Grouped numbers and wrong
names are left for a hand edit. There is no baseline.
"""

from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

_TOOLS = Path(__file__).resolve().parent
if str(_TOOLS) not in sys.path:
    sys.path.insert(0, str(_TOOLS))

from corpus_paths import binding_corpus_scope  # noqa: E402
from lexical_vocabulary_audit import _mask_inline_code_and_link_targets  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
RULE = "PUSH-NAMED-01"
EXEMPT = frozenset({"doc_architecture.md"})  # its dated move log keeps the wording each move used
SOURCE_FILE = "subcore_04.070_adoption_transition_architecture.md"
PUSH_NUMBERS = (1, 2, 3, 4, 5)

_HEADING = re.compile(r"^#{2,6}\s+\d+\.\s+Push\s+(\d+):\s+(.+?)\s*$", re.MULTILINE)
_REF = re.compile(r"\b(?P<word>Push(?:es)?)\s+\*{0,2}(?P<num>\d+)\b\*{0,2}(?P<colon>:\*{0,2}(?=\s*\S))?", re.IGNORECASE)
_VERB = re.compile(r"\b(?:to|would|will|could|can|may|must|cannot|not)\s+$", re.IGNORECASE)


@dataclass(frozen=True)
class Finding:
    file: str
    line: int
    phrase: str
    reason: str
    fixable: bool


def source_names(text: str) -> tuple[dict[int, str], list[str]]:
    """Return the push names in the Subcore 4-G headings, and any problem with them."""
    names: dict[int, str] = {}
    problems: list[str] = []
    for num, name in _HEADING.findall(text):
        n = int(num)
        if n in names:
            problems.append(f"Push {n} has more than one heading")
        elif n not in PUSH_NUMBERS:
            problems.append(f"Push {n} is outside 1 to 5")
        else:
            names[n] = name
    problems += [f"Push {n} has no heading" for n in PUSH_NUMBERS if n not in names]
    return names, problems


def _is_verb(match: re.Match[str], before: str) -> bool:
    """True for the ordinary verb ("would push 2 receivers over their thresholds")."""
    return match.group("word").islower() and bool(_VERB.search(before))


def _check(match: re.Match[str], masked: str, names: dict[int, str]) -> tuple[str, bool] | None:
    """Return (reason, fixable) for a reference that fails, or None."""
    if match.group("word").lower() == "pushes":
        return "grouped push numbers: name each push separately", False
    n = int(match.group("num"))
    if n not in names:
        return f"there is no Push {n}", False
    tail = masked[match.end() :]
    name = re.escape(names[n])
    want = f"Push {n} (*{names[n]}*)"
    if match.group("colon"):
        # The label ends at the end of the line, a line break, or a closing bracket or quote.
        if re.match(rf"\s*{name}\s*(?:$|<br|[\]\"|*])", tail):
            return None
        return f"label does not give the exact name: write 'Push {n}: {names[n]}'", False
    if re.match(rf"\s*\(\*?{name}\*?\)", tail):
        return None
    if re.match(r"\s*\(", tail):
        return f"parenthetical is not the exact name: write '{want}'", False
    return f"no name in parentheses: write '{want}'", True


def refs_in_line(raw: str, names: dict[int, str]) -> list[tuple[re.Match[str], str, bool]]:
    masked = _mask_inline_code_and_link_targets(raw)
    out = []
    for match in _REF.finditer(masked):
        if _is_verb(match, masked[: match.start()]):
            continue
        result = _check(match, masked, names)
        if result:
            out.append((match, *result))
    return out


def scan_text(rel_path: str, text: str, names: dict[int, str]) -> list[Finding]:
    if rel_path in EXEMPT:
        return []
    return [
        Finding(rel_path, idx, match.group(0).strip(), reason, fixable)
        for idx, raw in enumerate(text.splitlines(), start=1)
        for match, reason, fixable in refs_in_line(raw, names)
    ]


def _in_italics(prefix: str) -> bool:
    """True when an unclosed single-asterisk italic span is open at the end of the prefix."""
    return re.sub(r"^\s*\*\s+", "", prefix).replace("**", "").count("*") % 2 == 1


def fix_text(rel_path: str, text: str, names: dict[int, str]) -> tuple[str, int]:
    """Insert the name after every fixable number; return the new text and the count."""
    if rel_path in EXEMPT:
        return text, 0
    lines = text.splitlines(keepends=True)
    fixed = 0
    in_fence = False
    for idx, raw in enumerate(lines):
        if raw.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        new = raw
        for match, _reason, fixable in reversed(refs_in_line(raw, names)):
            if not fixable:
                continue
            end = match.end()
            name = names[int(match.group("num"))]
            content = name if _in_italics(raw[:end]) else f"*{name}*"
            new = f"{new[:end]} ({content}){new[end:]}"
            fixed += 1
        lines[idx] = new
    return "".join(lines), fixed


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--paths", nargs="*", help="Scan only these corpus files.")
    parser.add_argument("--fix", action="store_true", help="Insert the name after every unnamed push number.")
    parser.add_argument("--report", action="store_true", help="Print the count of findings per file.")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    root = args.root.resolve()
    source = root / SOURCE_FILE
    if not source.is_file():
        print(f"FAIL: {RULE} — {SOURCE_FILE} is missing.")
        return 1
    names, problems = source_names(source.read_text(encoding="utf-8"))
    if problems:
        print(f"FAIL: {RULE} — the {SOURCE_FILE} headings do not name each push once.")
        for item in problems:
            print(f"  {SOURCE_FILE}: {RULE}: {item}")
        return 1

    scope = list(binding_corpus_scope(root, include_support_docs=True))
    if args.paths:
        scope = [p for p in args.paths if p in set(scope)]
    texts = {p: (root / p).read_text(encoding="utf-8") for p in scope if (root / p).is_file()}

    if args.fix:
        total = 0
        for rel_path, text in texts.items():
            new_text, n = fix_text(rel_path, text, names)
            if n:
                (root / rel_path).write_text(new_text, encoding="utf-8")
                print(f"fixed {n:3d}  {rel_path}")
                total += n
        print(f"fixed {total} reference(s)")
        return 0

    findings = [f for rel_path, text in texts.items() for f in scan_text(rel_path, text, names)]
    if args.report:
        for name, n in Counter(f.file for f in findings).most_common():
            print(f"{n:4d}  {name}")
        print(f"{len(findings):4d}  total")
        return 0
    if not findings:
        print(f"PASS: {RULE} — every numbered push carries its name.")
        return 0
    print(f"FAIL: {RULE} — {len(findings)} push reference(s) without the exact name.")
    for f in findings:
        print(f"  {f.file}:{f.line}: {RULE}: '{f.phrase}': {f.reason}")
    return 1


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Flag implementation detail left in the body text of the binding layer (NAV-IMPL-PROSE-01).

The Implementation widget or inline ``Implementation:`` line (NAV-IMPL-WIDGET-01) is where a core
or subcore unit names the implementation files (CI, CS, CJS, CF) that carry out its detail. The
body keeps the rules. Two kinds of body text are navigation, not rules, and are flagged:

* **A labeled implementation item:** a body item labeled "Implementation…:" ("Implementation:",
  "Implementation detail:", "Implementation owner:", "Implementation custody:" and so on) or
  "Where the details live:" ("Where the detailed rules live:", "Where the practical details
  live:") that names an implementation file, in its own line or its sub-items. This holds even when the unit's widget already lists the file:
  the label marks the item as a list of files, which belongs in the widget. Keep any rule it
  states as a plain sentence and let the widget or inline line name the file.
* **A pointer sentence:** a sentence that names an implementation file only to send the reader
  there for detail: "see CS-…", "further detail is in CI-…", "the mechanics live in CF-…",
  "operational detail appears in CS-…", "is spelled out in CI-…", "for how … see CS-…", and,
  since move 1287, any "lives in", "sits in", "resides in", "appears in", "is set out in", "is
  kept in", "is listed in", "is found in" ("Numeric tables live in CF-…").

Allowed: a sentence that states a rule about the file, even while naming it. Custody ("are
governed by CI-…", "go to implementation text under Chapter Twenty-Three"), routing ("goes first to
CF-…"), duties (must, may, shall, cannot, binds, applies), and a sentence that says which file holds
the operative text or is the canonical owner ("Operative threshold-setting rules live in CJS-…")
are rules, not pointers, and freeze. So does a whole item labeled "Canonical owner:", which assigns
custody clause by clause.

* **A where-label or "sets out" pointer (since move 1290):** a body label such as "Where the rules
  live:", "Where the detail lives:", "Where the working details belong:", or "Detailed rules:",
  whatever it names, and a sentence whose subject is a link to another document that only "sets
  out how" or "sets out in full" something. A subcore or chapter pointer goes in the Trace "Read
  with" line; an item that states custody or a duty keeps its text under a label that names its
  rule.

* **A routing label or a file list (since move 1323):** a body item labeled "Institutional
  routing:", "Implementation routing:", "Enforcement and routing:" (any label ending in one of
  those) that names an implementation file in its own line or its sub-items; and a list intro
  (a line ending in a colon) whose list items are nothing but implementation documents
  ("**CI-6.210** (*title*);", "for forum panels, **CF-15.410** (*title*)"). Both are lists of
  files, which belong in the unit's Implementation widget; a rule they carry stays in the body
  as a plain sentence.

* **An enforcement pointer (since move 1338):** a body item labeled "Enforcement:", "Routing:",
  or "How it is enforced:" (any label ending in one of those) whose only content is that something
  is enforced, routed, governed, or handled under a section of another binding file ("Fabricated
  voices and flooding are integrity triggers, enforced under [Subcore 4-B §4 …]"), with no duty
  word of its own. The owning section already states the rule; the pointer goes in the Trace
  "Read with, for enforcement" line. An item that states a duty (must, may, shall, cannot, no
  one, never, only) stays.

Also allowed: a "Worked examples" line. It points to illustrations (CJS-14.105 vignettes and the
like) that add no rule, and the house style keeps it in the body beside the rule it illustrates.

Not read: widgets (Trace, O/M/A/C, Implementation, Article neighbors), fenced code, headings, the
inline ``Implementation:`` line, and Trace-style ``Upstream:`` / ``Downstream:`` / ``Read with:``
lines. Implementation files themselves (``corpus_*``) route among their own layer and are not
read (AUDIT-SCOPE-01 reason in ``tools/architecture/audit_scope_registry.json``).

Blocking with a shrink-only baseline (``tools/architecture/baselines/implementation_prose.json``):
a finding not in the baseline fails, and so does a baseline entry whose text was fixed (rerun with
``--write-baseline`` to drop it; never add entries by hand). ``--ignore-baseline`` lists every
finding, ``--advisory`` reports without failing.
"""

from __future__ import annotations

from corpus_paths import ADOPTED_IMPLEMENTATION_SUBDIRS

import argparse
import re
import sys
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

_TOOLS = Path(__file__).resolve().parent
if str(_TOOLS) not in sys.path:
    sys.path.insert(0, str(_TOOLS))

import audit_baseline  # noqa: E402
from corpus_paths import binding_corpus_scope  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
RULE = "NAV-IMPL-PROSE-01"
BASELINE_NAME = "implementation_prose"

ID_RE = re.compile(r"\b(?:CJS|CS|CI|CF)-\d+\.\d+")
LABEL_RE = re.compile(
    r"^(\s*)(?:[-*+] )?(?:\*\*|\*)?"
    r"(?:Implementation\b[^:\n]{0,40}):"
)
# A label whose only job is to say where rules or details are kept (move 1290). Flagged whether it
# names an implementation file, a subcore, or a chapter: a pointer goes in the Trace "Read with"
# line or the Implementation widget, and an item that states custody or a duty is labeled by its rule.
WHERE_LABEL_RE = re.compile(
    r"^\s*(?:[-*+] )?\*\*(?:Where the (?:practical |detailed |working )?(?:rules?|details?)\b[^:*\n]{0,30}"
    r"|Detailed rules)\s*:\*\*",
    re.IGNORECASE,
)
# A sentence whose subject is a link to another document and whose verb only says that document
# "sets out how" or "sets out in full" something (move 1290). "This section sets out how…" is not
# a pointer and does not match.
SETS_OUT_RE = re.compile(r"^\s*(?:[-*+] )?\[[^\]]+\]\([^)#][^)]*\)[^.;]{0,120}?\bsets? out (?:in full|how)\b")
# A body label that routes to implementation files (move 1323): flagged when its block names one.
ROUTING_LABEL_RE = re.compile(
    r"^(\s*)(?:[-*+] )?\*\*(?:[^*:\n]{0,30}\b)?(?:Institutional|Implementation|Enforcement and) routing\s*:\*\*",
    re.IGNORECASE,
)
# A list item that only names implementation documents (move 1323).
FILE_ITEM_RE = re.compile(
    r"^\s*[-*+]\s+(?:(?:and |or |for [^,*\n]{1,60}, )?"
    r"(?:\*\*)?\[?(?:\*\*)?(?:CJS|CS|CI|CF)-\d+\.\d+(?: §[\d.]+)?(?:\*\*)?\]?(?:\([^)\s]+\))?(?:\*\*)?"
    r"(?: \(\*[^*]+\*\))?(?:, \*[^*]+\*)?(?: field \d+)?[;,.]?(?: and| or)?\s*)+$"
)
# A labeled body item that only sends enforcement to another binding section (move 1338).
ENFORCEMENT_LABEL_RE = re.compile(
    r"^\s*(?:[-*+] )?\*\*(?:[^*:\n]{0,30}\b)?(?:Enforcement|Routing|How it is enforced)\s*:\*\*\s*(?P<rest>\S.*)$",
    re.IGNORECASE,
)
ENFORCED_UNDER_RE = re.compile(r"\b(?:enforced|routed|governed|handled|route|routes)\s+(?:under|through|by)\s+\[[^\]]+\]\((?:\.\./)?(?:core|subcore)_[^)#]+\.md#", re.IGNORECASE)
DUTY_WORDS_RE = re.compile(r"\b(?:must|may|shall|cannot|never|only|no one|nobody)\b", re.IGNORECASE)
INCORPORATION_RE = re.compile(r"\b(?:subject to|scaled to|contrary to|must|may|shall|cannot|comply with|satisfy|meet)\b|\bunder:\s*$", re.IGNORECASE)
# A pointer intro ending in "are in the implementation text:" / "live in ...:" is still a file-list
# pointer even if a subordinate clause earlier in the line contains "must" or "may" (move 1354).
POINTER_LIST_INTRO_RE = re.compile(
    r"\b(?:(?:are|is|live|lives|sit|sits|reside|resides|appear|appears) in"
    r"|(?:are|is) (?:set out|kept|found|listed|given|spelled out|detailed|described) in)"
    r"[^:\n]{0,60}:\s*$",
    re.IGNORECASE,
)
LIST_ITEM_RE = re.compile(r"^\s*[-*+]\s")
WORKED_EXAMPLES_RE = re.compile(r"^\s*(?:[-*+] )?\*?Worked examples?\b", re.IGNORECASE)
CUSTODY_ITEM_RE = re.compile(r"^\s*(?:[-*+] )?\*\*Canonical owner\b", re.IGNORECASE)
POINTER_RE = re.compile(
    r"\bsee\b"
    r"|\bfurther (?:detail|elaboration|guidance)\b"
    r"|\bmore detail\b"
    r"|\b(?:operational |working |practical )?details? (?:appears?|lives?|sits?|is|are) (?:in|under)\b"
    r"|\b(?:lives?|sits?|resides?|appears?) (?:in|under)\b"
    r"|\b(?:is|are) (?:set out|kept|found|listed|given|tabulated|recorded) (?:in|under)\b"
    r"|\bcan be found\b"
    r"|\bmechanics (?:are|is|live|lives) (?:in|under)\b"
    r"|\b(?:is|are) spelled out in\b"
    r"|\b(?:is|are) (?:described|elaborated|detailed|explained) (?:in|under)\b"
    r"|\bfor how\b"
    r"|\bfor the (?:mechanics|detail|details|procedure)\b",
    re.IGNORECASE,
)
RULE_WORDS_RE = re.compile(
    r"\b(?:must|may|shall|cannot|governed by|governs?|binds?|goes|go to|routed|routes|applies|apply|operative|canonical owner)\b",
    re.IGNORECASE,
)
TRACE_LINE_RE = re.compile(r"^\s*(?:[-*+] )?(?:\*\*)?(?:Upstream|Downstream|Read with|Topic routing)\b")
HEADING_RE = re.compile(r"^#{1,6}\s")
SENTENCE_SPLIT_RE = re.compile(r"(?<=[.;])\s+(?=[A-Z*\[(])")


@dataclass(frozen=True)
class Finding:
    file: str
    line: int
    kind: str
    text: str

    def format(self) -> str:
        preview = self.text if len(self.text) <= 140 else self.text[:137] + "..."
        if self.kind == "where-label":
            why = ("a body label says only where rules or details live; put a pure pointer in the Trace "
                   "'Read with' line (subcore or chapter) or the Implementation widget (CI, CS, CJS, CF), and "
                   "label an item that states custody or a duty by what it rules")
        elif self.kind == "sets-out":
            why = ("a sentence only says another document sets out how something works; put the pointer in "
                   "the Trace 'Read with' line or the Implementation widget")
        elif self.kind == "routing-label":
            why = ("a body item labeled '…routing' names an implementation file; list the file in the unit's "
                   "Implementation widget or inline line and keep only the rule in the body, under a label "
                   "that names the rule")
        elif self.kind == "file-list":
            why = ("a list intro is followed only by implementation documents; list them in the unit's "
                   "Implementation widget or inline line and keep only the rule in the body")
        elif self.kind == "enforcement-pointer":
            why = ("a body item labeled 'Enforcement', 'Routing', or 'How it is enforced' only sends the reader to "
                   "another binding section; put the pointer in the Trace 'Read with, for enforcement' line and keep "
                   "any duty in the body under a label that names it")
        elif self.kind == "label":
            why = ("a body item labeled 'Implementation…' names an implementation file; list the file in the "
                   "unit's Implementation widget or inline line and keep only the rule in the body")
        else:
            why = ("a sentence names an implementation file only to point to it for detail; list the file in the "
                   "unit's Implementation widget or inline line and drop the pointer")
        return f"{self.file}:{self.line}: {RULE}: {why}: {preview!r}"


def _indent(line: str) -> int:
    return len(line) - len(line.lstrip())


def body_lines(text: str) -> list[tuple[int, str]]:
    """Lines outside widgets and fenced code, without headings, as (index, text)."""
    out: list[tuple[int, str]] = []
    depth = 0
    fence = False
    for idx, line in enumerate(text.split("\n")):
        stripped = line.strip()
        if stripped.startswith(("```", "~~~")):
            fence = not fence
            continue
        if fence:
            continue
        opens = stripped.count("<details")
        closes = stripped.count("</details>")
        if depth > 0 or opens:
            depth += opens - closes
            continue
        depth += opens - closes
        if (
            HEADING_RE.match(line)
            or line.startswith(('<strong><span style="color: #2563eb;">Implementation:</span></strong>', "Implementation: ["))
            or TRACE_LINE_RE.match(line)
        ):
            continue
        out.append((idx, line))
    return out


def scan_text(rel: str, text: str) -> list[Finding]:
    findings: list[Finding] = []
    lines = body_lines(text)
    label_rows: set[int] = set()
    for pos, (idx, line) in enumerate(lines):
        match = LABEL_RE.match(line)
        kind = "label"
        if not match:
            match = ROUTING_LABEL_RE.match(line)
            kind = "routing-label"
        if not match:
            continue
        indent = len(match.group(1))
        intro = line.rstrip().endswith((":", ":**"))
        block = [line]
        rows = [idx]
        for idx2, nxt in lines[pos + 1:]:
            if not nxt.strip():
                if intro:
                    continue  # a list may follow its intro after a blank line
                break
            deeper = _indent(nxt) > indent
            list_under_intro = intro and _indent(nxt) == indent and nxt.lstrip().startswith(("- ", "* "))
            if not (deeper or list_under_intro):
                break
            if list_under_intro and LABEL_RE.match(nxt):
                break
            if list_under_intro and line.lstrip().startswith(("- ", "* ")):
                break  # a sibling item, not a sub-list
            block.append(nxt)
            rows.append(idx2)
        if ID_RE.search(" ".join(block)):
            findings.append(Finding(rel, idx + 1, kind, line.strip()))
            label_rows.update(rows)
    for pos, (idx, line) in enumerate(lines):
        if idx in label_rows or not line.rstrip().endswith((":", ":**")) or WHERE_LABEL_RE.match(line):
            continue
        indent = _indent(line)
        items: list[str] = []
        for _idx2, nxt in lines[pos + 1:]:
            if not nxt.strip():
                if items:
                    break
                continue
            if not LIST_ITEM_RE.match(nxt):
                break
            if _indent(nxt) < indent or (_indent(nxt) == indent and LIST_ITEM_RE.match(line)):
                break
            if items and _indent(nxt) != _indent(items[0]):
                if _indent(nxt) < _indent(items[0]):
                    break
                continue  # deeper sub-items are read with their parent
            items.append(nxt)
        if INCORPORATION_RE.search(line) and not POINTER_LIST_INTRO_RE.search(line):
            continue  # "subject to …", "… under:", "must meet:": the list is the object of a rule
        if items and all(FILE_ITEM_RE.match(item) for item in items):
            findings.append(Finding(rel, idx + 1, "file-list", line.strip()))
            label_rows.add(idx)
    for idx, line in lines:
        match = ENFORCEMENT_LABEL_RE.match(line)
        if match and ENFORCED_UNDER_RE.search(match.group("rest")) and not DUTY_WORDS_RE.search(match.group("rest")):
            findings.append(Finding(rel, idx + 1, "enforcement-pointer", line.strip()))
    for idx, line in lines:
        if WHERE_LABEL_RE.match(line):
            findings.append(Finding(rel, idx + 1, "where-label", line.strip()))
            continue
        if SETS_OUT_RE.match(line) and not RULE_WORDS_RE.search(line):
            findings.append(Finding(rel, idx + 1, "sets-out", line.strip()))
            continue
    for idx, line in lines:
        if idx in label_rows or not ID_RE.search(line) or WORKED_EXAMPLES_RE.match(line) or CUSTODY_ITEM_RE.match(line):
            continue
        for sentence in SENTENCE_SPLIT_RE.split(line.strip()):
            if ID_RE.search(sentence) and POINTER_RE.search(sentence) and not RULE_WORDS_RE.search(sentence):
                findings.append(Finding(rel, idx + 1, "pointer", sentence.strip()))
                break
    return findings


def in_scope(rel: str) -> bool:
    return not (rel.startswith("corpus_") or rel.startswith(tuple(f"{folder}/" for folder in ADOPTED_IMPLEMENTATION_SUBDIRS)))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--advisory", action="store_true", help="Report findings but exit 0.")
    parser.add_argument("--ignore-baseline", action="store_true", help="List every finding, baselined or not.")
    parser.add_argument("--write-baseline", action="store_true", help="Rewrite the shrink-only baseline from the current findings.")
    args = parser.parse_args()
    root = args.root.resolve()
    findings: list[Finding] = []
    for rel in binding_corpus_scope(root):
        path = root / rel
        if in_scope(rel) and path.is_file() and path.suffix == ".md":
            findings.extend(scan_text(rel, path.read_text(encoding="utf-8")))
    seen: Counter = Counter()
    keyed = [(audit_baseline.make_key(f.file, f.text, seen), f.text, f) for f in findings]
    if args.write_baseline:
        audit_baseline.write(root, BASELINE_NAME, RULE, [(k, s) for k, s, _f in keyed])
        print(f"WROTE baseline: {len(keyed)} entries")
        return 0
    stale: list[str] = []
    shown = findings
    if not args.ignore_baseline:
        shown, stale = audit_baseline.split(root, BASELINE_NAME, keyed)
    baselined = len(findings) - len(shown)
    for finding in shown:
        print(f"  {finding.format()}")
    for key in stale:
        print(f"  stale baseline entry (fixed; remove it with --write-baseline): {key}")
    if not shown and not stale:
        extra = f"; {baselined} older finding(s) in the shrink-only baseline" if baselined else ""
        print(f"PASS: {RULE}: no new implementation detail in body text{extra}.")
        return 0
    status = "ADVISORY" if args.advisory else "FAIL"
    print(f"{status}: {RULE}: {len(shown)} finding(s), {len(stale)} stale baseline entr(ies).")
    return 0 if args.advisory else 1


if __name__ == "__main__":
    sys.exit(main())

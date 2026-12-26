#!/usr/bin/env python3
"""Flag sentences that pack three or more cross-references, so they can become a list.

Rule ID: REF-DENSITY-01 (blocking; shrink-only baseline)

A sentence that names three or more other parts of the corpus inline, for example
"does not narrow **Article VI-A** (*Dignity and Equal Moral Standing*) dignity,
**Article VI-C** (*Nondiscrimination*) non-discrimination, the self-ownership floors of
**Article VII** (*Self-Ownership*), or any other Chapter Four protection", is hard for a
human reader to follow. Put the references in a list or a list of sub-items, one per
item, after a lead-in that ends with a colon.

What counts as one reference:

- an Article cite (**Article VI-A**, with or without its title gloss; "**Article VII-A /
  VII-B**" counts as one cite);
- a Chapter or Subcore section cite (Chapter Two §7.1, Subcore 10-D §3.2, Subcore 8-A); a
  subcore file's bare cite of itself ("Subcore 4-B is the owner of ...") is not counted;
- a corpus implementation ID (CI-4.240, CS-8.305, CJS-3.140, CF-16.415), including its section number where present; distinct sections of one ID count separately;
- a Markdown link to a corpus file or anchor whose text is a cite or an italic or bold
  title (the link counts once, whatever cite its text holds). A plain glossary link on a
  word in running text ("[wellbeing](...)") is not a cross-reference, and links to outside
  sites do not count.

The audit reads every line of the constitutional text (AUDIT-SCOPE-01): the numbered
``core_*`` and ``subcore_*`` files and the ``corpus_*`` implementation files. It splits each
line into sentences and reports a sentence with three or more distinct references. A list
item is its own line, so a list that already puts one reference on each item passes.

Not read: headings, table rows, fenced code, inline code, the Trace and Definitions
widgets (the ``<details>`` blocks), and the pointer lines "Upstream:", "Downstream:",
"Read with:", "Cluster component:" and "Topic-group home:", which are lists of
pointers by design. A line that reads better inline can carry the marker
``<!-- ref-density: inline -->``.

The audit also flags two titled references joined by a slash, as in "**Article XVI-E**
(*High-Autonomy Systems ...*) / **Article XVI-F** (*Resilience ...*)": the slash leaves the
reader to work out how the two relate. Put the two references in a short list and say
"and" or "or". A slash between two bare labels ("Article VII-A / VII-B") is not flagged,
and "and" is not a trigger.

References spread across sentences count too (move 1276): two adjacent sentences on one
line, each with at least one reference, that hold three or more distinct references between
them are reported once for the line ("... are in **Article XIII-A**. **Article XIII-C** states
..., and **Article XIII-D** states ..."). Splitting a crowded sentence in two does not make it
easier to follow; a list does.

It also flags an Article range in running text followed by an inline list of three or more
items ("Articles XI-A through XII-A state ... conscience, expression, and press"), and a
plural "Articles" with two titled cites, the second a bare numeral ("Articles XIII-B (*...*)
and XIII-C (*...*)"). A range inside brackets is not flagged.

Blocking with a shrink-only baseline (AUDIT-SCOPE-01): findings that already existed when
the audit became blocking (move 1271) are listed in
``tools/architecture/baselines/reference_density.json``. A finding not in the baseline fails,
and so does a baseline entry whose sentence was fixed (rerun with ``--write-baseline`` to drop
it; never add entries by hand). ``--ignore-baseline`` lists every finding to work down the
backlog, ``--advisory`` reports without failing, ``--strict`` ignores the baseline and fails on
any finding, and ``--report`` prints the count per file.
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
import audit_baseline  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
RULE = "REF-DENSITY-01"
THRESHOLD = 3
MARKER = "<!-- ref-density: inline -->"
EXEMPT = frozenset({"doc_architecture.md"})

_POINTER_LINE = re.compile(
    r"^\s*(?:[-*]\s+)?(?:\*\*)?(?:Upstream|Downstream|Read with|Cluster component|Topic-group home)\b",
    re.IGNORECASE,
)
_INLINE_CODE = re.compile(r"`[^`]*`")
# [text](target): a corpus link unless the target is an outside site.
_LINK = re.compile(r"!?\[((?:[^\[\]]|\[[^\]]*\])*)\]\(([^)\s]+)\)")
_EXTERNAL = re.compile(r"^(?:https?:|mailto:)", re.IGNORECASE)
_ROMAN = r"[IVXL]+"
_ARTICLE = re.compile(
    rf"\bArticles?\s+(?:\*\*)?{_ROMAN}(?:-[A-Z])?(?:\s*(?:/|and|or|,)\s*(?:Article\s+)?{_ROMAN}(?:-[A-Z])?)*\b"
)
_NUMWORD = (
    r"(?:One|Two|Three|Four|Five|Six|Seven|Eight|Nine|Ten|Eleven|Twelve|Thirteen|Fourteen|Fifteen|"
    r"Sixteen|Seventeen|Eighteen|Nineteen|Twenty(?:-(?:One|Two|Three|Four|Five|Six|Seven|Eight|Nine))?)"
)
_SECTION = re.compile(
    rf"\b(?:Chapter\s+{_NUMWORD}\s*§\s*\d+(?:\.\d+)*|Subcore\s+\d+-[A-Z]{{1,2}}(?:\s*§\s*\d+(?:\.\d+)*)?|§\s*\d+(?:\.\d+)+)"
)
_CORPUS_ID = re.compile(r"\b(?:CI|CS|CJS|CF)-\d+\.\d+\b(?:\s*(?:\*{1,2})?\s*§\s*\d+(?:\.\d+)*)?")
# Link text that cites a part of the corpus: an Article, Chapter, Subcore, section sign,
# corpus ID, or a title in italics or bold (a Chapter Three definition or section title).
_CITE_TEXT = re.compile(r"\bArticles?\b|\bChapter\b|\bSubcore\b|§|\b(?:CI|CS|CJS|CF)-\d|^\s*\*")
# A titled reference (bold cite or link, then an italic title in brackets), a slash, and a
# second bold cite or link: "**Article XVI-E** (*Title*) / **Article XVI-F** (*Title*)".
_SLASH_PAIR = re.compile(
    r"(?:\*\*[^*\n]+\*\*|\[[^\]\n]+\]\([^)\s]+\))\s*\(\*[^*\n]+\*\)\s*/\s*(?:\*\*[^*\n]+\*\*|\[[^\]\n]+\]\([^)\s]+\))\s*\(\*"
)
# An Article range in running text (not in brackets) with a list of three or more items
# after it: "Articles XI-A through XII-A state the freedoms: conscience, expression, and press".
_RANGE = re.compile(rf"\bArticles?\s+{_ROMAN}(?:-[A-Z])?\s*(?:through|to|–)\s*(?:Article\s+)?{_ROMAN}(?:-[A-Z])?\b")
_INLINE_LIST = re.compile(r"[^,;]+,\s+[^,;]+(?:,\s+[^,;]+)*,\s+(?:and|or)\s+\w")
# "Articles XIII-B (*Title*) and XIII-C (*Title*)": the second titled cite is a bare numeral.
_PLURAL_PAIR = re.compile(
    rf"\bArticles\s+{_ROMAN}(?:-[A-Z])?\s*\(\*[^*\n]+\*\)\s*(?:,|and|or|/)\s*{_ROMAN}(?:-[A-Z])?\s*\(\*"
)


def structure_reason(sentence: str) -> str:
    """Why a sentence under the threshold should still be a list, or an empty string."""
    if _SLASH_PAIR.search(sentence):
        return "two titled references joined by '/'"
    plain = sentence.replace("**", "")
    if _PLURAL_PAIR.search(plain):
        return "plural 'Articles' with two titled cites"
    plain = re.sub(r"\s*\(\*[^*]*\*\)", "", plain)
    for match in _RANGE.finditer(plain):
        before = plain[: match.start()]
        if before.count("(") <= before.count(")") and _INLINE_LIST.search(plain[match.end() :]):
            return "an Article range followed by an inline list"
    return ""


_SENTENCE_END = re.compile(r"(?<=[.!?])(?:\*+)?\s+(?=[A-Z*\[(\"“])")


@dataclass(frozen=True)
class Finding:
    file: str
    line: int
    count: int
    refs: tuple[str, ...]
    sentence: str
    reason: str = ""


def _norm(ref: str) -> str:
    return re.sub(r"[\s*]+", " ", ref).strip().lower()


_OWN_SUBCORE = re.compile(r"^#\s+SUBCORE\s+(\d+-[A-Z]{1,2})\b", re.MULTILINE | re.IGNORECASE)


def sentence_refs(sentence: str, own: str = "") -> list[str]:
    """Distinct references in one sentence, in order of appearance.

    ``own`` is the file's own Subcore label ("subcore 4-b"); a bare cite of it names the
    file itself, not another part of the corpus, and is not counted.
    """
    refs: list[str] = []

    def add(ref: str) -> None:
        key = _norm(ref)
        if key and key != own and key not in refs:
            refs.append(key)

    def link(match: re.Match) -> str:
        if _EXTERNAL.match(match.group(2)):
            return match.group(1)
        if not _CITE_TEXT.search(match.group(1)):
            # A plain glossary link ("[wellbeing](...)") is a defined word in running text,
            # not a cross-reference. Keep its text for the other patterns.
            return match.group(1)
        add("link:" + match.group(2).split("#")[-1] if "#" in match.group(2) else "link:" + match.group(2))
        return " ⟨ref⟩ "

    rest = _LINK.sub(link, sentence)
    for pattern in (_ARTICLE, _CORPUS_ID, _SECTION):
        for match in pattern.finditer(rest):
            add(match.group(0))
        rest = pattern.sub(" ⟨ref⟩ ", rest)
    return refs


def split_sentences(line: str) -> list[str]:
    return [s for s in _SENTENCE_END.split(line) if s.strip()]


def scan_text(rel_path: str, text: str) -> list[Finding]:
    if rel_path in EXEMPT:
        return []
    findings: list[Finding] = []
    own_match = _OWN_SUBCORE.search(text)
    own = f"subcore {own_match.group(1).lower()}" if own_match else ""
    in_fence = False
    details = 0
    for idx, raw in enumerate(text.splitlines(), start=1):
        stripped = raw.strip()
        if stripped.startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        details += stripped.count("<details") - stripped.count("</details>")
        if details > 0 or stripped.startswith("</details>"):
            continue
        if not stripped or stripped.startswith(("#", "|", "<")) or MARKER in raw:
            continue
        if _POINTER_LINE.match(stripped):
            continue
        line = _INLINE_CODE.sub(" ", raw)
        sentences = split_sentences(line)
        per_sentence = [sentence_refs(sentence, own) for sentence in sentences]
        line_flagged = False
        for sentence, refs in zip(sentences, per_sentence):
            reason = "" if len(refs) >= THRESHOLD else structure_reason(sentence)
            if reason or len(refs) >= THRESHOLD:
                findings.append(Finding(rel_path, idx, len(refs), tuple(refs), sentence.strip(), reason))
                line_flagged = True
        if not line_flagged:
            spread = spread_finding(rel_path, idx, sentences, per_sentence)
            if spread:
                findings.append(spread)
    return findings


SPREAD_REASON = "references spread across sentences"


def spread_finding(rel_path: str, idx: int, sentences: list[str], per_sentence: list[list[str]]) -> Finding | None:
    """Two adjacent sentences, each with a reference, that hold three or more between them."""
    for i in range(len(sentences) - 1):
        first, second = per_sentence[i], per_sentence[i + 1]
        if not first or not second:
            continue
        refs = list(dict.fromkeys(first + second))
        if len(refs) >= THRESHOLD:
            text = f"{sentences[i].strip()} {sentences[i + 1].strip()}"
            return Finding(rel_path, idx, len(refs), tuple(refs), text, SPREAD_REASON)
    return None


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--paths", nargs="*", help="Scan only these corpus files.")
    parser.add_argument("--report", action="store_true", help="Print the count of findings per file.")
    parser.add_argument("--strict", action="store_true", help="Ignore the baseline and exit 1 on any finding.")
    parser.add_argument("--advisory", action="store_true", help="Report findings but exit 0.")
    parser.add_argument("--ignore-baseline", action="store_true", help="List every finding, baselined or not (to work down the backlog).")
    parser.add_argument("--write-baseline", action="store_true", help="Rewrite the shrink-only baseline (AUDIT-SCOPE-01) from the current findings.")
    parser.add_argument("--limit", type=int, default=0, help="Print at most this many findings (0: all).")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    root = args.root.resolve()
    scope = list(binding_corpus_scope(root))
    if args.paths:
        wanted = set(args.paths)
        scope = [p for p in scope if p in wanted]
    findings: list[Finding] = []
    for rel_path in scope:
        path = root / rel_path
        if path.is_file():
            findings.extend(scan_text(rel_path, path.read_text(encoding="utf-8")))

    if args.report:
        counts = Counter(f.file for f in findings)
        for name, n in counts.most_common():
            print(f"{n:4d}  {name}")
        print(f"{len(findings):4d}  total")
        return 0

    return report(root, findings, args)


BASELINE_NAME = "reference_density"


def keyed_findings(findings: list[Finding]):
    seen: Counter = Counter()
    keyed = []
    for f in findings:
        text = f"{f.reason}|{f.sentence}"
        keyed.append((audit_baseline.make_key(f.file, text, seen), f.sentence, f))
    return keyed


def report(root: Path, findings: list[Finding], args) -> int:
    use_baseline = not (args.paths or args.ignore_baseline or args.strict)
    stale: list[str] = []
    baselined = 0
    shown_findings = findings
    if use_baseline:
        keyed = keyed_findings(findings)
        if args.write_baseline:
            audit_baseline.write(root, BASELINE_NAME, RULE, [(k, s) for k, s, _f in keyed])
            print(f"WROTE baseline: {len(keyed)} entries")
            return 0
        shown_findings, stale = audit_baseline.split(root, BASELINE_NAME, keyed)
        baselined = len(findings) - len(shown_findings)
    if not shown_findings and not stale:
        extra = f"; {baselined} older finding(s) in the shrink-only baseline" if baselined else ""
        print(f"PASS: {RULE}: no new sentence packs cross-references{extra}.")
        return 0
    shown = shown_findings[: args.limit] if args.limit else shown_findings
    for f in shown:
        snippet = f.sentence if len(f.sentence) <= 160 else f.sentence[:157] + "..."
        if f.reason == SPREAD_REASON:
            what = f"{f.count} {SPREAD_REASON}"
        else:
            what = f.reason or f"{f.count} references"
        print(f"  {f.file}:{f.line}: {RULE}: {what}; consider a list: {snippet}")
    if len(shown) < len(shown_findings):
        print(f"  ... and {len(shown_findings) - len(shown)} more")
    for key in stale:
        print(f"  stale baseline entry (fixed; remove it with --write-baseline): {key}")
    verdict = "ADVISORY" if args.advisory else "FAIL"
    print(
        f"{verdict}: {RULE}: {len(shown_findings)} sentence(s) pack cross-references "
        f"in {len({f.file for f in shown_findings})} file(s), {len(stale)} stale baseline entr(ies); "
        "put the references in a list."
    )
    return 0 if args.advisory else 1


if __name__ == "__main__":
    sys.exit(main())

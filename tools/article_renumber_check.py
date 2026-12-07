#!/usr/bin/env python3
"""Check an Article renumbering against its base commit (ARTICLE-RENUMBER-CHECK-01).

Run it after renumbering Articles and before committing. It compares the
working tree with the base commit the renumbering started from and fails when:

1. **Permutation.** In any changed file (outside the frozen, history, and
   generated paths), the count of an Article numeral after the move differs
   from the count of the numeral that maps to it before the move. Ranges such
   as ``XIV-XX`` are expanded to their members first, so a range rewritten as
   ``XIV-XVIII and XX-XXI`` passes and a dropped ``XXIII-XXIV`` fails.
   Unmapped numerals must keep their count. Upper-case citations and
   lower-case anchors are counted apart.
2. **Verbatim blocks.** In the Part file, an Article block, after mapping its
   numbers back, differs from the block it came from (``--part-file``).
3. **Frozen paths.** A file under translations, translation drafts, archive,
   or another ``--frozen`` prefix changed.
4. **History.** A dated history file changed anywhere but inside a link target,
   or ``doc_architecture.md`` lost a line (the move log only grows).
5. **Anchors.** A changed Markdown file links to an Article anchor that does not exist
   in the linked Rights file, unless a history link was already broken at base.
Use ``--allow FILE`` for a file whose counts changed on purpose (new prose about
the move, a protected test fixture); the permutation check then skips it, and
the move log names it.

6. **Companions.** A plain-language companion named for a mapped Article
   changed or was renamed although, at base, it did not belong to that Article
   (its link to the official text did not resolve to that Article's heading).

``--remap-history`` (write mode) retargets history-file links to the Part file
by heading title rather than number: a link whose anchor resolved at base is
pointed at the current heading with the same title; other links are left alone.

Example (the 2026-12 Part D reorder)::

    python3 tools/article_renumber_check.py --base 33cf8dc1d \\
        --map XX=XVIII,XXI=XIX,XIX=XX,XVIII=XXI \\
        --part-file core_04.020_rights_part_d.md
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from local_markdown_fragment_audit import github_slug  # noqa: E402

ROMAN_VALUES = {"I": 1, "V": 5, "X": 10, "L": 50}
FROZEN_DEFAULT = ("translations/", "project/translation_drafts/", "archive/")
IGNORED = ("evidence/", "ai_corpus/indexes/", "doc_architecture/generated/", "_local_backup/", "_sync/")
HISTORY_PREFIXES = (
    "project/plans/", "project/reviews/", "project/analysis/", "project/trials/",
    "evaluation/results/", "evaluation/external_audit",
)
HISTORY_FILES = {"project/MEMLOG.md", "TODO.md"}
MOVE_LOG = "doc_architecture.md"
TEXT_SUFFIXES = {".md", ".json", ".yaml", ".yml", ".csv", ".py", ".mmd", ".txt"}

ROMAN = r"(?:XXX|XX|X)?(?:IX|IV|V?I{0,3})"
CITE_RE = re.compile(rf"(?<![A-Za-z0-9_/])(?<!RS-)(?P<a>{ROMAN})(?:-[A-Z])?(?:\s*[–-]\s*(?P<b>{ROMAN})(?:-[A-Z])?)?(?![A-Za-z0-9_/])")
ANCHOR_RE = re.compile(r"#article-(?P<r>[ivx]+)(?:-[a-z])?(?=[-)\"\s]|$)")
LINK_RE = re.compile(r"\[([^\]]*)\]\(([^)\s]*)\)")
PART_LINK_RE = re.compile(r"(?P<file>core_04\.\d{3}_[a-z_]+\.md)#(?P<anchor>article-[a-z0-9-]+)")
HEADING_RE = re.compile(r"^(#{2,4})\s+(Article\s+[IVXL]+(?:-[A-Z])?:.*)$", re.M)
COMPANION_RE = re.compile(r"project/plain_language/Article_([IVXL]+)_plain_language\.md$")


def roman_value(text: str) -> int:
    total = 0
    for i, ch in enumerate(text):
        v = ROMAN_VALUES[ch]
        nxt = ROMAN_VALUES[text[i + 1]] if i + 1 < len(text) else 0
        total += -v if v < nxt else v
    return total


def to_roman(n: int) -> str:
    out = ""
    for v, s in ((10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")):
        while n >= v:
            out += s
            n -= v
    return out


def git(*args: str, root: Path) -> str:
    return subprocess.check_output(["git", *args], cwd=root, text=True)


def base_text(root: Path, base: str, rel: str) -> str | None:
    try:
        return subprocess.check_output(["git", "show", f"{base}:{rel}"], cwd=root, stderr=subprocess.DEVNULL).decode("utf-8")
    except subprocess.CalledProcessError:
        return None


def numeral_counts(text: str) -> tuple[Counter, Counter]:
    """Return (citation counts, anchor counts) of Article numerals II..XXXIX."""
    cites: Counter = Counter()
    for m in CITE_RE.finditer(text):
        a, b = m.group("a"), m.group("b")
        if not a or len(a) < 2:
            continue
        if b and len(b) >= 2 and roman_value(b) > roman_value(a) and roman_value(b) - roman_value(a) < 20:
            for n in range(roman_value(a), roman_value(b) + 1):
                cites[to_roman(n)] += 1
        else:
            cites[a] += 1
            if b and len(b) >= 2:
                cites[b] += 1
    anchors: Counter = Counter(m.group("r").upper() for m in ANCHOR_RE.finditer(text))
    return cites, anchors


def headings(text: str) -> dict[str, str]:
    """Slug -> slug with the Article number removed (the title part)."""
    out = {}
    for m in HEADING_RE.finditer(text):
        slug = github_slug(m.group(2))
        out[slug] = re.sub(r"^article-[ivxl]+", "article-", slug)
    return out


def article_blocks(text: str) -> dict[str, str]:
    parts = re.split(r"(?m)^(?=### Article [IVXL]+:)", text)
    blocks = {}
    for part in parts[1:]:
        m = re.match(r"### Article ([IVXL]+):", part)
        body = re.split(r"(?m)^(?=## )", part)[0]
        blocks[m.group(1)] = body.rstrip()
    return blocks


def apply_map(text: str, mapping: dict[str, str]) -> str:
    """Single-pass renumbering used to compare blocks (same patterns as move 1319)."""
    up = "|".join(sorted(mapping, key=len, reverse=True))
    text = re.sub(rf"(?<![A-Za-z0-9_])(?<!RS-)({up})(?=-[A-Z]\b|(?![A-Za-z0-9_]))", lambda m: mapping[m.group(1)], text)
    low = "|".join(sorted((k.lower() for k in mapping), key=len, reverse=True))
    return re.sub(rf"(?<![a-z0-9])(article-)({low})(?=-|\"|\)|$|\s)", lambda m: m.group(1) + mapping[m.group(2).upper()].lower(), text)


def is_history(rel: str) -> bool:
    return rel in HISTORY_FILES or rel.startswith(HISTORY_PREFIXES)


def strip_link_targets(text: str) -> str:
    return LINK_RE.sub(lambda m: f"[{m.group(1)}](LINK)", text)


def changed_files(root: Path, base: str) -> list[str]:
    tracked = git("diff", "--name-only", "-z", base, "--", ".", root=root).split("\0")
    untracked = git("ls-files", "--others", "--exclude-standard", "-z", root=root).split("\0")
    return sorted({p for p in tracked + untracked if p})


def part_headings_now(root: Path, cache: dict) -> callable:
    def get(file: str, ref: str | None) -> set[str]:
        key = (file, ref)
        if key not in cache:
            text = base_text(root, ref, file) if ref else (root / file).read_text(encoding="utf-8") if (root / file).exists() else None
            cache[key] = set(headings(text or ""))
        return cache[key]
    return get


def remap_history(root: Path, base: str, part_file: str, rels: list[str]) -> list[str]:
    old = headings(base_text(root, base, part_file) or "")
    new_by_title: dict[str, list[str]] = {}
    for slug, title in headings((root / part_file).read_text(encoding="utf-8")).items():
        new_by_title.setdefault(title, []).append(slug)
    touched = []
    for rel in rels:
        path = root / rel
        text = path.read_text(encoding="utf-8")

        def fix(m: re.Match[str]) -> str:
            target = m.group(2)
            pm = PART_LINK_RE.search(target)
            if not pm or pm.group("file") != Path(part_file).name or pm.group("anchor") not in old:
                return m.group(0)
            choices = new_by_title.get(old[pm.group("anchor")], [])
            if len(choices) != 1:
                return m.group(0)
            return f"[{m.group(1)}]({target.replace(pm.group('anchor'), choices[0])})"

        new = LINK_RE.sub(fix, text)
        if new != text:
            path.write_text(new, encoding="utf-8")
            touched.append(rel)
    return touched


def check(root: Path, base: str, mapping: dict[str, str], part_file: str | None, frozen: tuple[str, ...], allow: frozenset[str] = frozenset()) -> list[str]:
    findings: list[str] = []
    cache: dict = {}
    heads = part_headings_now(root, cache)
    for rel in changed_files(root, base):
        if rel.startswith(IGNORED):
            continue
        path = root / rel
        before = base_text(root, base, rel)
        after = path.read_text(encoding="utf-8") if path.is_file() else None
        if rel.startswith(frozen):
            findings.append(f"{rel}: frozen path changed")
            continue
        comp = COMPANION_RE.search(rel)
        if comp and (comp.group(1) in mapping or comp.group(1) in mapping.values()):
            findings.extend(companion_findings(root, base, rel, comp.group(1), before, after))
        if after is None or path.suffix not in TEXT_SUFFIXES:
            continue
        if rel == MOVE_LOG and before is not None:
            removed = [l for l in git("diff", "-U0", base, "--", rel, root=root).splitlines() if l.startswith("-") and not l.startswith("---")]
            if removed:
                findings.append(f"{rel}: {len(removed)} line(s) removed; the move log may only gain entries")
            continue
        if is_history(rel) and before is not None:
            if strip_link_targets(before) != strip_link_targets(after):
                findings.append(f"{rel}: dated history text changed outside link targets")
        if path.suffix == ".md":
            findings.extend(anchor_findings(rel, before, after, heads, history=is_history(rel)))
        if before is None or is_history(rel) or rel == part_file or rel in allow:
            continue
        findings.extend(permutation_findings(rel, before, after, mapping))
    if part_file:
        findings.extend(block_findings(root, base, part_file, mapping))
    return findings


def permutation_findings(rel: str, before: str, after: str, mapping: dict[str, str]) -> list[str]:
    out = []
    bc, ba = numeral_counts(before)
    ac, aa = numeral_counts(after)
    for kind, b, a in (("citations", bc, ac), ("anchors", ba, aa)):
        for numeral in sorted(set(b) | set(a) | set(mapping) | set(mapping.values()), key=roman_value):
            want = b.get(next((k for k, v in mapping.items() if v == numeral), numeral), 0)
            if a.get(numeral, 0) != want:
                out.append(f"{rel}: {kind} of {numeral} is {a.get(numeral, 0)}, expected {want} from the base")
    return out


def anchor_findings(rel: str, before: str | None, after: str, heads, history: bool) -> list[str]:
    out = []
    dirname = Path(rel).parent
    for m in LINK_RE.finditer(after):
        pm = PART_LINK_RE.search(m.group(2))
        if not pm:
            continue
        target = _normalize((dirname / m.group(2).split("#")[0]).as_posix())
        if pm.group("anchor") in heads(target, None) or not pm.group("anchor").startswith("article-"):
            continue
        if not heads(target, None):
            continue  # link to a file that no longer exists: not this check's job
        if history and before is not None and m.group(0) in before:
            continue  # broken before the move; dated history keeps it
        out.append(f"{rel}: link to missing Article anchor {pm.group('file')}#{pm.group('anchor')}")
    return out


def _normalize(path: str) -> str:
    parts: list[str] = []
    for p in path.split("/"):
        if p in ("", "."):
            continue
        if p == "..":
            if parts:
                parts.pop()
            continue
        parts.append(p)
    return "/".join(parts)


def companion_findings(root: Path, base: str, rel: str, numeral: str, before: str | None, after: str | None) -> list[str]:
    if before is None:
        return [f"{rel}: new companion for a mapped Article; rename companions only when each belongs to its Article at base (check the base copy it came from)"]
    m = PART_LINK_RE.search(before)
    if not m:
        return [f"{rel}: companion has no link to an official Article; check it by hand before renaming"]
    base_heads = headings(base_text(root, base, m.group("file")) or "")
    own = m.group("anchor") in base_heads and m.group("anchor").startswith(f"article-{numeral.lower()}-")
    if not own:
        return [f"{rel}: at base this companion did not belong to Article {numeral} (its link #{m.group('anchor')} is not that Article's heading); it must not be renumbered or renamed"]
    return []


def block_findings(root: Path, base: str, part_file: str, mapping: dict[str, str]) -> list[str]:
    before = article_blocks(base_text(root, base, part_file) or "")
    after = article_blocks((root / part_file).read_text(encoding="utf-8"))
    inverse = {v: k for k, v in mapping.items()}
    out = []
    for numeral, block in after.items():
        old = inverse.get(numeral, numeral)
        if old not in before:
            out.append(f"{part_file}: Article {numeral} has no source block (Article {old}) at base")
            continue
        if apply_map(block, inverse) != before[old]:
            out.append(f"{part_file}: Article {numeral} block is not a verbatim move of base Article {old}")
    order = [roman_value(n) for n in after]
    if order != sorted(order):
        out.append(f"{part_file}: Article headings are not in ascending order")
    return out


def parse_map(value: str) -> dict[str, str]:
    mapping = dict(pair.split("=", 1) for pair in value.split(","))
    if sorted(mapping) != sorted(mapping.values()):
        raise SystemExit("--map must be a permutation: the same numerals on both sides")
    return mapping


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", type=Path, default=Path("."))
    parser.add_argument("--base", required=True, help="commit the renumbering started from")
    parser.add_argument("--map", required=True, help="old=new pairs, e.g. XX=XVIII,XXI=XIX")
    parser.add_argument("--part-file", help="Rights file whose Article blocks moved")
    parser.add_argument("--frozen", action="append", default=[], help="extra path prefix that must not change")
    parser.add_argument("--allow", action="append", default=[], help="file whose count change was reviewed by hand (new prose, test fixture); list each in the move log")
    parser.add_argument("--remap-history", action="store_true", help="retarget history links to --part-file by heading title, then check")
    args = parser.parse_args()
    root = args.root.resolve()
    mapping = parse_map(args.map)
    if args.remap_history:
        if not args.part_file:
            parser.error("--remap-history needs --part-file")
        rels = [p for p in git("ls-files", "-z", root=root).split("\0") if p and is_history(p) and p.endswith(".md")]
        for rel in remap_history(root, args.base, args.part_file, rels):
            print(f"remapped: {rel}")
    findings = check(root, args.base, mapping, args.part_file, FROZEN_DEFAULT + tuple(args.frozen), frozenset(args.allow))
    for line in findings:
        print(f"FAIL: {line}")
    print(f"ARTICLE-RENUMBER-CHECK-01: {'FAIL' if findings else 'PASS'} ({len(findings)} finding(s))")
    return 1 if findings else 0


if __name__ == "__main__":
    raise SystemExit(main())

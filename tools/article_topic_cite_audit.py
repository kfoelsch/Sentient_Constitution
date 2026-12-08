#!/usr/bin/env python3
"""Flag a Part D Article number beside another Part D Article's topic words."""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path

_TOOLS = Path(__file__).resolve().parent
if str(_TOOLS) not in sys.path:
    sys.path.insert(0, str(_TOOLS))

from corpus_paths import binding_corpus_scope  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
RULE = "PART-D-TOPIC-01"
ROMANS = "XVIII|XIX|XXIII|XXII|XXI|XX"
ARTICLE_RE = re.compile(rf"\bArticles?\s+(?:\*\*)?({ROMANS})(?:-([A-Z]))?(?:\*\*)?(?![A-Za-z0-9_])")
BARE_RE = re.compile(rf"(?<![A-Za-z0-9_])({ROMANS})(?:-([A-Z]))?(?![A-Za-z0-9_])")
TOPICS = {
    "XVIII": re.compile(r"\baudit(?:ability|able|s)?\b|\bverification\b|duties to give facts", re.I),
    "XIX": re.compile(r"\blifecycle\b|\bdeployment\b|\brollback\b|\breversib\w*|environment separation|misclassification", re.I),
    "XX": re.compile(r"info-sphere|\bepistemic\b|scientific publication|\breplication\b|\bplurality\b", re.I),
    "XXI": re.compile(r"\binnovation\b|\bexperimentation\b|\bcreative\b|\bsandbox\w*\b|anti-enclosure|\binventions\b|step-up", re.I),
    "XXII": re.compile(r"\bforce\b|\barmed\b|\bmilitary\b|\blethal\b|\bcoercion\b|\bcoercive\b|\bconscription\b|act records?", re.I),
    "XXIII": re.compile(r"\bsecurity\b|\bintelligence\b|\bcovert\b|\bespionage\b|secret police|\bvetting\b", re.I),
}
LEGIT_PATTERNS = {
    # Article XX-B expressly owns transparency, auditability, and contestability
    # within the Info-Sphere floor; those title words can overlap the audit Article.
    "XX": re.compile(r"\bArticle\s+XX-B\b.*\b(?:transparency|contestability)\b", re.I),
}


@dataclass(frozen=True)
class Finding:
    file: str
    line: int
    cited: str
    owner: str
    text: str

    def format(self) -> str:
        return (f"{self.file}:{self.line}: {RULE}: Article {self.cited} is cited beside {self.owner} topic wording; "
                f"review the number: {self.text[:160]!r}")


def _citations(line: str) -> list[str]:
    cites = [m.group(1) for m in ARTICLE_RE.finditer(line)]
    if not cites:
        return []
    # Article lists commonly elide the repeated word Article after a comma,
    # slash, or conjunction (for example, "Articles XVIII, XIX, and XX").
    first = ARTICLE_RE.search(line)
    assert first is not None
    tail = line[first.end():]
    for m in BARE_RE.finditer(tail):
        prefix = tail[max(0, m.start() - 24):m.start()]
        if re.search(r"(?:,|/|\band\s*)\s*$", prefix, re.I):
            cites.append(m.group(1))
    return cites


def scan_text(rel: str, text: str) -> list[Finding]:
    findings: list[Finding] = []
    for no, line in enumerate(text.splitlines(), 1):
        if re.match(r"^\s*#{3,4}\s+Article\s+", line):
            continue
        cites = _citations(line)
        if not cites:
            continue
        present = {roman for roman, pattern in TOPICS.items() if pattern.search(line)}
        for cited in cites:
            legit = LEGIT_PATTERNS.get(cited)
            if legit is not None and legit.search(line):
                continue
            wrong = sorted(present - {cited})
            if cited not in present and wrong:
                owner = ", ".join(f"Article {roman}" for roman in wrong)
                findings.append(Finding(rel, no, cited, owner, line.strip()))
    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--advisory", action="store_true", help="Report findings without failing.")
    args = parser.parse_args()
    root = args.root.resolve()
    findings: list[Finding] = []
    for rel in binding_corpus_scope(root):
        path = root / rel
        if path.is_file() and path.suffix == ".md":
            findings.extend(scan_text(rel, path.read_text(encoding="utf-8")))
    if not findings:
        print(f"PASS: {RULE} — no Part D Article is cited beside another Part D Article's topic wording.")
        return 0
    for finding in findings:
        print("  " + finding.format())
    status = "ADVISORY" if args.advisory else "FAIL"
    print(f"{status}: {RULE} — {len(findings)} finding(s).")
    return 0 if args.advisory else 1


if __name__ == "__main__":
    raise SystemExit(main())

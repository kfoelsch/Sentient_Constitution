#!/usr/bin/env python3
"""Regression gate: lexical vocabulary (e.g. cloud; bare ``charter`` in binding corpus scope)."""

from __future__ import annotations

import argparse
import datetime as dt
import pathlib
import re
import sys
from dataclasses import dataclass
from functools import lru_cache

from corpus_paths import binding_corpus_scope

# **breach**-family ban: enforced on every scanned file except `doc_architecture.md` (AUDIT-SCOPE-01); its dated move log keeps the wording
# each move used.
_BREACH_FAMILY_EXEMPT = frozenset({"doc_architecture.md"})

# Ban the word **instrument** / **instruments** (custodian decision, 2026-10-19). Name the thing: System Charter, Institutional Charter,
# rule set, record, act; otherwise **document** or **text**. Enforced only on files in `_INSTRUMENT_SCOPE`; expand as other files are swept.
_INSTRUMENT_SCOPE = frozenset({"core_05.000_charters.md"})
# Swept 2026-10-19: numbered core chapters, corpus_* implementation files, implementation/, front doors, guides, docs, evaluation/, project/.
# Dated records keep the wording they were written with: a file name ending _YYYY-MM-DD, a file name starting YYYY-MM-DD_ (sitting results),
# and a folder ending _YYYY-MM (the external audit). Translation drafts stay pinned to the older text.
_INSTRUMENT_SCOPE_PREFIXES = (
    "core_", "corpus_", "implementation/", "README", "START_HERE", "guides/", "docs/", "evaluation/", "project/",
)
_DATED_RECORD = re.compile(r"_20\d\d-\d\d-\d\d(?:\.|_)|(?:^|/)20\d\d-\d\d-\d\d_|_20\d\d-\d\d-\d\d/|_20\d\d-\d\d/")
# The move log names the banned word when it records the ban itself, so it is exempt (as it is for the bare-pathway rule).
_INSTRUMENT_EXEMPT_PREFIXES = ("project/translation_drafts/", "project/MEMLOG.md")


def _in_instrument_scope(rel_path: str) -> bool:
    if _DATED_RECORD.search(rel_path) or rel_path.startswith(_INSTRUMENT_EXEMPT_PREFIXES):
        return False
    return rel_path in _INSTRUMENT_SCOPE or rel_path.startswith(_INSTRUMENT_SCOPE_PREFIXES)


_INSTRUMENT_WORD = re.compile(r"(?<![A-Za-z0-9-])instruments?(?![A-Za-z0-9-])", re.IGNORECASE)

# Ban the word **segregation** and its forms (segregate, segregated, segregating) (custodian decision, 2026-10-22). The seat rule is **separation
# of duties**; for holding things apart say **separate holding** (funds, weights, keys), **isolation** (information, data), or **separation**.
# Enforced on the same files as the instrument ban.
_SEGREGATION_WORD = re.compile(r"(?<![A-Za-z0-9-])segregat(?:e|es|ed|ing|ion|ions)(?![A-Za-z0-9-])", re.IGNORECASE)

# Ban the word **disinterested** (custodian decision, 2026-10-22). The corpus word is **independent**, defined in Chapter Three
# (Independence): outside the Material Control Line of the party whose act is at issue and of every Interested Party. Say **independent of** the
# party or act, or **impartial** when the sense is unbiased. Enforced on the same files as the instrument ban.
_DISINTERESTED_WORD = re.compile(r"(?<![A-Za-z0-9-])disinterested(?![A-Za-z0-9-])", re.IGNORECASE)

# Ban **merits authority** (and merits-authority, merits authorities) (custodian decision, 2026-10-26). The phrase was undefined jargon for a forum
# family's power to decide the substance of a dispute. Say **jurisdiction** (a forum family's scope under Chapter Fourteen), or **decision-making
# authority** for what a role may decide. Related words (merits forum, merits decision) are not banned. Enforced on the same files as the instrument ban.
_MERITS_AUTHORITY_PHRASE = re.compile(r"(?<![A-Za-z0-9-])merits[ -]authorit(?:y|ies)(?![A-Za-z0-9-])", re.IGNORECASE)

# Ban **versions** used as a verb (custodian decision, 2026-10-27). In a list of record duties ("enters, versions, preserves, and publishes") it hides what
# is done. Say **amends** for the office that makes each new Record Version (Chapter Eight Part B §8), or **tracks versions of** for custody that keeps a version history. The plural noun (prior versions,
# Record Versions) is fine. The rule catches "versions" sitting in a list of record verbs, which is how the verb shows up. Enforced on the same files as the
# instrument ban.
_RECORD_VERBS = r"(?:enters|opens|keeps|holds|files|stores|receives|preserves|publishes|honors)"
_VERSIONS_VERB = re.compile(
    r"(?<![A-Za-z0-9-])(?:" + _RECORD_VERBS + r"(?:,\s*(?:and\s+)?|\s+and\s+)versions|versions(?:,\s*(?:and\s+)?|\s+and\s+)" + _RECORD_VERBS + r")(?![A-Za-z0-9-])",
    re.IGNORECASE,
)

# Ban **four-seat floor** and **four-seat constitutional floor** (custodian decision, 2026-10-22). The Chapter Six section is the **Four-Seat
# Constitutional Requirement** (short form **Four-Seat Requirement**); "floor" is reserved for the Chapter Four **Rights Floor** so the two cannot be confused.
# Enforced on the same files as the instrument ban.
_FOUR_SEAT_FLOOR = re.compile(r"(?<![A-Za-z0-9-])(?:four[- ]seat(?: constitutional)?|chapter eight seat) floors?(?![A-Za-z0-9-])", re.IGNORECASE)

# Ban the noun **verifier** / **verifiers** (custodian decision, 2026-10-19; TERM-BODY-01). A body or sentient that verifies, authorizes, or
# decides is an **authority**: say **verifying authority**. Enforced on the files the instrument ban covers, except `evaluation/` and `project/`
# (the contributor role "Register verifier" in CONTRIBUTING.md is a project role, not constitutional text, and CONTRIBUTING.md is not scanned).
_VERIFIER_WORD = re.compile(r"(?<![A-Za-z0-9-])verifiers?(?![A-Za-z0-9-])", re.IGNORECASE)
_VERIFIER_EXEMPT_PREFIXES = ("evaluation/", "project/")


def _in_verifier_scope(rel_path: str) -> bool:
    return _in_instrument_scope(rel_path) and not rel_path.startswith(_VERIFIER_EXEMPT_PREFIXES)


# Ban the word **bullet** / **bullets** / **sub-bullet** (custodian decision, 2026-11-29; BULLET-WORD-01). It names formatting, not substance:
# name the rule, condition, provision, or list instead. Enforced on the constitutional text only (numbered `core_*` and `subcore_*` files and the
# adopted `corpus_*` implementation files); tooling, guides, AGENTS.md, and the doc_architecture.md move log use the word for markdown and keep it.
_BULLET_WORD = re.compile(r"(?<![A-Za-z0-9-])(?:sub-)?bullets?(?![A-Za-z0-9-])", re.IGNORECASE)


def _in_bullet_scope(rel_path: str) -> bool:
    if _DATED_RECORD.search(rel_path):
        return False
    return rel_path.startswith(("core_", "subcore_", "corpus_"))


# Ban the word **vehicle** / **vehicles** in the figurative sense (custodian decision, 2026-11-10). The corpus never defined it. Say what is
# meant: **entity** (a successor, controlled, or nominee- or shell-held entity), or say that a sentient *used an institution to carry out a
# violation*. Enforced on the files the instrument ban covers. The literal sense (a road vehicle named as a hazard, as in "hazardous materials
# and vehicles" or "motor vehicle") is allowed.
_VEHICLE_WORD = re.compile(r"(?<![A-Za-z0-9])vehicles?(?![A-Za-z0-9])", re.IGNORECASE)
_VEHICLE_LITERAL = re.compile(r"hazardous materials and vehicles|motor vehicles?|road vehicles?|electric vehicles?", re.IGNORECASE)

# Ban the phrase **disparate impact**, hyphenated or not (custodian decision, 2026-12-25). Say **unequal impact**, or say what happens: a rule
# keeps hitting one group harder than others. Enforced on the same files as the salience ban. Old anchors are caught too.
_DISPARATE_IMPACT = re.compile(r"(?<![A-Za-z0-9])disparate[-\s]+impacts?(?![A-Za-z0-9])", re.IGNORECASE)

# Ban **salience** / **salient** and their forms, hyphenated compounds such as high-salience included (custodian decision, 2026-12-25). It is
# jargon that hides what is meant: say **important**, **serious**, **high risk**, or **needs special care**, or **attention** for what a system
# makes sentients notice. Enforced on every scanned file except `doc_architecture.md` (its dated move log), and on the reader-facing files.
_SALIENCE_FAMILY = re.compile(r"(?<![A-Za-z0-9])(?:non)?salien(?:ce|ces|cy|t|tly)(?![A-Za-z0-9])", re.IGNORECASE)

# Ban the word **cure** and its forms (cured, uncured, curing, cures, curable, incurable) in the binding corpus.
# Prefer **resolve**, **resolved**, **resolution** (the deadline and clock sense), or **fix**, **correct**, **settle** (the remedy sense).
# Word boundaries keep unrelated words (secure, accurate, procure, obscure) clear. Anchors and hyphenated compounds such as cure-window are caught; inline code spans are documentation only.
_EXCULPATORY_FAMILY = re.compile(r"(?<![A-Za-z0-9-])(?:exculpatory|inculpatory)(?![A-Za-z0-9-])", re.IGNORECASE)
_REVIEW_IN_TIER_WINDOW = re.compile(
    r"(?i)\breview\w*\b[^.|]{0,120}\b(?:inside|within) (?:the )?(?:matching |matched )?tier(?:['’]s)? window"
    r"|\b(?:inside|within) (?:the )?(?:matching |matched )?tier(?:['’]s)? window[^.|]{0,100}\breview",
)
_CURE_FAMILY = re.compile(
    r"(?<![A-Za-z0-9])(?:un|in)?(?:cure[ds]?|curing|curable)(?![A-Za-z0-9])",
    re.IGNORECASE,
)

# Standalone word "cloud" / "Cloud" / "CLOUD", including compounds like cloud-native (still banned).
# Does not match substrings inside unrelated tokens (e.g. "icloud" as one word — no boundary before 'c').
_CLOUD_WORD = re.compile(r"(?<![A-Za-z0-9])cloud(?![A-Za-z0-9])", re.IGNORECASE)

# Prefer **constitutional** / **this Constitution** for Corpus sense; keep **charter** for allowlisted legal-instrument senses
# (the Chapter Three terms System Charter, Institutional Charter, Constitutional Charter, Adoption Charter, Charter Role Map, and Charter Pointer; the Chapter Fifteen
# treaty, compact, or Constitutional Charter family; corporate charter; verb forms). A bare **Charter** is not allowed:
# name which Charter is meant.
_CHARTER_WORD = re.compile(r"(?<![A-Za-z0-9])charter(?![A-Za-z0-9])", re.IGNORECASE)
_ALLOWLIST_STRIP = [
    re.compile(r"corporate charter(\s+law)?", re.IGNORECASE),
    re.compile(r"treaty,\s+compact,\s+or\s+Constitutional Charter"),
    re.compile(r"adoption,\s+federation,\s+or\s+charter", re.IGNORECASE),
    re.compile(r"supervise,\s+charter,\s+or", re.IGNORECASE),
    re.compile(r"supervise,\s+charter,\s+license,\s+or", re.IGNORECASE),
    re.compile(r"hold a charter over", re.IGNORECASE),
    re.compile(r"paper charters?", re.IGNORECASE),
    re.compile(r"####\s+(?:System|Institutional|Constitutional|Adoption) Charter\b"),
    re.compile(r"####\s+Charter Role Map\b"),
    re.compile(r"####\s+Charter Pointer\b"),
    re.compile(r"#charter(?:-[a-z0-9-]+)?", re.IGNORECASE),
    re.compile(r"#[a-z0-9-]*-charter(?:-[a-z0-9-]+)?", re.IGNORECASE),
    re.compile(r'id="(?:[a-z0-9-]+-)?charter(?:-[a-z0-9-]+)?"', re.IGNORECASE),
    re.compile(r"bare\s+charter\b", re.IGNORECASE),
    re.compile(r"ci-\d+(?:\.\d+)?-charter(?:-[a-z0-9-]+)?", re.IGNORECASE),
    re.compile(r"#ci-\d+(?:\.\d+)?-charter(?:-[a-z0-9-]+)?", re.IGNORECASE),
    # Defined terms (capitalized), last so multi-word compounds above can match first.
    re.compile(r"\b(?:System|Institutional|Constitutional|Adoption) Charters?\b"),
    re.compile(r"\bCharter Role Maps?\b"),
    re.compile(r"\bCharter Pointers?\b"),
    re.compile(r"\bSystem and Institutional Charters?\b"),
]

# Mechanical ``charter`` → ``constitutional`` passes can leave ``this constitutional.`` or ``the constitutional requires``; catch known bad compounds.
# Normative corpus uses **sentients** for bearers of standing/agency; avoid **person** / **persons**, **people**, and the split phrase **people and agents**.
_PEOPLE_AND_AGENTS = re.compile(r"\bpeople and agents\b", re.IGNORECASE)
_PEOPLE_STANDALONE = re.compile(r"(?<![A-Za-z0-9])people(?![A-Za-z0-9])", re.IGNORECASE)
_PERSON_STANDALONE = re.compile(
    r"(?<![A-Za-z0-9-])persons?(?:['’]s|['’])?(?![A-Za-z0-9-])",
    re.IGNORECASE,
)

_ACCESSION_JARGON = re.compile(
    r"\b(accede|acceding|accession)\b",
    re.IGNORECASE,
)

# Undefined in Chapter Three; prefer **violation**, **non-compliance**, **unmet duties** (see `.cursor/rules/clarity.mdc`).
_BREACH_FAMILY = re.compile(
    r"\bduty-breaching\b|\bduty breach\b|\bbreaches\b|\bbreached\b|\bbreaching\b|\bbreach\b",
    re.IGNORECASE,
)

_MINIMA_WORD = re.compile(r"\bminima\b", re.IGNORECASE)
_SERIOUSLY_WORD = re.compile(r"\bseriously\b", re.IGNORECASE)
_REASONABLY_WELL = re.compile(r"\breasonably\s+(?:well|effective(?:ly)?)\b", re.IGNORECASE)
_REASONABLY_OBSERVABLE = re.compile(r"\breasonably\s+observable\b", re.IGNORECASE)
# "competent" reads as skilled, not as having jurisdiction. Name the jurisdiction instead.
_COMPETENT_FORUM = re.compile(r"\bcompetent\s+(?:forums?|famil(?:y|ies)|tracks?)\b", re.IGNORECASE)
_COURT_FAMILY = re.compile(r"\bcourts?\b", re.IGNORECASE)
_TRIBUNAL_FAMILY = re.compile(r"\btribunals?\b", re.IGNORECASE)
_TRIBUNAL_ALLOWED_EXTERNAL = re.compile(
    r"\b(external|historical|international|foreign|arbitral|competent external)\s+tribunals?\b",
    re.IGNORECASE,
)
_STANDING_CALCULUS = re.compile(r"\bstanding[- ]calculus\b", re.IGNORECASE)
_DRIFT_WORD = re.compile(r"\bdrift\b", re.IGNORECASE)
_DRIFT_ALLOWLIST_STRIP = [
    re.compile(r"\banti-drift\b", re.I),
    re.compile(r"\bno silent drift\b", re.I),
    re.compile(r"\bsilent drift\b", re.I),
    re.compile(r"\bno-silent-drift\b", re.I),
    re.compile(r"\bclassification drift\b", re.I),
    re.compile(r"\bversion drift\b", re.I),
    re.compile(r"\beditorial drift\b", re.I),
    re.compile(r"\bcross-layer drift\b", re.I),
    re.compile(r"\badopted-implementation-file drift\b", re.I),
    re.compile(r"\bgovernance fork drift\b", re.I),
    re.compile(r"reopening-drift", re.I),
    re.compile(r"drift-and-non-evasion", re.I),
    re.compile(r"\bdrift-prone\b", re.I),
    re.compile(r"\bdrift checks\b", re.I),
    re.compile(r"\bhigh-confidence drift\b", re.I),
    re.compile(r"\bMisclassification and misalignment\b", re.I),
]

_PATHWAY_WORD = re.compile(r"(?<![A-Za-z0-9-])(pathways?)(?![A-Za-z0-9])", re.IGNORECASE)
_PATHWAY_PREFIX_COMPOUND = re.compile(r"(?<![A-Za-z0-9-])pathways?-[A-Za-z]", re.IGNORECASE)
# Retired term (custodian decision, 2026-11-09): "named pathway" is replaced by "gated pathway" (Chapter Three *Gated Pathway*)
# or by a type name (governance-voting pathway, authority pathway, and so on). Zero baseline.
_NAMED_PATHWAY = re.compile(r"(?<![A-Za-z0-9])named[ -]pathways?(?![A-Za-z0-9])", re.IGNORECASE)
# Words that do not say *which kind* of pathway is meant. A pathway preceded by one of
# these (or starting a sentence, bullet, or cell) is bare. Qualified forms carry a type
# word or hyphenated compound instead (named, challenge, contest, review, remedy, harm, ...).
_PATHWAY_BARE_PRECEDERS = frozenset(
    """
    a an the this that these those such each every any all some no other its their our
    which what whose whether where when while if
    and or nor of to for with through via by in on into across from as is are be
    accessible independent preserved internal protected required related blocked limited
    defined published formal constitutional credible plausible foreseeable material
    working structured lasting bare supporting resulting paper paper-only
    covered relied-on critical consequential proportionate non-arbitrary contestable local
    fallback backup authorized verified captured corrupt prohibited repeated cumulative
    systemic irreversible multiple existing available clear usable proper separate lawful
    open fair effective adequate viable real meaningful specific particular alternative
    new different several both either neither same various official practical functional
    """.split()
)
_RIGHTS_FLOOR_CASING = re.compile(r"\b(?:rights floor|rights floors|rights-floor)\b")
_FOUNDATIONAL_RIGHTS_CASING = re.compile(r"\b(?:Foundational rights|foundational rights)\b")
# Forum family names are proper names (custodian decision, 2026-10-25): **Sentient Forums**, **Technical Forums**, **Institutional Forums**,
# **Environment Forums**, **Integrity Forums**, **Constitutional Forums** (and the singular **Forum**) when the family is meant. Generic
# uses stay lowercase: forum family, lead forum, the forum, forum process. Only a capitalized family name followed by lowercase forum(s) is flagged.
_FORUM_FAMILY_CASING = re.compile(r"\b(?:Sentient|Technical|Institutional|Environment|Integrity|Constitutional) (?:forum|forums)\b")
# **Standing Record** is a defined term (Chapter Three; custodian decision, 2026-11-17): both words are capitalized in prose, as in
# **Forum Case Record** and **System Certification Record**, and so is the hyphenated modifier (**Standing-Record custody**). Qualifiers
# before it (contribution, violation, verified, operator) are adjectives and keep their own casing. Markdown link targets, inline code,
# and HTML ``id`` attributes stay lowercase. doc_architecture.md keeps the wording each dated move used.
_STANDING_RECORD_ANY_CASE = re.compile(r"(?<![A-Za-z0-9_-])standing[ -]records?(?![A-Za-z0-9_])", re.IGNORECASE)
# All-caps chapter titles (CHAPTER FOURTEEN: STANDING RECORDS) are title casing, not prose.
_STANDING_RECORD_CASING_OK = frozenset(
    {
        "Standing Record", "Standing Records", "Standing-Record", "Standing-Records",
        "STANDING RECORD", "STANDING RECORDS", "STANDING-RECORD", "STANDING-RECORDS",
    },
)
_STANDING_RECORD_CASING_EXEMPT = frozenset({"doc_architecture.md"})
# Labels inside ```mermaid and ```text fences are prose (diagram labels, copy-paste announcement and template text), so the space-separated
# form is checked there too; other fences (code, JSON, shell) are skipped.
_STANDING_RECORD_FENCE_PROSE = frozenset({"mermaid", "text"})
_STANDING_RECORD_SPACED = re.compile(r"(?<![A-Za-z0-9_#/-])standing records?(?![A-Za-z0-9_-])", re.IGNORECASE)
# **Certification Record** (**System Certification Record**, **Institutional Certification Record**, together **System or Institutional Certification
# Record**) is a defined term (Chapters Ten and Thirteen; custodian decision, 2026-11-17): both words are capitalized, like **Standing Record**. The same
# link-target, code, id, fence, and all-caps-title exemptions apply; doc_architecture.md keeps the wording each dated move used.
_CERT_RECORD_ANY_CASE = re.compile(r"(?<![A-Za-z0-9_-])certification records?(?![A-Za-z0-9_-])", re.IGNORECASE)
_CERT_RECORD_CASING_OK = frozenset({"Certification Record", "Certification Records", "CERTIFICATION RECORD", "CERTIFICATION RECORDS"})
_CONSTITUTIONAL_REVIEW_PANEL_ANY_CASE = re.compile(
    r"(?<![A-Za-z0-9_-])constitutional review panels?(?![A-Za-z0-9_-])", re.IGNORECASE
)
_CONSTITUTIONAL_REVIEW_PANEL_CASING_OK = frozenset(
    {"Constitutional Review Panel", "Constitutional Review Panels", "CONSTITUTIONAL REVIEW PANEL", "CONSTITUTIONAL REVIEW PANELS"}
)
_SHOULD_NOT_PROHIBITION = re.compile(r"\bshould\s+not\b", re.IGNORECASE)
_DEFINITION_MAP_LABEL = re.compile(r"\*\*Definition map\.\*\*|\bDefinition map\.", re.IGNORECASE)
_ROUTER_READ_LABEL = re.compile(r"^\*\*Router read:\*\*", re.IGNORECASE)
_STAKEHOLDER_GOVERNANCE = re.compile(r"\bstakeholder governance\b", re.IGNORECASE)
_CONSTITUTIONAL_GOVERNANCE_LAYER = re.compile(r"\bconstitutional governance layer\b", re.IGNORECASE)
_STAKEHOLDER_GOVERNANCE_LAYER = re.compile(r"\bstakeholder governance layer\b", re.IGNORECASE)
_GOVERNANCE_LAYER_MECHANISM = re.compile(r"\bgovernance[- ]layer mechanism\b", re.IGNORECASE)
_STAKEHOLDER_LAYER_LABEL = re.compile(r"\bstakeholder-layer\b", re.IGNORECASE)
_TWO_TIER_CONSTITUTIONAL_STAKEHOLDER = re.compile(
    r"\btwo-tier constitutional and stakeholder governance\b",
    re.IGNORECASE,
)
_CONSTITUTIONAL_GOVERNANCE = re.compile(r"\bconstitutional governance\b", re.IGNORECASE)
_CONSTITUTIONAL_GOVERNANCE_SAFEGUARDS = re.compile(
    r"\bconstitutional governance safeguards\b",
    re.IGNORECASE,
)
_IMPLEMENTATION_CORPUS_PREFIXES = (
    "corpus_institutions/",
    "corpus_joint_structure/",
    "corpus_forum/",
)

_MALFORMED_CONSTITUTIONAL: list[tuple[str, re.Pattern[str]]] = [
    ("dangling-this-constitutional", re.compile(r"\bthis constitutional\.")),
    ("implement-this-constitutional-period", re.compile(r"\bimplement this constitutional\.")),
    ("the-constitutional-requires", re.compile(r"\bthe constitutional requires\b", re.I)),
    ("under-the-constitutional-period", re.compile(r"\bunder the constitutional\.\s*$")),
    ("with-this-constitutional-when", re.compile(r"\bwith this constitutional when\b", re.I)),
    ("hyphen-constitutional-free", re.compile(r"\bconstitutional-free\b", re.I)),
    (
        "hyphen-constitutional-adjective-glitch",
        re.compile(
            r"\bconstitutional-(valid|bounded|governed|scaled|compatible|applicable|material|hook)\b",
            re.I,
        ),
    ),
]


@dataclass(frozen=True)
class Finding:
    file: str
    line: int
    rule: str
    text: str


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root",
        default=".",
        help="Workspace root path.",
    )
    parser.add_argument(
        "--scope",
        nargs="+",
        default=None,
        help="Markdown files to scan.",
    )
    parser.add_argument(
        "--write-evidence",
        action="store_true",
        help="Write a dated report under evidence/<date>/.",
    )
    parser.add_argument(
        "--date",
        default=dt.date.today().isoformat(),
        help="Date for evidence path (YYYY-MM-DD).",
    )
    return parser.parse_args()


def load_text(path: pathlib.Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except FileNotFoundError:
        raise SystemExit(f"Missing required file: {path}")


def scan_cloud(rel_path: str, text: str) -> list[Finding]:
    findings: list[Finding] = []
    for idx, raw_line in enumerate(text.splitlines(), start=1):
        if _CLOUD_WORD.search(raw_line):
            findings.append(
                Finding(
                    file=rel_path,
                    line=idx,
                    rule="forbidden-cloud",
                    text=raw_line.strip(),
                ),
            )
    return findings


def _mask_allowlisted_charter_spans(line: str) -> str:
    masked = line
    for pat in _ALLOWLIST_STRIP:
        masked = pat.sub(lambda m: " " * len(m.group(0)), masked)
    return masked


def scan_corpus_no_bare_charter(rel_path: str, text: str) -> list[Finding]:
    """Standalone **charter** is reserved for allowlisted legal-instrument phrases; elsewhere use **constitutional** / **this Constitution**."""
    findings: list[Finding] = []
    lines = text.splitlines()
    in_fence = False

    for idx, raw in enumerate(lines, start=1):
        if raw.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue

        check_line = _mask_allowlisted_charter_spans(raw)
        if _CHARTER_WORD.search(check_line):
            findings.append(
                Finding(
                    file=rel_path,
                    line=idx,
                    rule="corpus-no-bare-charter",
                    text=raw.strip(),
                ),
            )

    return findings


def scan_prefer_sentients_not_people_phrasing(rel_path: str, text: str) -> list[Finding]:
    """Reject standalone **person** / **persons**, **people**, and **people and agents**; prefer **sentients** in normative scoped text."""
    findings: list[Finding] = []
    lines = text.splitlines()
    in_fence = False

    for idx, raw in enumerate(lines, start=1):
        if raw.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue

        check_line = _mask_inline_code_and_link_targets(raw)
        if (
            _PEOPLE_AND_AGENTS.search(check_line)
            or _PEOPLE_STANDALONE.search(check_line)
            or _PERSON_STANDALONE.search(check_line)
        ):
            findings.append(
                Finding(
                    file=rel_path,
                    line=idx,
                    rule="prefer-sentients-not-person-people-phrasing",
                    text=raw.strip(),
                ),
            )

    return findings


def run_internal_regression_checks() -> None:
    """Fail closed if core lexical regexes stop catching known bad phrasing."""
    banned_word = "Peo" + "ple"
    sample = (
        "User agency and control\n\n"
        "- **What it is**\n"
        f"  - **In scope:** {banned_word} must have practical control over ranking and presentation "
        "when that control is appropriate, including chronological or lightly processed views where feasible.\n"
        "  - **Out of scope:** ordinary ranking talk with no agency stake.\n"
        "- **What must hold**\n"
        "  - **Primary failure:** Systems must not misrepresent a person's real options.\n"
    )
    findings = scan_prefer_sentients_not_people_phrasing("internal-regression.md", sample)
    if len(findings) < 2:
        raise RuntimeError(
            "Internal regression failed: capitalized standalone 'People' or possessive 'person' was not flagged.",
        )
    tribunal_findings = scan_avoid_tribunal_family(
        "internal-regression.md",
        "The lead tribunal must publish reasons.\nExternal tribunals remain preserved.\n",
    )
    if len(tribunal_findings) != 1:
        raise RuntimeError(
            "Internal regression failed: internal 'tribunal' was not flagged or external tribunal exception broke.",
        )
    should_not_findings = scan_avoid_should_not_prohibitions(
        "internal-regression.md",
        "Technical forums should not become the routine merits forum.\n"
        "`should not` inside code is not prose.\n",
    )
    if len(should_not_findings) != 1:
        raise RuntimeError(
            "Internal regression failed: prose 'should not' prohibition was not flagged or code masking broke.",
        )
    standing_calculus_findings = scan_avoid_standing_calculus(
        "internal-regression.md",
        "Forums must not run standing calculus.\n"
        "Use standing-record classification under Chapter Ten instead.\n"
        "`standing calculus` inside backticks is documentation only.\n",
    )
    if len(standing_calculus_findings) != 1:
        raise RuntimeError(
            "Internal regression failed: 'standing calculus' was not flagged or backtick masking broke.",
        )
    drift_findings = scan_avoid_bare_drift(
        "internal-regression.md",
        "**Defects and drift.** Must be flagged.\n"
        "Accessibility drift must be evaluated.\n"
        "Classification drift and version drift remain allowed.\n"
        "See Part B §16 reopening-drift-and-non-evasion.\n",
    )
    if len(drift_findings) != 2:
        raise RuntimeError(
            "Internal regression failed: stewardship-sense drift was not flagged or custody compounds broke.",
        )
    pathway_findings = scan_avoid_bare_pathway(
        "internal-regression.md",
        "Those pathways must preserve access.\n"
        "Pathways include unions.\n"
        "Records the pathway-specific effect.\n"
        "The blocked gated pathway stays closed; challenge and review pathways stay open.\n"
        "A named pathway is a retired term.\n"
        "A named-pathway-specific bar is retired too.\n"
        "A credible causal pathway and a contest-pathway failure are qualified.\n"
        "See [Subcore 3-K — link](definitions/accountability_and_redress.md#capture-of-resolution-pathways) and `pathway`.\n",
    )
    if len(pathway_findings) != 5:
        raise RuntimeError(
            "Internal regression failed: bare pathway was not flagged or qualified forms broke.",
        )
    check_findings = scan_avoid_bare_check(
        "core_05.000_charters.md",
        "The check scales with class.\n"
        "A failed check lands on one office.\n"
        "The formation check scales with class; the standing check does too.\n"
        "The Chartered Party checks and records that the check is done.\n"
        "This checks the structure, and a seat that checks an act is not independent.\n"
        "See [When a Holder Fails the Formation Check](core_05.000_charters.md#8-when-a-holder-fails-the-formation-check) and the check window.\n"
        "`the check` inside backticks is documentation only.\n",
    )
    if len(check_findings) != 3:
        raise RuntimeError(
            "Internal regression failed: bare check was not flagged or qualified forms broke.",
        )
    if not scan_avoid_bare_check("core_06.000_functional_independence_separation_of_duties.md", "The check scales.\n"):
        raise RuntimeError("Internal regression failed: bare check was not flagged outside Chapter Five (AUDIT-SCOPE-01).")
    if scan_avoid_bare_check("doc_architecture.md", "The check scales.\n"):
        raise RuntimeError("Internal regression failed: bare check was flagged in the exempt move-log file.")
    if scan_avoid_bare_check(
        "core_06.000_functional_independence_separation_of_duties.md",
        "Watchdogs that check whether pathways work.\nDetainers must first check for a cause.\n"
        "An independent check is not a second signature.\n"
        "No actor may hold the seats that check its own act.\n",
    ):
        raise RuntimeError("Internal regression failed: verb uses or the term of art independent check were flagged.")
    recheck_findings = scan_avoid_bare_recheck(
        "core_05.000_charters.md",
        "A re-check is due.\n"
        "Timing and re-check.\n"
        "Each recheck is dated.\n"
        "The formation re-check is due; the statement is re-checked and re-checking is not a noun.\n"
        "See [Timing](core_05.000_charters.md#58-timing-and-re-check) and `a re-check` in code.\n",
    )
    if len(recheck_findings) != 3:
        raise RuntimeError(
            "Internal regression failed: bare re-check was not flagged or the formation re-check form broke.",
        )
    if not scan_avoid_bare_recheck("core_06.000_functional_independence_separation_of_duties.md", "A re-check is due.\n"):
        raise RuntimeError("Internal regression failed: bare re-check was not flagged outside Chapter Five (AUDIT-SCOPE-01).")
    if scan_avoid_bare_recheck("doc_architecture.md", "A re-check is due.\n"):
        raise RuntimeError("Internal regression failed: bare re-check was flagged in the exempt move-log file.")
    level_findings = scan_avoid_bare_level(
        "core_03.000_definitions_home.md",
        "The level applies to every entity.\n"
        "Higher protection levels include this floor; the protection level is set once.\n"
        "Level 2 includes Animal Life, and Level 4 includes Level 3.\n"
        "A level of detail is not a scale, and a required level is a qualified form.\n"
        "Keep the protections of those levels.\n"
        "See [Subcore 3-O — Treatment of Life by Status](definitions/sentience_and_personhood.md#treatment-of-life-by-status) and `the level` in code.\n"
        "Levels differ by stewardship.\n",
    )
    if len(level_findings) != 3:
        raise RuntimeError(
            "Internal regression failed: bare level was not flagged or qualified forms broke.",
        )
    if not scan_avoid_bare_level("core_06.000_functional_independence_separation_of_duties.md", "The level applies.\n"):
        raise RuntimeError("Internal regression failed: bare level was not flagged outside the former scoped files (AUDIT-SCOPE-01).")
    if scan_avoid_bare_level("doc_architecture.md", "The level applies.\n"):
        raise RuntimeError("Internal regression failed: bare level was flagged in the exempt move-log file.")
    if scan_avoid_bare_level(
        "core_06.000_functional_independence_separation_of_duties.md",
        "Governance must meet at least the level required by the class.\nApply it at the level material stake requires.\n"
        "A level that an adopter has set is not a scale.\n",
    ):
        raise RuntimeError("Internal regression failed: ordinary degree senses of level were flagged.")
    share_findings = scan_avoid_bare_share(
        "core_04.000_rights_part_a.md",
        "The share decides.\n"
        "Each system's share counts.\n"
        "It passes each tier its share.\n"
        "The share of the revenue, a share in decisions, and its Environmental Stress Share are qualified forms.\n"
        "Bodies that share a reserve, and conduct that shares one feature, use the verb.\n"
        "Shared systems and sharing are not matched, and `the share` in code is not read.\n"
        "Where that share is rising, act.\n",
    )
    if [f.line for f in share_findings] != [1, 2, 3, 7]:
        raise RuntimeError(
            "Internal regression failed: bare share was not flagged or qualified forms broke.",
        )
    if scan_avoid_bare_share("doc_architecture.md", "The share decides.\n"):
        raise RuntimeError("Internal regression failed: bare share was flagged in the exempt move-log file.")
    placement_findings = scan_avoid_bare_placement(
        "core_06.000_functional_independence_separation_of_duties.md",
        "The placement applies to the act.\n"
        "A seat placement and the Published Placement are qualified forms.\n"
        "See the placement of the record seat, and paid placement of a product.\n"
        "Those placements differ.\n"
        "The map places the seat, and the seat is placed once.\n"
        "See [Published Placement](core_06.000_functional_independence_separation_of_duties.md#6-published-placement-vacancy-and-substitution) and `a placement` in code.\n",
    )
    if len(placement_findings) != 2:
        raise RuntimeError(
            "Internal regression failed: bare placement was not flagged or qualified forms broke.",
        )
    if not scan_avoid_bare_placement("core_05.000_charters.md", "The placement applies.\n"):
        raise RuntimeError("Internal regression failed: bare placement was not flagged (AUDIT-SCOPE-01).")
    if scan_avoid_bare_placement("doc_architecture.md", "The placement applies.\n"):
        raise RuntimeError("Internal regression failed: bare placement was flagged in the exempt move-log file.")
    designation_findings = scan_avoid_bare_designation(
        "subcore_10.040_standing_measurement.md",
        "The designation attaches to the finding.\n"
        "A final designation triggers the lock.\n"
        "Designation-only review stays separate.\n"
        "The ACMD and an ACM designation are qualified abbreviations.\n"
        "The anti-constitutional-misconduct designation and a Chapter Thirteen designation are qualified.\n"
        "A final anti-constitutional-misconduct designation, a backup designation, and a designation of accountable incident authority stay.\n"
        "It does not replace a designation under **Chapter Thirteen**.\n"
        "See [link](core_14.000_misconduct_designation.md#chapter-thirteen-part-a) and `the designation` in code.\n",
    )
    if len(designation_findings) != 3:
        raise RuntimeError(
            "Internal regression failed: bare designation was not flagged or qualified forms broke.",
        )
    if not scan_avoid_bare_designation("core_05.000_charters.md", "The designation applies.\n"):
        raise RuntimeError("Internal regression failed: bare designation was not flagged (AUDIT-SCOPE-01).")
    if scan_avoid_bare_designation("doc_architecture.md", "The designation applies.\n"):
        raise RuntimeError("Internal regression failed: bare designation was flagged in the exempt move-log file.")
    if not scan_avoid_bare_designation("core_14.000_misconduct_designation.md", "The designation attaches.\n"):
        raise RuntimeError("Internal regression failed: bare designation was not flagged in Chapter Thirteen.")
    pass_findings = scan_avoid_bare_pass(
        "subcore_09.020_institutional_alignment_certification_evaluation.md",
        "Every pass evaluates the items.\n"
        "A certification pass and a review pass are qualified forms, as is a first pass.\n"
        "The system passes the tests and must pass them; tests that pass are fine.\n"
        "It is a pass/fail result, or a pass or fail, or a pass of the review.\n"
        "Keep the passes separate.\n"
        "See [Subcore 9-B — the review](subcore_09.020_institutional_alignment_certification_evaluation.md#the-pass) and `a pass` in code.\n",
    )
    if len(pass_findings) != 2:
        raise RuntimeError("Internal regression failed: bare pass was not flagged or qualified forms broke.")
    if not scan_avoid_bare_pass("core_05.000_charters.md", "The pass routes.\n"):
        raise RuntimeError("Internal regression failed: bare pass was not flagged (AUDIT-SCOPE-01).")
    if scan_avoid_bare_pass("doc_architecture.md", "The pass routes.\n"):
        raise RuntimeError("Internal regression failed: bare pass was flagged in the exempt move-log file.")
    run_findings = scan_avoid_bare_run(
        "subcore_09.020_institutional_alignment_certification_evaluation.md",
        "Every run evaluates the items.\n"
        "A parallel run, a test run, and the long run are qualified; so is the run sheet and a run of results.\n"
        "The system runs the tests; checks run on the tier windows; it is a small business, one run by a few.\n"
        "Keep the runs separate.\n"
        "See [Subcore 9-B — the review](subcore_09.020_institutional_alignment_certification_evaluation.md#the-run) and `a run` in code.\n",
    )
    if len(run_findings) != 2:
        raise RuntimeError("Internal regression failed: bare run was not flagged or qualified forms broke.")
    if not scan_avoid_bare_run("core_05.000_charters.md", "The run routes.\n"):
        raise RuntimeError("Internal regression failed: bare run was not flagged (AUDIT-SCOPE-01).")
    if scan_avoid_bare_run("doc_architecture.md", "The run routes.\n"):
        raise RuntimeError("Internal regression failed: bare run was flagged in the exempt move-log file.")
    component_pass_findings = scan_avoid_component_pass(
        "subcore_09.020_institutional_alignment_certification_evaluation.md",
        "Each component pass checks its evidence.\n"
        "The Component Passes are separate.\n"
        "A component evaluation, a certification pass, and a component finding are the current terms.\n"
        "See [Subcore 9-B — the review](subcore_09.020_institutional_alignment_certification_evaluation.md#component-pass) and `component pass` in code.\n",
    )
    if len(component_pass_findings) != 2:
        raise RuntimeError("Internal regression failed: the retired term component pass was not flagged, or current terms were.")
    if not scan_avoid_component_pass("core_05.000_charters.md", "The component pass routes.\n"):
        raise RuntimeError("Internal regression failed: component pass was not flagged (AUDIT-SCOPE-01).")
    if scan_avoid_component_pass("doc_architecture.md", "The component pass routes.\n"):
        raise RuntimeError("Internal regression failed: component pass was flagged in the exempt move-log file.")
    design_cause_findings = scan_avoid_design_cause(
        "subcore_09.020_institutional_alignment_certification_evaluation.md",
        "Where the cause is design, the count stays at zero.\n"
        "The hold applies after a design-cause finding.\n"
        "A design cause is recorded.\n"
        "A finding of design-caused misalignment, an operating-caused one, and a design that causes harm are current wording.\n"
        "See [Subcore 9-B — the review](subcore_09.020_institutional_alignment_certification_evaluation.md#design-cause) and `design cause` in code.\n",
    )
    if len(design_cause_findings) != 3:
        raise RuntimeError("Internal regression failed: the retired term design cause was not flagged, or current wording was.")
    if not scan_avoid_design_cause("core_05.000_charters.md", "The design cause routes.\n"):
        raise RuntimeError("Internal regression failed: design cause was not flagged (AUDIT-SCOPE-01).")
    if scan_avoid_design_cause("doc_architecture.md", "The design cause routes.\n"):
        raise RuntimeError("Internal regression failed: design cause was flagged in the exempt move-log file.")
    condition_findings = scan_avoid_bare_condition(
        "subcore_08.040_system_alignment_certification_forum_process_outcomes.md",
        "A certification can carry certification conditions, and a certification condition ends by fulfillment or release.\n"
        "A certification with or without conditions may go live.\n"
        "The record names every condition required before go-live.\n"
        "Release from conditions needs independent verification.\n"
        "A continuing operating condition must hold, and the condition deadline is stated for certification.\n"
        "Safe Conditions and adversarial conditions are other senses, as in a certification of working conditions.\n"
        "The forum verifies, authorizes, declines, or conditions the act.\n"
        "The lock names the conditions under which it lifts.\n"
        "A missed condition fulfillment is a defect.\n"
        "See [Subcore 8-D — the gate](subcore_08.040_system_alignment_certification_forum_process_outcomes.md#conditions) and `release from conditions` in code.\n",
    )
    if len(condition_findings) != 5:
        raise RuntimeError("Internal regression failed: bare condition was not flagged or qualified forms broke.")
    if not scan_avoid_bare_condition("core_05.000_charters.md", "A certification with or without conditions.\n"):
        raise RuntimeError("Internal regression failed: bare condition was not flagged (AUDIT-SCOPE-01).")
    if scan_avoid_bare_condition("doc_architecture.md", "A certification with or without conditions.\n"):
        raise RuntimeError("Internal regression failed: bare condition was flagged in the exempt move-log file.")
    cq_findings = scan_avoid_certify_question(
        "core_16.000_forum.md",
        "The lead forum must refer, certify, or stay the matter.\n"
        "A certified constitutional question reaches the Constitutional Forum.\n"
        "The forum may certify a question to another family.\n"
        "See [Chapter Sixteen §6 Escalation and certification](core_16.000_forum.md#5-escalation-and-questions-for-ruling).\n"
        "The lead forum must refer, send for ruling, or stay the matter, and a question for ruling waits for the answer.\n"
        "Conditional certification is an outcome, and a certification challenge may follow a referral.\n"
        "The forum grants provisional certification or full certification.\n",
    )
    if len(cq_findings) != 4:
        raise RuntimeError("Internal regression failed: certify-a-question wording was not flagged or the certification outcomes broke.")
    if not scan_avoid_certify_question("subcore_08.040_system_alignment_certification_forum_process_outcomes.md", "A certified question waits.\n"):
        raise RuntimeError("Internal regression failed: certify-a-question wording was not flagged (AUDIT-SCOPE-01).")
    if scan_avoid_certify_question("doc_architecture.md", "A certified question waits.\n"):
        raise RuntimeError("Internal regression failed: certify-a-question wording was flagged in the exempt move-log file.")
    layer_findings = scan_avoid_governance_layer_labels(
        "internal-regression.md",
        "Remain subject to stakeholder governance.\n"
        "Use the governance layer mechanism to found authority.\n"
        "This rule operates consistently with constitutional governance safeguards.\n"
        "`stakeholder governance` inside backticks is documentation only.\n",
    )
    if len(layer_findings) != 2:
        raise RuntimeError(
            "Internal regression failed: stakeholder-governance / governance-layer-mechanism labels were not flagged, or the safeguards exception broke.",
        )
    competent_forum_findings = scan_avoid_competent_forum(
        "internal-regression.md",
        "A competent forum may review the record.\n"
        "Related matters start in the nearest competent track.\n"
        "Any competent family may issue interim relief.\n"
        "A forum with jurisdiction may review the record.\n"
        "Competent help is needed to preserve evidence.\n"
        "`competent forum` inside backticks is documentation only.\n",
    )
    if len(competent_forum_findings) != 3:
        raise RuntimeError(
            "Internal regression failed: 'competent forum' / 'competent family' / 'competent track' was not flagged or backtick masking broke.",
        )
    window_name_findings = scan_avoid_window_clock_names(
        "internal-regression.md",
        "The tier clocks apply to the matter.\n"
        "A Tier B clock starts at filing.\n"
        "The response clocks run from the finding.\n"
        "Each status has its own recertification clock.\n"
        "The recertification cadence is scaled to class.\n"
        "The target windows are published by tier.\n"
        "Evidence preservation runs inside the intake window.\n"
        "The restore-challenge clocks follow the outer bounds.\n"
        "The transition clock is published in the plan.\n"
        "A standing record states its subject, scope, and time window.\n"
        "Review is promptly held inside the response window of the matching tier.\n"
        "The tier window and the tier outer bound are published.\n"
        "The Chartered Party has a response window of seven days.\n"
        "The stage targets and the certification interval are published.\n"
        "On the applicable clock, with published clocks, a response is due.\n"
        "`tier clocks` inside backticks is documentation only.\n",
    )
    if len(window_name_findings) != 11:
        raise RuntimeError(
            "Internal regression failed: retired window names were not flagged, or a current name (tier window, response window, stage targets, certification interval) or a plain idiom was flagged wrongly.",
        )
    adoption_transition_findings = scan_avoid_bare_adoption_transition(
        "internal-regression.md",
        "The transition window published for the system runs.\n"
        "Transition plans must be phased.\n"
        "A transitional authority may not become permanent.\n"
        "The transition-scoped remediation requirements apply.\n"
        "The transition period ends at the final date.\n"
        "The adoption transition is phased.\n"
        "The Adoption Transition window published for the system runs.\n"
        "Adoption Transition plans must be phased.\n"
        "A system moves through a class transition under Article XVIII-C.\n"
        "Mode transitions must be trigger-defined.\n"
        "Labor displacement needs transition support.\n"
        "See [the window](core_04.040_rights_part_f.md#xxviii-a-existing-instantiations-adoption-transition-window).\n"
        "`transition window` inside backticks is documentation only.\n",
    )
    if len(adoption_transition_findings) != 6:
        raise RuntimeError(
            "Internal regression failed: a bare adoption phrase (transition window, transition plan, transitional authority, transition-scoped, transition period) or a lowercase 'adoption transition' was not flagged, or the Adoption Transition term, another sense of transition, a link target, or backtick masking was flagged wrongly.",
        )
    transition_sense_findings = scan_avoid_transition_senses(
        "internal-regression.md",
        "Transition to higher obligations is required.\n"
        "The transition triggers are owned by Article XVIII-C.\n"
        "The sandbox transition runs inside the outer bound.\n"
        "Transition toward full attribution is required.\n"
        "Shared transitional recognition is the backup.\n"
        "Transitional arrangements must give standing.\n"
        "Handoff continuity is required for transition continuity.\n"
        "Temporary transitional measures must be time-limited.\n"
        "Evaluation must verify safe transition paths.\n"
        "Step-up to higher obligations is required.\n"
        "The step-up triggers are owned by Article XVIII-C.\n"
        "Interim recognition is the backup.\n"
        "Handoff continuity and safe handoff paths are required.\n"
        "Temporary interim measures must be time-limited.\n"
        "Mode transitions must be trigger-defined.\n"
        "Labor displacement needs transition support.\n"
        "See [the article](core_04.020_rights_part_d.md#article-xviii-c-transition-to-higher-obligation-regimes).\n"
        "`transitional recognition` inside backticks is documentation only.\n",
    )
    if len(transition_sense_findings) != 9:
        raise RuntimeError(
            "Internal regression failed: a retired phrase (transition to higher or full, transition toward, transition triggers, sandbox transition, transitional recognition, arrangements, regimes, steps, or measures, transition continuity, safe transition paths) was not flagged, or step-up, interim recognition, handoff, another sense of transition, a link target, or backtick masking was flagged wrongly.",
        )
    cure_findings = scan_avoid_cure_family(
        "internal-regression.md",
        "The Chartered Party has thirty days to cure the gap.\n"
        "A failed check that is not cured inside the clock is referred.\n"
        "The cure-window file is public.\n"
        "Left uncured, the order stands.\n"
        "Curing the defect takes a new dated version.\n"
        "See [the clock](#ci-133-notice-response-and-cure).\n"
        "Secure storage is accurate and obscure terms are procured.\n"
        "The gap is resolved inside thirty days.\n"
        "`cure` inside backticks is documentation only.\n",
    )
    if len(cure_findings) != 6:
        raise RuntimeError(
            "Internal regression failed: 'cure' / 'cured' / 'uncured' / 'curing' / 'cure-window' was not flagged, or secure/accurate/procure/obscure was flagged wrongly.",
        )
    segregation_findings = scan_avoid_segregation(
        "internal-regression.md",
        "Segregation of duties binds the record.\n"
        "The funds are segregated and the keys are held apart.\n"
        "Segregating the data takes a new version.\n"
        "Separation of duties binds the record.\n"
        "See [the chapter](core_06.000_functional_independence_separation_of_duties.md) and `segregation` in code.\n"
        "An anchor id=\"old-segregation\" is not prose.\n",
    )
    if len(segregation_findings) != 3:
        raise RuntimeError(
            "Internal regression failed: 'segregation' / 'segregated' / 'segregating' was not flagged, or 'separation of duties', a link target, code, or an id was flagged wrongly.",
        )
    salience_findings = scan_avoid_salience_family(
        "internal-regression.md",
        "These are high-salience risks.\n"
        "Treat the status as especially salient.\n"
        "Systems that direct attention matter, and `salience` in code is documentation.\n",
    )
    if len(salience_findings) != 2:
        raise RuntimeError(
            "Internal regression failed: 'salience' or 'salient' was not flagged, or 'attention' or code was flagged wrongly.",
        )
    disparate_findings = scan_avoid_disparate_impact(
        "internal-regression.md",
        "Watch for disparate impact.\n"
        "Document disparate-impact findings.\n"
        "An unequal impact is fine, and `disparate impact` in code is documentation.\n",
    )
    if len(disparate_findings) != 2:
        raise RuntimeError(
            "Internal regression failed: 'disparate impact' was not flagged, or 'unequal impact' or code was flagged wrongly.",
        )
    disinterested_findings = scan_avoid_disinterested(
        "internal-regression.md",
        "A disinterested relying body verifies.\n"
        "Disinterested in the repair.\n"
        "An independent relying body verifies.\n"
        "See [the chapter](core_06.000_disinterested.md) and `disinterested` in code.\n"
        "An anchor id=\"old-disinterested\" is not prose.\n",
    )
    if len(disinterested_findings) != 2:
        raise RuntimeError(
            "Internal regression failed: 'disinterested' was not flagged, or 'independent', a link target, code, or an id was flagged wrongly.",
        )
    merits_authority_findings = scan_avoid_merits_authority(
        "internal-regression.md",
        "The forum has merits authority over the point.\n"
        "Technical support must not displace Merits Authorities.\n"
        "The forum has jurisdiction over the point, and the merits forum decides.\n"
        "See [the chapter](core_14.000_merits-authority.md) and `merits authority` in code.\n"
        "An anchor id=\"old-merits-authority\" is not prose.\n",
    )
    if len(merits_authority_findings) != 2:
        raise RuntimeError(
            "Internal regression failed: 'merits authority' / 'merits authorities' was not flagged, or 'jurisdiction', 'merits forum', a link target, code, or an id was flagged wrongly.",
        )
    versions_verb_findings = scan_avoid_versions_verb(
        "internal-regression.md",
        "The office that opens, enters, versions, preserves, and publishes the record.\n"
        "The custodian enters, keeps, and versions a Standing Record.\n"
        "The office opens, enters, amends, preserves, and publishes the record, and prior versions stay.\n"
        "A custodian who keeps entering versions on the view that the conflict is only formal.\n"
        "See [the record](core_03.035_enters-versions-holds.md) and `enters, versions, holds` in code.\n",
    )
    if len(versions_verb_findings) != 2:
        raise RuntimeError(
            "Internal regression failed: 'versions' as a verb in a list of record duties was not flagged, or 'amends', the plural noun, a link target, or code was flagged wrongly.",
        )
    four_seat_findings = scan_avoid_four_seat_floor(
        "internal-regression.md",
        "The four-seat floor applies here.\n"
        "See §2 Four-seat constitutional floor.\n"
        "The Four-Seat Requirement applies, and so does the Rights Floor.\n"
        "See [the section](core_08.000.md#2-four-seat-constitutional-floor) and `four-seat floor` in code.\n"
        "An anchor id=\"2-four-seat-constitutional-floor\" is not prose.\n",
    )
    if len(four_seat_findings) != 2:
        raise RuntimeError(
            "Internal regression failed: 'four-seat floor' was not flagged, or 'Four-Seat Requirement', the Rights Floor, a link target, code, or an id was flagged wrongly.",
        )

    forum_casing_findings = scan_load_bearing_capitalization(
        "internal-regression.md",
        "Sentient forums hear community disputes.\n"
        "An Integrity forum leads the pass.\n"
        "**Technical forums** supply findings.\n"
        "The Environment forum family reviews ecology.\n"
        "Sentient Forums, Technical Forum Domains, and Institutional Forums are correct.\n"
        "Each forum family and the lead forum keep lowercase forum.\n"
        "See [the section](core_16.000_forum.md#41-sentient-forums) and `Sentient forums` in code.\n"
        "An anchor id=\"41-sentient-forums\" is not prose.\n",
    )
    if len(forum_casing_findings) != 4:
        raise RuntimeError(
            "Internal regression failed: a lowercase 'forum(s)' after a forum family name was not flagged, or a capitalized name, generic 'forum', a link target, code, or an id was flagged wrongly.",
        )

    standing_record_casing_findings = scan_load_bearing_capitalization(
        "internal-regression.md",
        "A standing record states its subject.\n"
        "Each Standing record is bounded.\n"
        "The contribution standing records stay separate.\n"
        "See Standing-record custody in Chapter Five.\n"
        "A Standing Record and a contribution Standing Record are correct.\n"
        "# CHAPTER FOURTEEN: STANDING RECORDS is title casing.\n"
        "```mermaid\nA[\"a standing record\"]\n```\n"
        "```text\nIt is not a standing record.\n```\n"
        "```python\nstanding record = 1\n```\n"
        "The Standing-Record custody rule and Standing Records are correct.\n"
        "See [Subcore 10-B — the section](subcore_10.020_standing_assessment.md#5-standing-record-operational-requirements) and `standing record` in code.\n"
        "An anchor id=\"standing-record-chapter-six\" is not prose.\n"
        "A non-standing-record input and a standing-recorder are different words.\n",
    )
    if len(standing_record_casing_findings) != 6:
        raise RuntimeError(
            "Internal regression failed: a lowercase or half-capitalized 'standing record(s)' was not flagged, or a capitalized form, a link target, code, or an id was flagged wrongly.",
        )
    alignment_record_findings = scan_avoid_alignment_record(
        "internal-regression.md",
        "The Integrity forum stays the lead for the alignment record.\n"
        "Two alignment records disagree.\n"
        "The alignment-record path is retired.\n"
        "The System Certification Record and alignment certification are correct.\n"
        "See [the section](core_10.000_x.md#alignment-record) and `alignment record` in code.\n"
        "An anchor id=\"alignment-record\" is not prose.\n",
    )
    if len(alignment_record_findings) != 3:
        raise RuntimeError(
            "Internal regression failed: 'alignment record(s)' was not flagged, or a full record name, a link target, code, or an id was flagged wrongly.",
        )
    if scan_avoid_alignment_record("doc_architecture.md", "The alignment record is retired.\n"):
        raise RuntimeError("Internal regression failed: doc_architecture.md must be exempt from the alignment-record rule.")
    cert_record_casing_findings = scan_load_bearing_capitalization(
        "internal-regression.md",
        "The certification record states the outcome.\n"
        "Each Certification record is kept.\n"
        "System certification records stay with the holder.\n"
        "A System Certification Record and Certification Records are correct.\n"
        "# CHAPTER TEN: CERTIFICATION RECORDS is title casing.\n"
        "See [the section](core_10.000_x.md#2-certification-record) and `certification record` in code.\n"
        "An anchor id=\"certification-record\" is not prose.\n"
        "```text\nIt is not a certification record.\n```\n"
        "```python\ncertification record = 1\n```\n",
    )
    if len(cert_record_casing_findings) != 4:
        raise RuntimeError(
            "Internal regression failed: a lowercase or half-capitalized 'certification record(s)' was not flagged, or a capitalized form, an all-caps title, a link target, code, or an id was flagged wrongly.",
        )
    if scan_load_bearing_capitalization("doc_architecture.md", "A standing record states its subject.\n"):
        raise RuntimeError("Internal regression failed: doc_architecture.md must be exempt from the Standing Record casing rule.")


def scan_avoid_standing_calculus(rel_path: str, text: str) -> list[Finding]:
    """Reject undefined **standing calculus** jargon; prefer Chapter Ten standing-record classification wording."""
    findings: list[Finding] = []
    lines = text.splitlines()
    in_fence = False

    for idx, raw in enumerate(lines, start=1):
        if raw.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue

        if rel_path == "doc_architecture.md" and "`standing calculus" in raw:
            continue
        if rel_path == "doc_architecture.md" and "`standing-calculus" in raw:
            continue

        check_line = _mask_inline_code_and_link_targets(raw)
        if _STANDING_CALCULUS.search(check_line):
            findings.append(
                Finding(
                    file=rel_path,
                    line=idx,
                    rule="avoid-standing-calculus",
                    text=raw.strip(),
                ),
            )

    return findings


def _mask_allowlisted_constitutional_governance_spans(line: str) -> str:
    return _CONSTITUTIONAL_GOVERNANCE_SAFEGUARDS.sub(lambda m: " " * len(m.group(0)), line)


def scan_avoid_governance_layer_labels(rel_path: str, text: str) -> list[Finding]:
    """Reject competing labels for the Preamble §3.2 two-layer split.

    Prefer **Constitutional Contract Layer** and **Stakeholder System Participation**.
    Finding-profile codes **CCL** / **SSP** / **INT** and the Preamble nickname
    **governance-layer discipline** remain allowed.
    """
    if rel_path in {"doc_architecture.md"}:
        return []
    if rel_path.startswith(".cursor/"):
        return []
    findings: list[Finding] = []
    lines = text.splitlines()
    in_fence = False

    for idx, raw in enumerate(lines, start=1):
        if raw.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue

        check_line = _mask_allowlisted_constitutional_governance_spans(
            _mask_inline_code_and_link_targets(raw)
        )
        if (
            _STAKEHOLDER_GOVERNANCE.search(check_line)
            or _CONSTITUTIONAL_GOVERNANCE_LAYER.search(check_line)
            or _STAKEHOLDER_GOVERNANCE_LAYER.search(check_line)
            or _GOVERNANCE_LAYER_MECHANISM.search(check_line)
            or _STAKEHOLDER_LAYER_LABEL.search(check_line)
            or _TWO_TIER_CONSTITUTIONAL_STAKEHOLDER.search(check_line)
            or _CONSTITUTIONAL_GOVERNANCE.search(check_line)
        ):
            findings.append(
                Finding(
                    file=rel_path,
                    line=idx,
                    rule="avoid-governance-layer-labels",
                    text=raw.strip(),
                ),
            )

    return findings


def _mask_allowlisted_drift_spans(line: str) -> str:
    masked = line
    for pat in _DRIFT_ALLOWLIST_STRIP:
        masked = pat.sub(lambda m: " " * len(m.group(0)), masked)
    return masked


def scan_avoid_bare_drift(rel_path: str, text: str) -> list[Finding]:
    """Reject bare **drift** for stewardship/governance/alignment sense; prefer misalignment."""
    if rel_path in {
        "doc_architecture.md",
        "project/TODO.md",
        "project/CONSTITUTIONAL_REGRESSION_SCENARIOS.md",
    }:
        return []
    if rel_path.startswith("archive/") or rel_path.startswith("implementation/"):
        return []
    if rel_path == "doc_architecture.md" and "`drift`" in text:
        pass

    findings: list[Finding] = []
    lines = text.splitlines()
    in_fence = False

    for idx, raw in enumerate(lines, start=1):
        if raw.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if rel_path in {"doc_architecture.md", ".cursor/rules/sentient-constitution.mdc"}:
            if "`drift`" in raw or "lexical_guardrails" in raw:
                continue

        check_line = _mask_allowlisted_drift_spans(_mask_inline_code_and_link_targets(raw))
        if _DRIFT_WORD.search(check_line):
            findings.append(
                Finding(
                    file=rel_path,
                    line=idx,
                    rule="avoid-bare-drift",
                    text=raw.strip(),
                ),
            )

    return findings


def _pathway_preceding_word(check_line: str, start: int, *, include_comma: bool = False) -> str:
    before = check_line[:start].rstrip(" *_(")
    stops = ".,:;|\u2014\u2022#-" if include_comma else ".:;|\u2014\u2022#-"
    if not before or before[-1] in stops or before.endswith("<br/>"):
        return "^"
    token = before.split()[-1].lower().strip("*_(`[")
    if token.isdigit():
        return "^"
    return token


def scan_avoid_bare_pathway(rel_path: str, text: str) -> list[Finding]:
    """Reject bare **pathway** / **pathways** and the retired **named pathway**: every use must say which kind of pathway it is."""
    if rel_path in {"doc_architecture.md", "project/TODO.md", "project/MEMLOG.md"}:
        return []
    if rel_path.startswith("archive/"):
        return []

    findings: list[Finding] = []
    in_fence = False
    for idx, raw in enumerate(text.splitlines(), start=1):
        if raw.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        check_line = _mask_inline_code_and_link_targets(raw)
        check_line = re.sub(r'id="[^"]*"', lambda m: " " * len(m.group(0)), check_line)
        bare = bool(_PATHWAY_PREFIX_COMPOUND.search(check_line)) or bool(_NAMED_PATHWAY.search(check_line))
        if not bare:
            for match in _PATHWAY_WORD.finditer(check_line):
                if _pathway_preceding_word(check_line, match.start(), include_comma=True) in _PATHWAY_BARE_PRECEDERS | {"^"}:
                    bare = True
                    break
        if bare:
            findings.append(
                Finding(file=rel_path, line=idx, rule="avoid-bare-pathway", text=raw.strip()),
            )
    return findings


# Bare **check** (custodian decision, 2026-10-20; widened to every scanned file 2026-10-31): a check is always a named check. In
# Chapter Five the noun "check" means the **formation check**, and the chapter also has seat checks, standing checks, and authenticity
# checks, so "the check" alone does not say which one. Say **formation check** (or the named part: standing check, authenticity check,
# staff safeguards check), or name what is checked. Enforced on every file in the audit's scope (AUDIT-SCOPE-01 in doc_architecture.md);
# only `doc_architecture.md` is exempt, because its dated move log keeps the wording each move used. Two things are not matched: verb uses
# ("must first check for a cause", "watchdogs that check whether ...") and the term of art **independent check** (Chapter Three,
# Independence: a check by a party outside the control line of the act).
_BARE_CHECK_EXEMPT = frozenset({"doc_architecture.md"})
_CHECK_WORD = re.compile(r"(?<![A-Za-z0-9-])(checks?)(?![A-Za-z0-9-])", re.IGNORECASE)
# Determiners and generic adjectives that leave the check unnamed. Singular "check" after any of them is a noun. Plural "checks" counts
# only after a determiner that cannot take a verb ("this checks", "that checks", "each checks", "a checks" are verb or typo, not nouns).
_CHECK_BARE_PRECEDERS = frozenset(
    """
    a an the this that these those such each every any all some no other another its their our
    same first second new single failed late short independent separate proper real full simple
    """.split()
)
_CHECK_BARE_PRECEDERS_PLURAL = frozenset("the these those such all some any other its their our no".split())
# Fixed terms that already carry the check inside a longer name: the "check window" clock.
_CHECK_ALLOWLIST = [
    re.compile(r"check windows?", re.IGNORECASE),
    re.compile(r"independent checks?", re.IGNORECASE),
]
# A word that follows "check" only when "check" is a verb ("check whether", "check for", "check that", "check if", "check how").
_CHECK_VERB_FOLLOWERS = frozenset("whether for that if how why what which when where".split())
# "that check" is a verb when a determiner follows ("the seats that check its own act"); "prompt that check and decide" is not.
_CHECK_VERB_AFTER_THAT = frozenset("the its their his her a an this these those each every any our".split())
_CHECK_NEXT_WORD = re.compile(r"\s+([A-Za-z]+)")


def scan_avoid_bare_check(rel_path: str, text: str) -> list[Finding]:
    """Reject bare noun **check** / **checks**: every use must say which check it is (formation check, standing check, ...)."""
    if rel_path in _BARE_CHECK_EXEMPT:
        return []

    findings: list[Finding] = []
    in_fence = False
    for idx, raw in enumerate(text.splitlines(), start=1):
        if raw.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        check_line = _mask_inline_code_and_link_targets(raw)
        check_line = re.sub(r'id="[^"]*"', lambda m: " " * len(m.group(0)), check_line)
        for pat in _CHECK_ALLOWLIST:
            check_line = pat.sub(lambda m: " " * len(m.group(0)), check_line)
        for match in _CHECK_WORD.finditer(check_line):
            word = _pathway_preceding_word(check_line, match.start())
            allowed = _CHECK_BARE_PRECEDERS_PLURAL if match.group(1).lower() == "checks" else _CHECK_BARE_PRECEDERS
            following = _CHECK_NEXT_WORD.match(check_line, match.end())
            if following and following.group(1).lower() in _CHECK_VERB_FOLLOWERS:
                continue  # verb use: "check whether", "check for"
            if word == "that" and following and following.group(1).lower() in _CHECK_VERB_AFTER_THAT:
                continue  # verb use: "the seats that check its own act"
            if word in allowed:
                findings.append(
                    Finding(file=rel_path, line=idx, rule="avoid-bare-check", text=raw.strip()),
                )
                break
    return findings


# Bare **re-check** (custodian decision, 2026-10-21): in Chapter Five a re-check is always the **formation re-check**, the repeat of the
# formation check on a published statement. The noun forms (re-check, re-checks, recheck, rechecks) must follow "formation"; the verb forms
# (re-checked, re-checking) are not matched. Scoped like `avoid-bare-check` (every scanned file except `doc_architecture.md`). Elsewhere say **recertification**, **certification interval**, or the thing reassessed.
_RECHECK_WORD = re.compile(r"(?<![A-Za-z0-9-])(re-?checks?)(?![A-Za-z0-9-])", re.IGNORECASE)


def scan_avoid_bare_recheck(rel_path: str, text: str) -> list[Finding]:
    """Reject bare noun **re-check** / **recheck**: every use must say it is the formation re-check."""
    if rel_path in _BARE_CHECK_EXEMPT:
        return []

    findings: list[Finding] = []
    in_fence = False
    for idx, raw in enumerate(text.splitlines(), start=1):
        if raw.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        check_line = _mask_inline_code_and_link_targets(raw)
        check_line = re.sub(r'id="[^"]*"', lambda m: " " * len(m.group(0)), check_line)
        for match in _RECHECK_WORD.finditer(check_line):
            if _pathway_preceding_word(check_line, match.start()) != "formation":
                findings.append(
                    Finding(file=rel_path, line=idx, rule="avoid-bare-recheck", text=raw.strip()),
                )
                break
    return findings


# Bare **level** (custodian decision, 2026-10-23): a level is always a named level. "Tier" now names only the forum urgency tiers
# (Tier A/B/C/L/P), so the scales that used to say "tier" say **protection level** (Treatment of Life by Status, Level 1 to Level 4),
# **stewardship level** (CSS-A to CSS-C), **access level** / **disclosure level** (transparency and audit access), **severity level**,
# **evidence level**, and **verification level**. "The level" alone does not say which scale it is. Numbered forms (Level 1) and
# "level of ..." are not matched. Enforced on every scanned file except `doc_architecture.md` (AUDIT-SCOPE-01); ordinary degree senses
# ("at the level required by ...", "a level that ...") are not matched, and a limit that is crossed is a threshold, not a level.
_BARE_LEVEL_EXEMPT = frozenset({"doc_architecture.md"})  # its dated move log keeps the wording each move used
# Ordinary degree senses are not a scale: "at the level material stake requires", "at least the level required", "a level that an
# adopter has set", "a level at which ...". Say threshold or point for a limit that is crossed.
_LEVEL_ORDINARY = [
    re.compile(r"\b(?:at least|at|to|past|above|below|beyond|under|up to)\s+(?:the|a|an)\s+levels?\b", re.IGNORECASE),
    re.compile(r"\b(?:a|the)\s+levels?\s+(?:that|at which|where|which|beyond which|sufficient|proportionate|appropriate|requiring|sized|material)\b", re.IGNORECASE),
]
_LEVEL_WORD = re.compile(r"(?<![A-Za-z0-9-])(levels?)(?![A-Za-z0-9-])", re.IGNORECASE)
# Determiners and generic words that leave the level unnamed. "Level" after a qualifier ("protection level", "the required level") is not matched.
_LEVEL_BARE_PRECEDERS = frozenset(
    """
    a an the this that these those such each every any all some no other another its their our same one next top upper
    """.split()
)


def scan_avoid_bare_level(rel_path: str, text: str) -> list[Finding]:
    """Reject bare **level** / **levels**: every use must say which scale it is (protection level, stewardship level, access level, ...)."""
    if rel_path in _BARE_LEVEL_EXEMPT:
        return []

    findings: list[Finding] = []
    in_fence = False
    for idx, raw in enumerate(text.splitlines(), start=1):
        if raw.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        check_line = _mask_inline_code_and_link_targets(raw)
        check_line = re.sub(r'id="[^"]*"', lambda m: " " * len(m.group(0)), check_line)
        for pat in _LEVEL_ORDINARY:
            check_line = pat.sub(lambda m: " " * len(m.group(0)), check_line)
        for match in _LEVEL_WORD.finditer(check_line):
            following = check_line[match.end() : match.end() + 4].lower()
            if re.match(r"\s*\d", check_line[match.end() :]) or following.startswith(" of"):
                continue
            word = _pathway_preceding_word(check_line, match.start())
            if word in _LEVEL_BARE_PRECEDERS or word == "^":
                findings.append(
                    Finding(file=rel_path, line=idx, rule="avoid-bare-level", text=raw.strip()),
                )
                break
    return findings


# Bare **share** (custodian decision, 2026-12-24): the noun always says what it is a share of ("share of the revenue") or carries
# its kind ("Environmental Stress Share"). The verb ("bodies that share a reserve", "each shares it") stays.
_BARE_SHARE_EXEMPT = frozenset({"doc_architecture.md"})  # its dated move log keeps the wording each move used
_SHARE_WORD = re.compile(r"(?<![A-Za-z0-9-])(shares?)(?![A-Za-z0-9-])", re.IGNORECASE)
_SHARE_BARE_PRECEDERS = _LEVEL_BARE_PRECEDERS | frozenset({"own", "smaller", "larger", "bigger", "whose"})
_SHARE_QUALIFIED_AFTER = re.compile(r"\s*(?:\*\*)?\s+(?:of|in)\b", re.IGNORECASE)
_SHARE_VERB_AFTER = re.compile(
    r"\s+(?:a|an|the|this|that|these|those|one|its|their|our|his|her|it|them|most|more|all|any|some|no|common|responsibility|information|elements|with)\b",
    re.IGNORECASE,
)
_SHARE_VERB_SUBJECTS = frozenset({"that", "these", "those", "each", "all", "some", "one", "other", "any"})


def scan_avoid_bare_share(rel_path: str, text: str) -> list[Finding]:
    """Reject the bare noun **share** / **shares**: say what it is a share of, or use the defined term (Environmental Stress Share)."""
    if rel_path in _BARE_SHARE_EXEMPT:
        return []

    findings: list[Finding] = []
    in_fence = False
    for idx, raw in enumerate(text.splitlines(), start=1):
        if raw.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        check_line = _mask_inline_code_and_link_targets(raw)
        check_line = re.sub(r'id="[^"]*"', lambda m: " " * len(m.group(0)), check_line)
        for match in _SHARE_WORD.finditer(check_line):
            after = check_line[match.end() :]
            if _SHARE_QUALIFIED_AFTER.match(after):
                continue
            word = _pathway_preceding_word(check_line, match.start())
            possessive = re.search(r"(?:['\u2019]s|s['\u2019])$", word) is not None
            if word in _SHARE_VERB_SUBJECTS and _SHARE_VERB_AFTER.match(after):
                continue
            if word in _SHARE_BARE_PRECEDERS or possessive:
                findings.append(
                    Finding(file=rel_path, line=idx, rule="avoid-bare-share", text=raw.strip()),
                )
                break
    return findings


# Bare **placement** (custodian decision, 2026-10-31): the noun always says what is placed or what kind of placement it is. The word
# carries several unrelated senses in the corpus (a seat or role placed on the Charter Role Map, Corpus placement of a document, paid or
# sponsored placement of a product, a residency or respite placement of a sentient), so "a placement", "the placement", or "that
# placement" alone does not say which. Say **seat placement**, **role placement**, **Published Placement** (Chapter Six §6), **Corpus
# placement**, **paid placement**, and so on, or name what is placed ("placement of the record seat"). "Placement of ..." is not matched.
# The verb (places, placed, placing) is not matched. Enforced on every scanned file except `doc_architecture.md` (AUDIT-SCOPE-01).
_BARE_PLACEMENT_EXEMPT = frozenset({"doc_architecture.md"})  # its dated move log keeps the wording each move used
_PLACEMENT_WORD = re.compile(r"(?<![A-Za-z0-9-])(placements?)(?![A-Za-z0-9-])", re.IGNORECASE)
_PLACEMENT_BARE_PRECEDERS = frozenset(
    """
    a an the this that these those such each every any all some no other another its their our same one next
    """.split()
)


def scan_avoid_bare_placement(rel_path: str, text: str) -> list[Finding]:
    """Reject bare **placement** / **placements**: every use must say what is placed or which kind of placement it is."""
    if rel_path in _BARE_PLACEMENT_EXEMPT:
        return []

    findings: list[Finding] = []
    in_fence = False
    for idx, raw in enumerate(text.splitlines(), start=1):
        if raw.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        check_line = _mask_inline_code_and_link_targets(raw)
        check_line = re.sub(r'id="[^"]*"', lambda m: " " * len(m.group(0)), check_line)
        for match in _PLACEMENT_WORD.finditer(check_line):
            if re.match(r"\s+of\b", check_line[match.end() :], re.IGNORECASE):
                continue
            word = _pathway_preceding_word(check_line, match.start())
            if word in _PLACEMENT_BARE_PRECEDERS or word == "^":
                findings.append(
                    Finding(file=rel_path, line=idx, rule="avoid-bare-placement", text=raw.strip()),
                )
                break
    return findings


# Bare **designation** (custodian decision, 2026-11-07): a designation always says which one. The word carries several unrelated senses in
# the corpus (the Chapter Thirteen anti-constitutional-misconduct designation, a designation of a backup forum or record authority named in
# a System Charter or Institutional Charter, a designation of accountable incident authority, a designation list under a Chapter Four
# article), so "the designation", "a final designation", "corresponding designation", or "designation-only" alone does not say which.
# Say **anti-constitutional-misconduct designation** (or **Chapter Thirteen designation**), **backup designation**, and so on, or name
# what is designated ("designation of accountable incident authority"). "Designation of ..." and "designation under ..." are not matched.
# **Final**, **corresponding**, **matching**, **additional**, **separate**, and **existing** do not say which kind, so "final designation"
# is bare unless a kind word comes first (**final anti-constitutional-misconduct designation**). A `designation-...` compound counts as the
# noun, so "and designation-only review" is flagged and "anti-constitutional-misconduct designation-only review" is not. Enforced on every scanned file except `doc_architecture.md` (AUDIT-SCOPE-01), including both Chapter Thirteen files
# (custodian decision, 2026-11-07: the chapter title does not excuse the bare word inside the chapter). The abbreviations **ACMD**
# (anti-constitutional-misconduct designation) and **ACM** (anti-constitutional misconduct) are qualified forms: Chapter Thirteen may use them,
# and so may another chapter on repeated use, each file defining them in parentheses at first use.
_BARE_DESIGNATION_EXEMPT = frozenset({"doc_architecture.md"})  # its dated move log keeps the wording each move used
_DESIGNATION_WORD = re.compile(r"(?<![A-Za-z0-9-])(designations?)(?![A-Za-z0-9])", re.IGNORECASE)
_DESIGNATION_BARE_PRECEDERS = frozenset(
    """
    a an the this that these those such each every any all some no other another its their our same one next
    and or nor of to for with without through via by in on into from as is are be where when while if whether which what whose
    final corresponding matching additional separate existing
    """.split()
)


def scan_avoid_bare_designation(rel_path: str, text: str) -> list[Finding]:
    """Reject bare **designation** / **designations**: every use must say which designation it is."""
    if rel_path in _BARE_DESIGNATION_EXEMPT:
        return []

    findings: list[Finding] = []
    in_fence = False
    for idx, raw in enumerate(text.splitlines(), start=1):
        if raw.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        check_line = _mask_inline_code_and_link_targets(raw)
        check_line = re.sub(r'id="[^"]*"', lambda m: " " * len(m.group(0)), check_line)
        for match in _DESIGNATION_WORD.finditer(check_line):
            if re.match(r"\s*(?:\*\*)?\s*(?:of|under)\b", check_line[match.end() :], re.IGNORECASE):
                continue
            word = _pathway_preceding_word(check_line, match.start())
            if word in _DESIGNATION_BARE_PRECEDERS or word == "^":
                findings.append(
                    Finding(file=rel_path, line=idx, rule="avoid-bare-designation", text=raw.strip()),
                )
                break
    return findings


# Bare **pass** (custodian decision, 2026-10-31): the noun always says which pass it is. "Pass" is also a verb ("it passes the tests") and
# a result ("a pass"), so "the pass", "a pass", or "each pass" alone does not say that one run of a certification or review is meant.
# Say **certification pass** (also review pass, recertification pass; **component evaluation** for one component's part of a certification pass), or name the certification; for the result say **passing result**.
# Only the noun after a determiner is matched, so the verb (passes the tests, must pass, that pass), qualified forms (certification pass,
# first pass, full pass), "pass of ..." (which names what is passed), and the pairing "pass/fail" or "pass or fail" stay. "That pass" /
# "that passes" are not matched because "that" can be a relative pronoun before the verb, and the plural "passes" is matched only after
# "the", "these", "those", or "other". Enforced on every scanned file except `doc_architecture.md` (AUDIT-SCOPE-01).
_BARE_PASS_EXEMPT = frozenset({"doc_architecture.md"})  # its dated move log keeps the wording each move used
_PASS_WORD = re.compile(r"(?<![A-Za-z0-9-])(passe?s?)(?![A-Za-z0-9-])", re.IGNORECASE)
_PASS_BARE_PRECEDERS = frozenset(
    """
    a an the this these those each every any another its their our same one next other
    """.split()
)
_PASS_PLURAL_PRECEDERS = frozenset({"the", "these", "those", "other"})
_PASS_PAIR_FOLLOWERS = re.compile(r"\s*(?:/|of\b|or\s+fail\b)", re.IGNORECASE)


def _bare_pass_spans(check_line: str) -> list[tuple[int, int]]:
    spans: list[tuple[int, int]] = []
    for match in _PASS_WORD.finditer(check_line):
        form = match.group(1).lower()
        if form not in {"pass", "passes"}:
            continue
        if _PASS_PAIR_FOLLOWERS.match(check_line[match.end() :]):
            continue
        word = _pathway_preceding_word(check_line, match.start())
        allowed = _PASS_BARE_PRECEDERS if form == "pass" else _PASS_PLURAL_PRECEDERS
        if word in allowed:
            spans.append((match.start(1), match.end(1)))
    return spans


def scan_avoid_bare_pass(rel_path: str, text: str) -> list[Finding]:
    """Reject bare noun **pass** / **passes** after a determiner: every use must say which pass (certification pass, review pass, ...)."""
    if rel_path in _BARE_PASS_EXEMPT:
        return []

    findings: list[Finding] = []
    in_fence = False
    for idx, raw in enumerate(text.splitlines(), start=1):
        if raw.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        check_line = _mask_inline_code_and_link_targets(raw)
        check_line = re.sub(r'id="[^"]*"', lambda m: " " * len(m.group(0)), check_line)
        if _bare_pass_spans(check_line):
            findings.append(Finding(file=rel_path, line=idx, rule="avoid-bare-pass", text=raw.strip()))
    return findings


# Retired term **design cause** (custodian decision, 2026-11-02): a misalignment whose cause is the way the System or Institution is built is
# **design-caused** (Chapter Eight Part C section 9.3.3), and a finding of it is "a finding of design-caused misalignment". "Design cause" /
# "design-cause" and "the cause is design" were the earlier forms and are rejected so that the two names do not drift back in together. The verb
# ("the design causes harm") and the new form ("design-caused") stay. Enforced on every scanned file except `doc_architecture.md` (AUDIT-SCOPE-01).
_AVOID_DESIGN_CAUSE_EXEMPT = frozenset({"doc_architecture.md"})
_DESIGN_CAUSE_WORD = re.compile(
    r"(?<![A-Za-z0-9-])(?:design[- ]causes?|cause\s+(?:is|was|being)\s+design)(?![A-Za-z0-9-])",
    re.IGNORECASE,
)


def scan_avoid_design_cause(rel_path: str, text: str) -> list[Finding]:
    """Reject the retired term **design cause** (say **design-caused misalignment**)."""
    if rel_path in _AVOID_DESIGN_CAUSE_EXEMPT:
        return []

    findings: list[Finding] = []
    in_fence = False
    for idx, raw in enumerate(text.splitlines(), start=1):
        if raw.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        check_line = _mask_inline_code_and_link_targets(raw)
        check_line = re.sub(r'id="[^"]*"', lambda m: " " * len(m.group(0)), check_line)
        if _DESIGN_CAUSE_WORD.search(check_line):
            findings.append(Finding(file=rel_path, line=idx, rule="avoid-design-cause", text=raw.strip()))
    return findings


# Retired term **alignment record** (custodian decision, 2026-11-17): the record of a certification outcome is the **System Certification Record** or
# the **Institutional Certification Record** (Chapter Ten §3, Chapter Thirteen §3; together "System or Institutional Certification Record"), and the
# record a forum keeps on a dispute is the **Forum Case Record**. "Alignment record" named neither and let a reader think a third kind of record existed.
# Enforced on every scanned file except `doc_architecture.md` (AUDIT-SCOPE-01).
_AVOID_ALIGNMENT_RECORD_EXEMPT = frozenset({"doc_architecture.md"})
_ALIGNMENT_RECORD_WORD = re.compile(r"(?<![A-Za-z0-9-])alignment[- ]records?(?![A-Za-z0-9-])", re.IGNORECASE)


def scan_avoid_alignment_record(rel_path: str, text: str) -> list[Finding]:
    """Reject the retired term **alignment record** (say **System Certification Record** or **Institutional Certification Record**)."""
    if rel_path in _AVOID_ALIGNMENT_RECORD_EXEMPT:
        return []

    findings: list[Finding] = []
    in_fence = False
    for idx, raw in enumerate(text.splitlines(), start=1):
        if raw.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        check_line = _mask_inline_code_and_link_targets(raw)
        check_line = re.sub(r'id="[^"]*"', lambda m: " " * len(m.group(0)), check_line)
        if _ALIGNMENT_RECORD_WORD.search(check_line):
            findings.append(Finding(file=rel_path, line=idx, rule="avoid-alignment-record", text=raw.strip()))
    return findings


# Retired term **component pass** (custodian decision, 2026-11-02): one component's part of a certification pass is a **component evaluation**
# (Chapter Eight Part B section 6.1). "Component pass" was the earlier name (Hundred and seventy-eighth move) and is rejected so that the two names
# do not drift back in together. Enforced on every scanned file except `doc_architecture.md` (AUDIT-SCOPE-01), whose dated move log keeps the old name.
_AVOID_COMPONENT_PASS_EXEMPT = frozenset({"doc_architecture.md"})
_COMPONENT_PASS_WORD = re.compile(r"(?<![A-Za-z0-9-])component\s+passe?s?(?![A-Za-z0-9-])", re.IGNORECASE)


def scan_avoid_component_pass(rel_path: str, text: str) -> list[Finding]:
    """Reject the retired term **component pass** (say **component evaluation**)."""
    if rel_path in _AVOID_COMPONENT_PASS_EXEMPT:
        return []

    findings: list[Finding] = []
    in_fence = False
    for idx, raw in enumerate(text.splitlines(), start=1):
        if raw.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        check_line = _mask_inline_code_and_link_targets(raw)
        check_line = re.sub(r'id="[^"]*"', lambda m: " " * len(m.group(0)), check_line)
        if _COMPONENT_PASS_WORD.search(check_line):
            findings.append(Finding(file=rel_path, line=idx, rule="avoid-component-pass", text=raw.strip()))
    return findings


# Bare **run** (custodian decision, 2026-11-02): the noun always says which run it is. "Run" is mostly a verb in the corpus ("the decision runs
# on that tier's windows", "an evaluation run before ...", "one run by a single sentient"), and as a noun it does not say whether a certification
# pass, a component evaluation, a test, or a parallel comparison is meant. Say **certification pass**, **review pass**, or name the
# thing. Only the noun directly after a determiner is matched: the singular after a, an, the, this, each, every, another, any, its, their, our,
# same, next, one; the plural after the, these, those, other. The verb (the system runs, checks run, to run), qualified compounds (parallel run,
# test run), idioms with a word between (the long run, the short run), "run sheet", "run of ...", and "run by ..." (the participle) stay.
# Enforced on every scanned file except `doc_architecture.md` (AUDIT-SCOPE-01).
_BARE_RUN_EXEMPT = frozenset({"doc_architecture.md"})  # its dated move log keeps the wording each move used
_RUN_WORD = re.compile(r"(?<![A-Za-z0-9-])(runs?)(?![A-Za-z0-9-])", re.IGNORECASE)
_RUN_SINGULAR_PRECEDERS = frozenset(
    "a an the this each every another any its their our same next one".split(),
)
_RUN_PLURAL_PRECEDERS = frozenset({"the", "these", "those", "other"})
_RUN_ALLOWED_FOLLOWERS = re.compile(r"\s*(?:sheets?\b|of\b|by\b)", re.IGNORECASE)


def _bare_run_spans(check_line: str) -> list[tuple[int, int]]:
    spans: list[tuple[int, int]] = []
    for match in _RUN_WORD.finditer(check_line):
        form = match.group(1).lower()
        if _RUN_ALLOWED_FOLLOWERS.match(check_line[match.end() :]):
            continue
        word = _pathway_preceding_word(check_line, match.start())
        allowed = _RUN_SINGULAR_PRECEDERS if form == "run" else _RUN_PLURAL_PRECEDERS
        if word in allowed:
            spans.append((match.start(1), match.end(1)))
    return spans


def scan_avoid_bare_run(rel_path: str, text: str) -> list[Finding]:
    """Reject bare noun **run** / **runs** after a determiner: every use must say which run (certification pass, review pass, ...)."""
    if rel_path in _BARE_RUN_EXEMPT:
        return []

    findings: list[Finding] = []
    in_fence = False
    for idx, raw in enumerate(text.splitlines(), start=1):
        if raw.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        check_line = _mask_inline_code_and_link_targets(raw)
        check_line = re.sub(r'id="[^"]*"', lambda m: " " * len(m.group(0)), check_line)
        if _bare_run_spans(check_line):
            findings.append(Finding(file=rel_path, line=idx, rule="avoid-bare-run", text=raw.strip()))
    return findings


# Bare **condition** (custodian decision, 2026-11-01): a condition attached to a certification outcome is always a **certification condition**.
# "Condition" carries unrelated senses in the corpus (Safe Conditions, adversarial and exploited conditions, working conditions, a medical
# condition, the corrective conditions of a standing lock, a condition on offering under Commercial Compliance, a condition of a right),
# so "the condition" or "release from conditions" alone does not say that a certification outcome is meant. The rule reads the line, not the
# file (AUDIT-SCOPE-01): the noun after a determiner, preposition, conjunction, possessive, or at the start of a bullet or cell is rejected
# only on a line that speaks of certification (certif-, go-live, reopening trigger, fulfillment, bounded authorization). The phrases "fulfillment of conditions" and "release from conditions" are matched on any line. Qualified forms (certification condition, operating conditions, Safe Conditions, corrective condition) are not
# matched, nor is the verb ("conditions the act"). The compounds "condition deadline", "condition fulfillment", "condition release", and
# "condition violation" are matched on any line unless "certification" comes first. Enforced on every scanned file except `doc_architecture.md`.
_BARE_CONDITION_EXEMPT = frozenset({"doc_architecture.md"})  # its dated move log keeps the wording each move used
_CONDITION_WORD = re.compile(r"(?<![A-Za-z0-9-])(conditions?)(?![A-Za-z0-9-])", re.IGNORECASE)
_CONDITION_BARE_PRECEDERS = frozenset(
    """
    a an the this that these those each every any all some no other another its their our same one of or and to from with without
    for by in under on as if when where whether unless until before after
    distinguish state states name names lift lifts lifting release releases releasing attach attaches attached carry carries impose imposes
    add adds verify verifies list lists
    """.split()
)
_CONDITION_CERT_CUE = re.compile(
    r"certif|go-live|reopening trigger|fulfil|bounded authori",
    re.IGNORECASE,
)
_CONDITION_COMPOUND = re.compile(
    r"(?<![A-Za-z0-9-])(?<!certification )condition\s+(?:deadlines?|fulfil\w*|releases?|violations?|breach\w*)\b"
    r"|(?<![A-Za-z0-9-])(?:fulfil\w*\s+of|release\s+from)\s+(?:(?:its|their|the|a|an|any|those|these|every)\s+)?conditions?(?![A-Za-z0-9-])",
    re.IGNORECASE,
)


def _bare_condition_spans(check_line: str) -> list[tuple[int, int]]:
    spans: list[tuple[int, int]] = []
    for match in _CONDITION_COMPOUND.finditer(check_line):
        spans.append((match.start(), match.end()))
    if not _CONDITION_CERT_CUE.search(check_line):
        return spans
    for match in _CONDITION_WORD.finditer(check_line):
        before = check_line[: match.start()]
        word = _pathway_preceding_word(check_line, match.start())
        if before.rstrip().endswith(("'s", "\u2019s")):
            word = "of"
        if word in _CONDITION_BARE_PRECEDERS or word == "^":
            spans.append((match.start(1), match.end(1)))
    return spans


def scan_avoid_bare_condition(rel_path: str, text: str) -> list[Finding]:
    """Reject bare noun **condition** / **conditions** in the certification sense: say **certification condition(s)**."""
    if rel_path in _BARE_CONDITION_EXEMPT:
        return []

    findings: list[Finding] = []
    in_fence = False
    for idx, raw in enumerate(text.splitlines(), start=1):
        if raw.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        check_line = _mask_inline_code_and_link_targets(raw)
        check_line = re.sub(r'id="[^"]*"', lambda m: " " * len(m.group(0)), check_line)
        if _bare_condition_spans(check_line):
            findings.append(Finding(file=rel_path, line=idx, rule="avoid-bare-condition", text=raw.strip()))
    return findings


# Certify a question (custodian decision, 2026-10-31): "certify" and "certified" belong to the certification process and its outcomes, so
# they are not also the name of the forum move that sends a question to another forum while the matter stays put. That move is a
# **question for ruling**: the lead forum **sends the question for ruling** and waits for the answer. The three moves stay distinct:
# **refer** (hand the question to the family that owns it), **send for ruling** (ask another forum and wait), and **stay** (pause);
# **transfer** moves the whole matter. Rejected in every scanned file except `doc_architecture.md` (AUDIT-SCOPE-01): "certify a question",
# "certified question(s)" (also "certified constitutional question", "uncertified questions"), "certification question(s)", a question
# that "the lead forum certifies", the lists "refer, certify, or stay" / "referral, certification, and stay" / "referral, transfer, or
# certification", and the heading "Escalation and certification". Granting a certification (provisional, full, conditional) is untouched.
_CERTIFY_QUESTION_EXEMPT = frozenset({"doc_architecture.md"})  # its dated move log keeps the wording each move used
_CERTIFY_QUESTION_PATTERNS = [
    re.compile(r"\b(?:un)?certified\s+(?:[a-z-]+\s+){0,2}questions?\b", re.IGNORECASE),
    re.compile(r"\buncertified\s+questions?\b", re.IGNORECASE),
    re.compile(r"\bcertif(?:y|ies|ying)\s+(?:[a-z-]+\s+){0,3}questions?\b", re.IGNORECASE),
    re.compile(r"\bquestions?\s+(?:[a-z-]+\s+){0,6}certif(?:y|ies|ied|ying)\b", re.IGNORECASE),
    re.compile(r"\bcertification\s+questions?\b", re.IGNORECASE),
    re.compile(r"\brefer(?:s|red|ring)?,?\s+(?:transfer,?\s+)?(?:or\s+|and\s+)?certif(?:y|ies|ied|ying)\b", re.IGNORECASE),
    re.compile(r"\breferrals?,?\s+(?:transfers?,?\s+)?(?:or\s+|and\s+)?certification\b(?!\s+challenge)", re.IGNORECASE),
    re.compile(r"\bescalation\s+and\s+certification\b", re.IGNORECASE),
    re.compile(r"\bcertif(?:y|ies)\s+or\s+escalate\b", re.IGNORECASE),
    re.compile(
        r"\bcertif(?:y|ies|ied|ying)\s+(?:[a-z-]+\s+){0,2}to\s+(?:Constitutional|other|another|the\s+proper|them|a\s+forum)\b",
        re.IGNORECASE,
    ),
    re.compile(r"\bcertification\s+(?:and|or)\s+(?:stay|escalat)", re.IGNORECASE),
    re.compile(r"\b(?:appeal|remand|vacate|challenge),\s+(?:or\s+)?certif(?:y|ication)\b", re.IGNORECASE),
    re.compile(r"\bcertif(?:y|ication),\s+(?:or\s+)?(?:appeal|remand|stay)\b", re.IGNORECASE),
]


def scan_avoid_certify_question(rel_path: str, text: str) -> list[Finding]:
    """Reject "certify a question" and its family: the move is **send for ruling** / **question for ruling**."""
    if rel_path in _CERTIFY_QUESTION_EXEMPT:
        return []

    findings: list[Finding] = []
    in_fence = False
    for idx, raw in enumerate(text.splitlines(), start=1):
        if raw.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        check_line = _mask_inline_code_and_link_targets(raw)
        check_line = re.sub(r'id="[^"]*"', lambda m: " " * len(m.group(0)), check_line)
        check_line = re.sub(r"[*_]", "", check_line)
        if any(pat.search(check_line) for pat in _CERTIFY_QUESTION_PATTERNS):
            findings.append(Finding(file=rel_path, line=idx, rule="avoid-certify-question", text=raw.strip()))
    return findings


def scan_avoid_accession_jargon(rel_path: str, text: str) -> list[Finding]:
    """Prefer plain **join** / **joining** (and related adoption wording) over treaty-style **accede** / **accession**."""
    findings: list[Finding] = []
    lines = text.splitlines()
    in_fence = False

    for idx, raw in enumerate(lines, start=1):
        if raw.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue

        if _ACCESSION_JARGON.search(raw):
            findings.append(
                Finding(
                    file=rel_path,
                    line=idx,
                    rule="avoid-accession-jargon",
                    text=raw.strip(),
                ),
            )

    return findings


def scan_avoid_breach_family(rel_path: str, text: str) -> list[Finding]:
    """Reject undefined **breach** / **duty breach** / **duty-breaching** (prefer **violation**, **non-compliance**, **unmet duties**)."""
    findings: list[Finding] = []
    lines = text.splitlines()
    in_fence = False

    for idx, raw in enumerate(lines, start=1):
        if raw.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue

        if _BREACH_FAMILY.search(raw):
            findings.append(
                Finding(
                    file=rel_path,
                    line=idx,
                    rule="avoid-undefined-breach-family",
                    text=raw.strip(),
                ),
            )

    return findings


def scan_avoid_instrument(rel_path: str, text: str) -> list[Finding]:
    """Reject **instrument** / **instruments** (prefer the specific thing named, such as **System Charter**, **Institutional Charter**, **rule set**, **record**, or **act**; otherwise **document** or **text**)."""
    findings: list[Finding] = []
    in_fence = False

    for idx, raw in enumerate(text.splitlines(), start=1):
        if raw.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        prose = re.sub(r"`[^`]*`", "", raw)
        prose = re.sub(r"\]\([^)]*\)", "]", prose)  # link targets
        prose = re.sub(r'id="[^"]*"', "", prose)
        if _INSTRUMENT_WORD.search(prose):
            findings.append(
                Finding(
                    file=rel_path,
                    line=idx,
                    rule="avoid-instrument",
                    text=raw.strip(),
                ),
            )

    return findings


def scan_avoid_segregation(rel_path: str, text: str) -> list[Finding]:
    """Reject **segregation** and its forms (the seat rule is **separation of duties**; otherwise **separate holding**, **isolation**, or **separation**)."""
    findings: list[Finding] = []
    in_fence = False

    for idx, raw in enumerate(text.splitlines(), start=1):
        if raw.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        prose = re.sub(r"`[^`]*`", "", raw)
        prose = re.sub(r"\]\([^)]*\)", "]", prose)  # link targets
        prose = re.sub(r'id="[^"]*"', "", prose)
        if _SEGREGATION_WORD.search(prose):
            findings.append(
                Finding(
                    file=rel_path,
                    line=idx,
                    rule="avoid-segregation",
                    text=raw.strip(),
                ),
            )

    return findings


def scan_avoid_disinterested(rel_path: str, text: str) -> list[Finding]:
    """Reject **disinterested** (the corpus word is **independent**, defined in Chapter Three; say **independent of** the party or act)."""
    findings: list[Finding] = []
    in_fence = False

    for idx, raw in enumerate(text.splitlines(), start=1):
        if raw.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        prose = re.sub(r"`[^`]*`", "", raw)
        prose = re.sub(r"\]\([^)]*\)", "]", prose)  # link targets
        prose = re.sub(r'id="[^"]*"', "", prose)
        if _DISINTERESTED_WORD.search(prose):
            findings.append(
                Finding(
                    file=rel_path,
                    line=idx,
                    rule="avoid-disinterested",
                    text=raw.strip(),
                ),
            )

    return findings


def scan_avoid_merits_authority(rel_path: str, text: str) -> list[Finding]:
    """Reject **merits authority** (say **jurisdiction** for a forum family's scope, or **decision-making authority** for what a role may decide)."""
    findings: list[Finding] = []
    in_fence = False

    for idx, raw in enumerate(text.splitlines(), start=1):
        if raw.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        prose = re.sub(r"`[^`]*`", "", raw)
        prose = re.sub(r"\]\([^)]*\)", "]", prose)  # link targets
        prose = re.sub(r'id="[^"]*"', "", prose)
        if _MERITS_AUTHORITY_PHRASE.search(prose):
            findings.append(
                Finding(
                    file=rel_path,
                    line=idx,
                    rule="avoid-merits-authority",
                    text=raw.strip(),
                ),
            )

    return findings


def scan_avoid_versions_verb(rel_path: str, text: str) -> list[Finding]:
    """Reject **versions** used as a verb in a list of record duties (say **amends** or **tracks versions of**; the plural noun is fine)."""
    findings: list[Finding] = []
    in_fence = False

    for idx, raw in enumerate(text.splitlines(), start=1):
        if raw.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        prose = re.sub(r"`[^`]*`", "", raw)
        prose = re.sub(r"\]\([^)]*\)", "]", prose)  # link targets
        prose = re.sub(r'id="[^"]*"', "", prose)
        prose = re.sub(r"\*\*|__", "", prose)
        if _VERSIONS_VERB.search(prose):
            findings.append(
                Finding(
                    file=rel_path,
                    line=idx,
                    rule="avoid-versions-verb",
                    text=raw.strip(),
                ),
            )

    return findings


def scan_avoid_four_seat_floor(rel_path: str, text: str) -> list[Finding]:
    """Reject **four-seat floor** (the Chapter Six name is **Four-Seat Constitutional Requirement**, short form **Four-Seat Requirement**; "floor" belongs to the Rights Floor)."""
    findings: list[Finding] = []
    in_fence = False

    for idx, raw in enumerate(text.splitlines(), start=1):
        if raw.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        prose = re.sub(r"`[^`]*`", "", raw)
        prose = re.sub(r"\]\([^)]*\)", "]", prose)  # link targets
        prose = re.sub(r'id="[^"]*"', "", prose)
        if _FOUR_SEAT_FLOOR.search(prose):
            findings.append(
                Finding(
                    file=rel_path,
                    line=idx,
                    rule="avoid-four-seat-floor",
                    text=raw.strip(),
                ),
            )

    return findings


def scan_avoid_verifier(rel_path: str, text: str) -> list[Finding]:
    """Reject **verifier** / **verifiers** (prefer **verifying authority**; a body that verifies, authorizes, or decides is an authority)."""
    findings: list[Finding] = []
    in_fence = False

    for idx, raw in enumerate(text.splitlines(), start=1):
        if raw.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        prose = re.sub(r"`[^`]*`", "", raw)
        prose = re.sub(r"\]\([^)]*\)", "]", prose)  # link targets
        prose = re.sub(r'id="[^"]*"', "", prose)
        if _VERIFIER_WORD.search(prose):
            findings.append(
                Finding(
                    file=rel_path,
                    line=idx,
                    rule="avoid-verifier",
                    text=raw.strip(),
                ),
            )

    return findings


def scan_avoid_bullet(rel_path: str, text: str) -> list[Finding]:
    """Reject **bullet** / **bullets** / **sub-bullet** in constitutional text (name the rule, condition, provision, or list instead)."""
    findings: list[Finding] = []
    in_fence = False

    for idx, raw in enumerate(text.splitlines(), start=1):
        if raw.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        prose = re.sub(r"`[^`]*`", "", raw)
        prose = re.sub(r"\]\([^)]*\)", "]", prose)  # link targets
        prose = re.sub(r'id="[^"]*"', "", prose)
        if _BULLET_WORD.search(prose):
            findings.append(
                Finding(
                    file=rel_path,
                    line=idx,
                    rule="avoid-bullet",
                    text=raw.strip(),
                ),
            )

    return findings


def scan_avoid_vehicle(rel_path: str, text: str) -> list[Finding]:
    """Reject figurative **vehicle** (say **entity** for a successor, controlled, or nominee- or shell-held entity, or say what a sentient did *to carry out a violation*)."""
    findings: list[Finding] = []
    in_fence = False

    for idx, raw in enumerate(text.splitlines(), start=1):
        if raw.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        prose = re.sub(r"`[^`]*`", "", raw)
        prose = re.sub(r"\]\([^)]*\)", "]", prose)  # link targets
        prose = re.sub(r'id="[^"]*"', "", prose)
        prose = _VEHICLE_LITERAL.sub("", prose)
        if _VEHICLE_WORD.search(prose):
            findings.append(
                Finding(
                    file=rel_path,
                    line=idx,
                    rule="avoid-vehicle",
                    text=raw.strip(),
                ),
            )

    return findings


def scan_avoid_exculpatory_family(rel_path: str, text: str) -> list[Finding]:
    """Reject **exculpatory** / **inculpatory** (say what the material shows: that a sentient is not at fault, is less at fault, or is at fault)."""
    findings: list[Finding] = []
    in_fence = False

    for idx, raw in enumerate(text.splitlines(), start=1):
        if raw.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if _EXCULPATORY_FAMILY.search(re.sub(r"`[^`]*`", "", raw)):
            findings.append(
                Finding(file=rel_path, line=idx, rule="avoid-exculpatory-family", text=raw.strip()),
            )

    return findings


def scan_avoid_salience_family(rel_path: str, text: str) -> list[Finding]:
    """Reject **salience** / **salient** (say important, serious, high risk, or needs special care; or **attention** for what a system makes sentients notice)."""
    findings: list[Finding] = []
    in_fence = False

    for idx, raw in enumerate(text.splitlines(), start=1):
        if raw.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if _SALIENCE_FAMILY.search(re.sub(r"`[^`]*`", "", raw)):
            findings.append(
                Finding(file=rel_path, line=idx, rule="avoid-salience-family", text=raw.strip()),
            )

    return findings


def scan_avoid_disparate_impact(rel_path: str, text: str) -> list[Finding]:
    """Reject **disparate impact** (say **unequal impact**, or say that a rule keeps hitting one group harder than others)."""
    findings: list[Finding] = []
    in_fence = False

    for idx, raw in enumerate(text.splitlines(), start=1):
        if raw.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if _DISPARATE_IMPACT.search(re.sub(r"`[^`]*`", "", raw)):
            findings.append(
                Finding(file=rel_path, line=idx, rule="avoid-disparate-impact", text=raw.strip()),
            )

    return findings


def scan_review_in_tier_window(rel_path: str, text: str) -> list[Finding]:
    """Reject review of a measure "inside the (matching) tier window" (say **prompt-review window**; the whole tier window is the matter's outer limit, not when review begins)."""
    findings: list[Finding] = []
    in_fence = False

    for idx, raw in enumerate(text.splitlines(), start=1):
        if raw.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if _REVIEW_IN_TIER_WINDOW.search(re.sub(r"`[^`]*`", "", raw)):
            findings.append(
                Finding(file=rel_path, line=idx, rule="review-in-tier-window", text=raw.strip()),
            )

    return findings


def scan_avoid_cure_family(rel_path: str, text: str) -> list[Finding]:
    """Reject **cure** and its forms (prefer **resolve**, **resolved**, **resolution**, or **fix** / **correct** for the remedy sense)."""
    findings: list[Finding] = []
    in_fence = False

    for idx, raw in enumerate(text.splitlines(), start=1):
        if raw.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if _CURE_FAMILY.search(re.sub(r"`[^`]*`", "", raw)):
            findings.append(
                Finding(file=rel_path, line=idx, rule="avoid-cure-family", text=raw.strip()),
            )

    return findings


# Time-window names (TIME-NAME-01 in doc_architecture.md): a window is named by its kind of time (window, target, bound, term, interval, period, span).
# "Clock" is not the name of a specific window, "cadence" is not the name of a length, and "response window" belongs to the Chartered Party's window to answer only (its length is the matching tier's intake target).
# Plain idioms such as "the applicable clock" or "published clocks" are out of scope; only the retired named phrases are matched.
_WINDOW_NAME_RETIRED = re.compile(
    r"\btier(?:-default)?[ -]clocks?\b"
    r"|\bTier [A-CLP] clocks?\b"
    r"|\bresponse clocks?\b"
    r"|\brestore-challenge clocks?\b"
    r"|\btransition clocks?\b"
    r"|\brecertification (?:clock|cadence)s?\b"
    r"|\bfull-certification clocks?\b"
    r"|\bresolution clocks?\b"
    r"|\btarget[- ]windows?\b"
    r"|\bintake windows?\b"
    r"|\btime windows?\b"
    r"|\bresponse window of the matching\b",
    re.IGNORECASE,
)


def scan_avoid_window_clock_names(rel_path: str, text: str) -> list[Finding]:
    """Reject retired window names (tier clocks, recertification clock or cadence, response clocks, target windows, time window for a record, and the like). See TIME-NAME-01."""
    findings: list[Finding] = []
    in_fence = False

    for idx, raw in enumerate(text.splitlines(), start=1):
        if raw.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if _WINDOW_NAME_RETIRED.search(re.sub(r"`[^`]*`", "", raw)):
            findings.append(
                Finding(file=rel_path, line=idx, rule="avoid-window-clock-names", text=raw.strip()),
            )

    return findings


# Adoption Transition (Chapter Three, Continuity band): the period in which an adopter moves from legacy to constitutional operation is the defined term **Adoption Transition**, written with both words capitalized.
# Only the named adoption phrases are matched. Other senses of "transition" stay as ordinary words (class change, labor displacement, mode or state transitions, vendor or format migration, authority transfer).
_ADOPTION_TRANSITION_BARE = re.compile(
    r"(?<!Adoption )\b[Tt]ransition(?:al)?(?:[ -])"
    r"(?:windows?|periods?|plans?|planning|governance|authority|authorities|stewardship|phases?|milestones?|targets?"
    r"|exceptions?|carve-outs?|rules|sequencing|status|scoped|scope|constitution)\b",
)
_ADOPTION_TRANSITION_LOWER = re.compile(r"\badoption transitions?\b")


def scan_avoid_bare_adoption_transition(rel_path: str, text: str) -> list[Finding]:
    """Reject the bare adoption phrases (transition window, transition plan, transitional authority, and the like); use the defined term **Adoption Transition**, capitalized."""
    findings: list[Finding] = []
    in_fence = False

    for idx, raw in enumerate(text.splitlines(), start=1):
        if raw.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        masked = re.sub(r"`[^`]*`", "", raw)
        masked = re.sub(r"\]\([^)]*\)", "](X)", masked)
        masked = re.sub(r'<a id="[^"]*">', "", masked)
        if _ADOPTION_TRANSITION_BARE.search(masked) or _ADOPTION_TRANSITION_LOWER.search(masked):
            findings.append(
                Finding(file=rel_path, line=idx, rule="avoid-bare-adoption-transition", text=raw.strip()),
            )

    return findings


# Other senses of "transition" that are named instead of left bare (move 150). A system's move to a higher-obligation track is a **step-up**, and a stopgap recognizing arrangement for a sentient is **interim recognition**.
# Only the retired phrases are matched; mode or state transitions, labor transition support, and vendor or format migration stay ordinary words.
_TRANSITION_SENSES_RETIRED = re.compile(
    r"\btransition (?:to (?:higher|full)\b|toward\b|triggers?\b)"
    r"|\bsandbox transitions?\b"
    r"|\btransitional[- ](?:recognition|arrangements|regimes|steps|measures)\b"
    r"|\btransition continuity\b|\bcontinuity-preserving transition\b|\bsafe transition paths?\b|\btransition lifecycle\b",
    re.IGNORECASE,
)


def scan_avoid_transition_senses(rel_path: str, text: str) -> list[Finding]:
    """Reject retired phrases for four senses of transition: use step-up (a system moving to a higher-obligation track), interim recognition (a stopgap recognizing arrangement), interim steps or measures (a stopgap during amendment), and handoff (control or operation passing to another party)."""
    findings: list[Finding] = []
    in_fence = False

    for idx, raw in enumerate(text.splitlines(), start=1):
        if raw.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        masked = re.sub(r"`[^`]*`", "", raw)
        masked = re.sub(r"\]\([^)]*\)", "](X)", masked)
        masked = re.sub(r'<a id="[^"]*">', "", masked)
        if _TRANSITION_SENSES_RETIRED.search(masked):
            findings.append(
                Finding(file=rel_path, line=idx, rule="avoid-transition-senses", text=raw.strip()),
            )

    return findings


def scan_avoid_minima(rel_path: str, text: str) -> list[Finding]:
    """Reject **minima**; prefer **requirements**, **floors**, **conditions**, or a context-specific term."""
    findings: list[Finding] = []
    lines = text.splitlines()
    in_fence = False

    for idx, raw in enumerate(lines, start=1):
        if raw.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue

        if _MINIMA_WORD.search(raw):
            findings.append(
                Finding(
                    file=rel_path,
                    line=idx,
                    rule="avoid-minima",
                    text=raw.strip(),
                ),
            )

    return findings


def scan_avoid_seriously(rel_path: str, text: str) -> list[Finding]:
    """Reject **seriously**; prefer **materially** / **material** (the defined Materiality threshold)."""
    findings: list[Finding] = []
    lines = text.splitlines()
    in_fence = False

    for idx, raw in enumerate(lines, start=1):
        if raw.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue

        if _SERIOUSLY_WORD.search(_mask_inline_code_and_link_targets(raw)):
            findings.append(
                Finding(
                    file=rel_path,
                    line=idx,
                    rule="avoid-seriously",
                    text=raw.strip(),
                ),
            )

    return findings


def scan_avoid_reasonably_well(rel_path: str, text: str) -> list[Finding]:
    """Reject **reasonably well** / **reasonably effective**; undefined threshold. Name the purpose instead (e.g. would still prevent the material harm or systemic risk)."""
    findings: list[Finding] = []
    lines = text.splitlines()
    in_fence = False

    for idx, raw in enumerate(lines, start=1):
        if raw.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue

        if _REASONABLY_WELL.search(_mask_inline_code_and_link_targets(raw)):
            findings.append(
                Finding(
                    file=rel_path,
                    line=idx,
                    rule="avoid-reasonably-well-or-effective",
                    text=raw.strip(),
                ),
            )

    return findings


def scan_avoid_reasonably_observable(rel_path: str, text: str) -> list[Finding]:
    """Reject **reasonably observable**; undefined threshold. Use the defined **material** standard (e.g. **when material Proxy Divergence is observable**)."""
    if rel_path == "doc_architecture.md":
        return []
    findings: list[Finding] = []
    lines = text.splitlines()
    in_fence = False

    for idx, raw in enumerate(lines, start=1):
        if raw.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue

        if _REASONABLY_OBSERVABLE.search(_mask_inline_code_and_link_targets(raw)):
            findings.append(
                Finding(
                    file=rel_path,
                    line=idx,
                    rule="avoid-reasonably-observable",
                    text=raw.strip(),
                ),
            )

    return findings


def scan_avoid_competent_forum(rel_path: str, text: str) -> list[Finding]:
    """Reject **competent forum** (also **competent family** / **competent track**); ambiguous between skilled and authorized. Say **forum with jurisdiction** (or family / track with jurisdiction over the matter)."""
    findings: list[Finding] = []
    lines = text.splitlines()
    in_fence = False

    for idx, raw in enumerate(lines, start=1):
        if raw.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue

        if _COMPETENT_FORUM.search(_mask_inline_code_and_link_targets(raw)):
            findings.append(
                Finding(
                    file=rel_path,
                    line=idx,
                    rule="avoid-competent-forum",
                    text=raw.strip(),
                ),
            )

    return findings


def scan_avoid_court_family(rel_path: str, text: str) -> list[Finding]:
    """Reject **court** / **courts** in institutional senses; prefer **forum** / **forums**."""
    findings: list[Finding] = []
    lines = text.splitlines()
    in_fence = False

    for idx, raw in enumerate(lines, start=1):
        if raw.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue

        if rel_path == "doc_architecture.md" and "`court" in raw:
            continue

        if _COURT_FAMILY.search(raw):
            findings.append(
                Finding(
                    file=rel_path,
                    line=idx,
                    rule="avoid-court-family",
                    text=raw.strip(),
                ),
            )

    return findings


def _mask_allowed_tribunal_spans(line: str) -> str:
    masked = line
    masked = _TRIBUNAL_ALLOWED_EXTERNAL.sub(lambda m: " " * len(m.group(0)), masked)
    return masked


def scan_avoid_tribunal_family(rel_path: str, text: str) -> list[Finding]:
    """Reject internal **tribunal** / **tribunals**; prefer **forum**, **bench**, **panel**, or **adjudicative body**."""
    findings: list[Finding] = []
    lines = text.splitlines()
    in_fence = False

    for idx, raw in enumerate(lines, start=1):
        if raw.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue

        if rel_path == "doc_architecture.md" and "`tribunal" in raw:
            continue

        check_line = _mask_allowed_tribunal_spans(_mask_inline_code_and_link_targets(raw))
        if _TRIBUNAL_FAMILY.search(check_line):
            findings.append(
                Finding(
                    file=rel_path,
                    line=idx,
                    rule="avoid-tribunal-family",
                    text=raw.strip(),
                ),
            )

    return findings


_HTML_ID_ATTR = re.compile(r'\bid\s*=\s*"[^"]*"', re.IGNORECASE)


@lru_cache(maxsize=65536)
def _mask_inline_code_and_link_targets(line: str) -> str:
    """Hide inline code, Markdown link destinations, and HTML id attributes while preserving link text.

    HTML ``id="…"`` values stay lowercase for stable inbound URLs and are not prose casing.
    """
    # Mask stable HTML anchors before character-walk masking so casing rules ignore them.
    masked = _HTML_ID_ATTR.sub(lambda m: " " * len(m.group(0)), line)
    chars = list(masked)
    idx = 0
    while idx < len(chars):
        if chars[idx] == "`":
            end = masked.find("`", idx + 1)
            if end == -1:
                for mask_idx in range(idx, len(chars)):
                    chars[mask_idx] = " "
                break
            for mask_idx in range(idx, end + 1):
                chars[mask_idx] = " "
            idx = end + 1
            continue
        if chars[idx] == "]" and idx + 1 < len(chars) and chars[idx + 1] == "(":
            end = masked.find(")", idx + 2)
            if end == -1:
                for mask_idx in range(idx + 1, len(chars)):
                    chars[mask_idx] = " "
                break
            for mask_idx in range(idx + 1, end + 1):
                chars[mask_idx] = " "
            idx = end + 1
            continue
        idx += 1
    return "".join(chars)


def scan_load_bearing_capitalization(rel_path: str, text: str) -> list[Finding]:
    """Require load-bearing **Rights Floor** / **Foundational Rights** / forum-family-name casing outside links, code, and HTML ids."""
    findings: list[Finding] = []
    lines = text.splitlines()
    in_fence = False
    fence_lang = ""

    for idx, raw in enumerate(lines, start=1):
        if raw.strip().startswith("```"):
            in_fence = not in_fence
            fence_lang = raw.strip()[3:].strip().lower() if in_fence else ""
            continue
        if in_fence:
            if fence_lang in _STANDING_RECORD_FENCE_PROSE and rel_path not in _STANDING_RECORD_CASING_EXEMPT:
                if any(m.group(0) not in _STANDING_RECORD_CASING_OK for m in _STANDING_RECORD_SPACED.finditer(raw)):
                    findings.append(
                        Finding(file=rel_path, line=idx, rule="load-bearing-standing-record-casing", text=raw.strip()),
                    )
                if any(m.group(0) not in _CERT_RECORD_CASING_OK for m in _CERT_RECORD_ANY_CASE.finditer(raw)):
                    findings.append(
                        Finding(file=rel_path, line=idx, rule="load-bearing-certification-record-casing", text=raw.strip()),
                    )
                if any(m.group(0) not in _CONSTITUTIONAL_REVIEW_PANEL_CASING_OK for m in _CONSTITUTIONAL_REVIEW_PANEL_ANY_CASE.finditer(raw)):
                    findings.append(
                        Finding(file=rel_path, line=idx, rule="load-bearing-constitutional-review-panel-casing", text=raw.strip()),
                    )
            continue

        check_line = _mask_inline_code_and_link_targets(raw)
        if _RIGHTS_FLOOR_CASING.search(check_line):
            findings.append(
                Finding(
                    file=rel_path,
                    line=idx,
                    rule="load-bearing-rights-floor-casing",
                    text=raw.strip(),
                ),
            )
        if _FOUNDATIONAL_RIGHTS_CASING.search(check_line):
            findings.append(
                Finding(
                    file=rel_path,
                    line=idx,
                    rule="load-bearing-foundational-rights-casing",
                    text=raw.strip(),
                ),
            )
        if _FORUM_FAMILY_CASING.search(check_line):
            findings.append(
                Finding(
                    file=rel_path,
                    line=idx,
                    rule="load-bearing-forum-family-casing",
                    text=raw.strip(),
                ),
            )
        if rel_path not in _STANDING_RECORD_CASING_EXEMPT and any(
            match.group(0) not in _CERT_RECORD_CASING_OK for match in _CERT_RECORD_ANY_CASE.finditer(check_line)
        ):
            findings.append(
                Finding(
                    file=rel_path,
                    line=idx,
                    rule="load-bearing-certification-record-casing",
                    text=raw.strip(),
                ),
            )
        if rel_path not in _STANDING_RECORD_CASING_EXEMPT and any(
            match.group(0) not in _STANDING_RECORD_CASING_OK for match in _STANDING_RECORD_ANY_CASE.finditer(check_line)
        ):
            findings.append(
                Finding(
                    file=rel_path,
                    line=idx,
                    rule="load-bearing-standing-record-casing",
                    text=raw.strip(),
                ),
            )
        if rel_path not in _STANDING_RECORD_CASING_EXEMPT and any(
            match.group(0) not in _CONSTITUTIONAL_REVIEW_PANEL_CASING_OK
            for match in _CONSTITUTIONAL_REVIEW_PANEL_ANY_CASE.finditer(check_line)
        ):
            findings.append(
                Finding(
                    file=rel_path,
                    line=idx,
                    rule="load-bearing-constitutional-review-panel-casing",
                    text=raw.strip(),
                ),
            )

    return findings


def scan_avoid_should_not_prohibitions(rel_path: str, text: str) -> list[Finding]:
    """Reject **should not** prohibitions; use **must not** for binding negative constraints."""
    findings: list[Finding] = []
    lines = text.splitlines()
    in_fence = False

    for idx, raw in enumerate(lines, start=1):
        if raw.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue

        check_line = _mask_inline_code_and_link_targets(raw)
        if _SHOULD_NOT_PROHIBITION.search(check_line):
            findings.append(
                Finding(
                    file=rel_path,
                    line=idx,
                    rule="avoid-should-not-prohibitions",
                    text=raw.strip(),
                ),
            )

    return findings


def scan_malformed_constitutional_phrasing(rel_path: str, text: str) -> list[Finding]:
    """Flag grammar glitches from bad ``constitutional`` compounding (prefer **this Constitution** or *constitutionally* …)."""
    findings: list[Finding] = []
    lines = text.splitlines()
    in_fence = False

    for idx, raw in enumerate(lines, start=1):
        if raw.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue

        for rule_name, pat in _MALFORMED_CONSTITUTIONAL:
            if pat.search(raw):
                findings.append(
                    Finding(
                        file=rel_path,
                        line=idx,
                        rule=rule_name,
                        text=raw.strip(),
                    ),
                )
                break

    return findings


def scan_avoid_definition_map_label(rel_path: str, text: str) -> list[Finding]:
    """Reject **Definition map.** meta-labels; integrate term relationships in plain prose."""
    findings: list[Finding] = []
    lines = text.splitlines()
    in_fence = False

    for idx, raw in enumerate(lines, start=1):
        if raw.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if _DEFINITION_MAP_LABEL.search(raw):
            findings.append(
                Finding(
                    file=rel_path,
                    line=idx,
                    rule="avoid-definition-map-label",
                    text=raw.strip(),
                ),
            )

    return findings


def scan_avoid_router_read_label(rel_path: str, text: str) -> list[Finding]:
    """Reject **Router read:** body labels; CJS-0.105 §1 routing belongs in Trace bullets."""
    if not rel_path.startswith(_IMPLEMENTATION_CORPUS_PREFIXES):
        return []
    findings: list[Finding] = []
    lines = text.splitlines()
    in_fence = False

    for idx, raw in enumerate(lines, start=1):
        if raw.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if _ROUTER_READ_LABEL.search(raw):
            findings.append(
                Finding(
                    file=rel_path,
                    line=idx,
                    rule="avoid-router-read-label",
                    text=raw.strip(),
                ),
            )

    return findings


def report_markdown(run_date: str, scope: list[str], findings: list[Finding]) -> str:
    lines: list[str] = [
        f"# Lexical vocabulary audit — {run_date}",
        "",
        "Rules:",
        "- **`forbidden-cloud`:** standalone **cloud** → use **info-sphere** (and related) terminology.",
        "- **`corpus-no-bare-charter`:** in scoped files, standalone **charter** / **Charter** → name which one: **System Charter**, **Institutional Charter**, or **Constitutional Charter**, or **Adoption Charter**; or use **constitutional** / **this Constitution** for Corpus sense. **Allowed:** `corporate charter`; `treaty, compact, or Constitutional Charter`; `adoption, federation, or charter`; verb forms such as `supervise, charter, or …` / `hold a charter over`; the defined terms **System Charter**, **Institutional Charter**, **Constitutional Charter**, **Adoption Charter**, **Charter Role Map**; `#charter…` anchors.",
        "- **`malformed-constitutional-*`:** reject **this constitutional.** / **implement this constitutional.** / **the constitutional requires** / **under the constitutional.** (line-end) / **with this constitutional when** / **constitutional-free**, and hyphen glitches **constitutional-valid**, **constitutional-bounded**, **constitutional-governed**, **constitutional-scaled**, **constitutional-compatible**, **constitutional-applicable**, **constitutional-material**, **constitutional-hook** (use *constitutionally …* or **this Constitution** / **constitutional hook** as appropriate).",
        "- **`prefer-sentients-not-person-people-phrasing`:** reject standalone **person** / **persons** (including possessives), **people**, and **people and agents** → use **sentient** / **sentients** (or another defined corpus term). Exceptions are preserved by boundary rules for compounds and lemmas such as **in-person**, **personal**, **personnel**, **persona**, **personalized**, and **non-personal data**.",
        "- **`avoid-accession-jargon`:** reject **accede**, **acceding**, and **accession** → prefer **join** / **joining** / **additional parties** adoption wording.",
        "- **`avoid-undefined-breach-family`:** reject standalone **breach** / **breaches** / **breached** / **breaching**, **duty breach**, and **duty-breaching** → prefer **violation**, **non-compliance**, **unmet duties**, or defined Chapter Ten typing (see `.cursor/rules/clarity.mdc`). *Enforced on every scanned file except `doc_architecture.md` (AUDIT-SCOPE-01).*",
        "- **`avoid-seriously`:** reject **seriously** → use **materially** / **material** (the defined [Subcore 3-N — Materiality](definitions/materiality_and_scrutiny.md#materiality-determination) threshold), not an intensity adverb.",
        "- **`avoid-reasonably-well-or-effective`:** reject **reasonably well** / **reasonably effective** / **reasonably effectively** (undefined threshold) → name the purpose the alternative must serve, e.g. **would still prevent the material harm or systemic risk**.",
        "- **`avoid-reasonably-observable`:** reject **reasonably observable** (undefined threshold) → use the defined **material** standard, e.g. **when material Proxy Divergence is observable**. *Enforced on every scanned file except `doc_architecture.md` (AUDIT-SCOPE-01).*",
        "- **`avoid-instrument`:** reject **instrument** / **instruments** → name the thing (**System Charter**, **Institutional Charter**, **rule set**, **record**, **act**), or use **document** / **text**. *Currently enforced on the numbered `core_*` and `corpus_*` files, `implementation/`, the front doors, guides, docs, `evaluation/` and `project/` (`_INSTRUMENT_SCOPE` and `_INSTRUMENT_SCOPE_PREFIXES`), except dated records and translation drafts, inside `tools/lexical_vocabulary_audit.py`.*",
        "- **`avoid-segregation`:** reject **segregation** / **segregate** / **segregated** / **segregating** → the seat rule is **separation of duties**; for holding things apart say **separate holding** (funds, weights, keys), **isolation** (information, data), or **separation**. *Enforced on the same files as `avoid-instrument`.*",
        "- **`avoid-disinterested`:** reject **disinterested** → say **independent** (defined in Chapter Three, *Independence*: outside the Material Control Line of the party whose act is at issue and of every Interested Party), usually **independent of** the party or act; use **impartial** only when the sense is unbiased. *Enforced on the same files as `avoid-instrument`.*",
        "- **`avoid-merits-authority`:** reject **merits authority** / **merits authorities** → say **jurisdiction** (a forum family's scope under Chapter Fourteen) or **decision-making authority** (what a role may decide). Related words such as *merits forum* and *merits decision* are not banned. *Enforced on the same files as `avoid-instrument`.*",
        "- **`avoid-versions-verb`:** reject **versions** used as a verb in a list of record duties (*enters, versions, preserves*) → say **amends** (the office that makes each new Record Version, Chapter Eight Part B §8) or **tracks versions of** (custody that keeps a version history). The plural noun (*prior versions*, *Record Versions*) is not banned. *Enforced on the same files as `avoid-instrument`.*\n"
        "- **`avoid-four-seat-floor`:** reject **four-seat floor** / **four-seat constitutional floor** → say **Four-Seat Constitutional Requirement** (Chapter Six §3) or **Four-Seat Requirement** for the short form; \"floor\" is reserved for the Chapter Four **Rights Floor**. *Enforced on the same files as the instrument ban.*",
        "- **`avoid-verifier`:** reject **verifier** / **verifiers** → say **verifying authority** (a body or sentient that verifies, authorizes, or decides is an authority; TERM-BODY-01 in `doc_architecture.md`). *Enforced on the same files as `avoid-instrument`, except `evaluation/` and `project/`.*",
        "- **`avoid-bullet`:** reject **bullet** / **bullets** / **sub-bullet** → name the thing itself: the rule, condition, provision, or list (BULLET-WORD-01 in `doc_architecture.md`). *Enforced on the numbered `core_*` and `subcore_*` files and the `corpus_*` implementation files only.*",
        "- **`avoid-vehicle`:** reject figurative **vehicle** / **vehicles** (including **institutional vehicle**) → say **entity** for a successor, controlled, or nominee- or shell-held entity, or say that a sentient *used an institution to carry out a violation*; the corpus never defined the word. **Allowed:** the literal sense (*hazardous materials and vehicles*, *motor vehicle*). *Enforced on the same files as `avoid-instrument`.*",
        "- **`avoid-exculpatory-family`:** reject **exculpatory** / **inculpatory** → say what the material shows: that a sentient is not at fault, is less at fault, or is at fault. *Enforced on the same files as `avoid-cure-family`; write the words in backticks when a record must quote them.*",
        "- **`avoid-disparate-impact`:** reject **disparate impact** (hyphenated or not) → say **unequal impact**, or say that a rule keeps hitting one group harder than others. *Enforced on the same files as `avoid-salience-family`.*",
        "- **`avoid-salience-family`:** reject **salience** / **salient** (including **high-salience**) → say **important**, **serious**, **high risk**, or **needs special care**; say **attention** for what a system makes sentients notice. *Enforced on every scanned file except `doc_architecture.md`, and on the kits, guides, evaluation, and project files that `avoid-instrument` covers.*",
        "- **`review-in-tier-window`:** reject review of a measure, order, hold, stay, or interim decision \"inside the (matching) tier window\" → say **prompt-review window** (the tier window is the matter's outer limit, not when review of a measure in force begins). *Enforced on the same files as `avoid-cure-family`, except the dated move log in `doc_architecture.md`.*",
        "- **`avoid-minima`:** reject **minima** → prefer **requirements**, **floors**, **conditions**, or another context-specific term.",
        "- **`avoid-court-family`:** reject **court** / **courts** in institutional senses → prefer **forum** / **forums**, **forum family**, or **adjudicative body**.",
        "- **`avoid-tribunal-family`:** reject internal Chapter Fourteen / forum-governance **tribunal** / **tribunals** → prefer **forum** / **forums**, **forum family**, **panel**, **bench**, or **adjudicative body**. **Allowed:** external or historical tribunal wording where source fidelity or external legal-order references require it.",
        "- **`avoid-standing-calculus`:** reject **standing calculus** / **standing-calculus** (undefined jargon) → prefer **standing-record classification under Chapter Ten**, **classify standing records** on the Contribution and Violation axes, or other explicit Chapter Ten wording.",
        "- **`avoid-bare-drift`:** reject bare **drift** for stewardship, governance, incentive, or alignment divergence → prefer **misalignment** or **constitutional misalignment**. **Allowed:** **anti-drift**, **classification drift**, **version drift**, **editorial drift**, **cross-layer drift**, **Misclassification and misalignment**, and `reopening-drift` anchors.",
        "- **`avoid-bare-pathway`:** reject **pathway** / **pathways** without a qualifier that says which kind (after a determiner, conjunction, preposition, or generic adjective; at the start of a sentence, bullet, or cell; or as a `pathway-…` prefix compound) → prefer **gated pathway** (Chapter Three *Gated Pathway*) / a Chapter Twelve §6.2 type prefix in the standing sense (the retired **named pathway** and **named-pathway** are rejected too), **challenge** / **review** / **appeal** / **remedy** / **redress** / **contest** / **dispute-resolution** / **restorative** pathways for process routes, and **causal** / **harm** / **risk** / **reliance** / **service** or another explicit type elsewhere.",
        "- **`avoid-bare-check`:** in every scanned file except `doc_architecture.md` (AUDIT-SCOPE-01), reject the noun **check** / **checks** after a determiner or generic adjective (**the check**, **a failed check**, **its check**) → say which check: **formation check**, or the named part (standing check, authenticity check, staff safeguards check), or name what is checked. **Allowed:** verb uses (**the Chartered Party checks and records**, **check whether**, **check for**), qualified compounds (**formation check**, **standing check**, **authenticity check**, **staff safeguards check**), the term of art **independent check**, and **check window**.",
        "- **`avoid-bare-recheck`:** in every scanned file except `doc_architecture.md` (AUDIT-SCOPE-01), reject the noun **re-check** / **re-checks** / **recheck** / **rechecks** unless it follows **formation** → say **formation re-check**, or in other contexts **recertification**, **certification interval**, or the thing reassessed. **Allowed:** the verb forms (**re-checked**, **re-checking**) and **formation re-check**.",
        "- **`avoid-bare-level`:** in every scanned file except `doc_architecture.md` (AUDIT-SCOPE-01), reject the noun **level** / **levels** after a determiner or generic word (**the level**, **that level**, **those levels**) or at the start of a sentence, bullet, or cell → say which scale: **protection level**, **stewardship level**, **access level**, **disclosure level**, **severity level**, **evidence level**, **verification level**. **Allowed:** numbered forms (**Level 1** to **Level 4** in Treatment of Life by Status), **level of …**, ordinary degree senses (**at the level of**, **a level that**, **the level at which**), and any qualified compound. \"Tier\" names only the forum urgency tiers.",
        "- **`avoid-bare-share`:** in every scanned file except `doc_architecture.md` (AUDIT-SCOPE-01), reject the noun **share** / **shares** after a determiner, a possessive, or a generic word (**the share**, **its share**, **each system's share**) → say what it is a share of (**share of the revenue**), or use the defined term **Environmental Stress Share** (Chapter Three). **Allowed:** **share of …**, **share in …**, any qualified compound (**Environmental Stress Share**), and the verb (**bodies that share a reserve**, **shared**, **sharing**).",
        "- **`avoid-certify-question`:** in every scanned file except `doc_architecture.md` (AUDIT-SCOPE-01), reject \"certify a question\" and its family (**certified question(s)**, **uncertified questions**, **certification questions**, a question the lead forum **certifies**, the lists **refer, certify, or stay** and **referral, certification, and stay**, **certify or escalate**, and the heading **Escalation and certification**) → say **question for ruling** and **send for ruling** (Chapter Fourteen §6), with **refer**, **transfer**, and **stay** as the other moves. **Allowed:** every certification outcome and process (provisional, full, conditional, deferred, system, institutional, recertification) and **certification challenge**.",
        "- **`avoid-bare-pass`:** in every scanned file except `doc_architecture.md` (AUDIT-SCOPE-01), reject the noun **pass** after a determiner (**the pass**, **a pass**, **each pass**, **the passes**) → say **certification pass** (a whole run of a certification, validation, or recertification), **component evaluation** (one component's part of it; Chapter Eight Part B §6.1), or **review pass**; for a result say **passing result**. **Allowed:** the verb (**passes the tests**, **must pass**), **pass of …**, **pass/fail** and **pass or fail**, and any qualified compound (**first pass**, **full pass**).",
        "- **`avoid-alignment-record`:** in every scanned file except `doc_architecture.md` (AUDIT-SCOPE-01), reject the retired term **alignment record** / **alignment records** / **alignment-record** (outside Markdown link targets, inline code, and HTML ``id`` attributes) → say **System Certification Record** or **Institutional Certification Record** (**System or Institutional Certification Record** for both) for the record of a certification outcome, or **Forum Case Record** for a forum's file on a dispute. **Allowed:** **alignment certification**, **ongoing alignment validation**, and any full record name.",
        "- **`avoid-design-cause`:** in every scanned file except `doc_architecture.md` (AUDIT-SCOPE-01), reject the retired term **design cause** / **design-cause** and the phrase **the cause is design** → say **design-caused** (a finding of **design-caused misalignment**; Chapter Eight Part C §9.3.3). **Allowed:** **design-caused**, **operating-caused**, and the verb (**the design causes harm**).",
        "- **`avoid-component-pass`:** in every scanned file except `doc_architecture.md` (AUDIT-SCOPE-01), reject the retired term **component pass** / **component passes** → say **component evaluation** (one component's part of a certification pass; Chapter Eight Part B §6.1).",
        "- **`avoid-bare-run`:** in every scanned file except `doc_architecture.md` (AUDIT-SCOPE-01), reject the noun **run** / **runs** after a determiner (**the run**, **a run**, **each run**, **the runs**) → say **certification pass** or **review pass**, or name the thing. **Allowed:** the verb (**the system runs**, **checks run**), qualified compounds (**parallel run**, **test run**), idioms with a word between (**the long run**), **run sheet**, **run of …**, and **run by …** (the participle).",
        "- **`avoid-bare-condition`:** in every scanned file except `doc_architecture.md` (AUDIT-SCOPE-01), on a line that speaks of certification (certif-, go-live, reopening trigger, fulfillment, bounded authorization), reject the noun **condition** / **conditions** after a determiner, preposition, conjunction, or possessive, or at the start of a bullet or cell (**the conditions**, **with or without conditions**, **release from a condition**) → say **certification condition(s)**. Also rejects **condition deadline**, **condition fulfillment**, **condition release**, and **condition violation** on any line unless **certification** comes first. **Allowed:** any qualified form (**certification condition**, **continuing certification condition**, **operating conditions**, **Safe Conditions**, **corrective conditions** of a standing lock), the verb (**conditions the act**), and the other senses on lines that do not speak of certification.",
        "- **`avoid-bare-placement`:** in every scanned file except `doc_architecture.md` (AUDIT-SCOPE-01), reject the noun **placement** / **placements** after a determiner or generic word (**the placement**, **a placement**, **those placements**) or at the start of a sentence, bullet, or cell → say what is placed or which kind: **seat placement**, **role placement**, **Published Placement** (Chapter Six §6), **Corpus placement**, **display placement**, **paid placement**, or name the thing (**placement of the record seat**). **Allowed:** **placement of …**, any qualified compound, and the verb (**places**, **placed**, **placing**).",
        "- **`avoid-bare-designation`:** in every scanned file except `doc_architecture.md` (AUDIT-SCOPE-01), reject the noun **designation** / **designations** after a determiner, preposition, conjunction, or generic adjective (**the designation**, **a final designation**, **corresponding designation**, **for designation**), or at the start of a sentence, bullet, or cell; a `designation-…` compound counts as the noun → say which designation: **anti-constitutional-misconduct designation** (or **Chapter Thirteen designation**), **backup designation**, or name what is designated. **Allowed:** **designation of …**, **designation under …**, and any qualified form (**final anti-constitutional-misconduct designation**, **backup designation**, **ACMD**, **ACM designation**; each file defines the abbreviation at first use).",
        "- **`load-bearing-rights-floor-casing`:** reject lowercase **rights floor**, **rights floors**, and **rights-floor** outside Markdown link targets, inline code, and HTML ``id`` attributes → use **Rights Floor**, **Rights Floors**, or **Rights-Floor** for the named Chapter Four layer.",
        "- **`load-bearing-foundational-rights-casing`:** reject **Foundational rights** / **foundational rights** outside Markdown link targets, inline code, and HTML ``id`` attributes → use **Foundational Rights** when naming the Chapter Four title or layer.",
        "- **`load-bearing-standing-record-casing`:** reject lowercase or half-capitalized **standing record** / **standing records** / **standing-record** (and **Standing record**, **Standing records**) outside Markdown link targets, inline code, and HTML ``id`` attributes, in every scanned file except `doc_architecture.md` (its dated move log keeps the wording each move used) → write the defined term **Standing Record** / **Standing Records** (hyphenated modifier **Standing-Record**). Qualifiers before it (**contribution**, **violation**, **verified**, **operator**) keep their own casing: **a contribution Standing Record**.",
        "- **`load-bearing-certification-record-casing`:** reject lowercase or half-capitalized **certification record** / **certification records** (and **Certification record**) outside Markdown link targets, inline code, and HTML ``id`` attributes, in every scanned file except `doc_architecture.md` (its dated move log keeps the wording each move used); ``mermaid`` and ``text`` fences are checked too; all-caps titles stay → write the defined term **Certification Record** / **Certification Records**, with its qualifier: **System Certification Record**, **Institutional Certification Record**, or **System or Institutional Certification Record**.",
        "- **`load-bearing-forum-family-casing`:** reject lowercase **forum** / **forums** after a forum family name (**Sentient**, **Technical**, **Institutional**, **Environment**, **Integrity**, **Constitutional**) outside Markdown link targets, inline code, and HTML ``id`` attributes → use **Sentient Forums**, **Technical Forums**, and so on when the family is meant. Generic uses (forum family, lead forum) stay lowercase.",
        "- **`load-bearing-constitutional-review-panel-casing`:** reject lowercase or half-capitalized **constitutional review panel** / **Constitutional review panel** outside Markdown link targets, inline code, and HTML ``id`` attributes, in every scanned file except `doc_architecture.md` → write **Constitutional Review Panel**.",
        "- **`avoid-should-not-prohibitions`:** reject **should not** in corpus prose → use **must not** for binding negative constraints.",
        "- **`avoid-definition-map-label`:** reject **Definition map.** → integrate term relationships in plain prose; use *In plain terms* for reader orientation.",
        "- **`avoid-router-read-label`:** reject **Router read:** in implementation-corpus body prose → use `- Topic routing (primary owner):` or `- Topic routing (mandatory read-with):` bullets inside the Trace `<details>` block.",
        "- **`avoid-governance-layer-labels`:** reject **stakeholder governance**, **constitutional governance** (except Tetrad-sense **constitutional governance safeguards**), **constitutional governance layer**, **stakeholder governance layer**, **governance layer mechanism** / **governance-layer mechanism**, **stakeholder-layer**, and **two-tier constitutional and stakeholder governance** → name **Constitutional Contract Layer** vs **Stakeholder System Participation** (Preamble §3.2). Finding-profile codes **CCL** / **SSP** / **INT** remain allowed.",
        "",
        "## Scope",
    ]
    for file_path in scope:
        lines.append(f"- `{file_path}`")
    lines.extend(["", "## Findings"])
    if findings:
        lines.append("| File | Line | Rule | Snippet |")
        lines.append("|---:|---:|---|---|")
        for item in findings:
            snippet = item.text.replace("|", "\\|")
            if len(snippet) > 120:
                snippet = snippet[:117] + "..."
            lines.append(
                f"| `{item.file}` | {item.line} | `{item.rule}` | {snippet} |"
            )
        lines.append("")
        lines.append("## Result")
        lines.append("- `FAIL`")
    else:
        lines.append("- No occurrences detected.")
        lines.append("")
        lines.append("## Result")
        lines.append("- `PASS`")
    lines.append("")
    return "\n".join(lines)


def write_evidence(root: pathlib.Path, run_date: str, report: str) -> pathlib.Path:
    evidence_dir = root / "evidence" / run_date
    evidence_dir.mkdir(parents=True, exist_ok=True)
    evidence_file = evidence_dir / f"LEXICAL_VOCABULARY_AUDIT_{run_date}.md"
    evidence_file.write_text(report, encoding="utf-8")
    return evidence_file


def main() -> int:
    args = parse_args()
    run_internal_regression_checks()

    root = pathlib.Path(args.root).resolve()
    scope = args.scope or binding_corpus_scope(root, include_support_docs=True)

    findings: list[Finding] = []
    for rel_path in scope:
        file_path = root / rel_path
        if not file_path.is_file():
            print(
                f"lexical_vocabulary_audit: skipping missing scope file: {rel_path}",
                file=sys.stderr,
            )
            continue
        text = load_text(file_path)
        findings.extend(scan_cloud(rel_path, text))
        findings.extend(scan_corpus_no_bare_charter(rel_path, text))
        findings.extend(scan_malformed_constitutional_phrasing(rel_path, text))
        findings.extend(scan_prefer_sentients_not_people_phrasing(rel_path, text))
        findings.extend(scan_avoid_accession_jargon(rel_path, text))
        findings.extend(scan_avoid_minima(rel_path, text))
        findings.extend(scan_avoid_seriously(rel_path, text))
        findings.extend(scan_avoid_reasonably_well(rel_path, text))
        findings.extend(scan_avoid_reasonably_observable(rel_path, text))
        findings.extend(scan_avoid_competent_forum(rel_path, text))
        findings.extend(scan_avoid_court_family(rel_path, text))
        findings.extend(scan_avoid_tribunal_family(rel_path, text))
        findings.extend(scan_avoid_standing_calculus(rel_path, text))
        findings.extend(scan_avoid_bare_drift(rel_path, text))
        findings.extend(scan_avoid_bare_pathway(rel_path, text))
        findings.extend(scan_avoid_bare_check(rel_path, text))
        findings.extend(scan_avoid_bare_recheck(rel_path, text))
        findings.extend(scan_avoid_bare_level(rel_path, text))
        findings.extend(scan_avoid_bare_share(rel_path, text))
        findings.extend(scan_avoid_bare_placement(rel_path, text))
        findings.extend(scan_avoid_bare_designation(rel_path, text))
        findings.extend(scan_avoid_bare_pass(rel_path, text))
        findings.extend(scan_avoid_bare_run(rel_path, text))
        findings.extend(scan_avoid_component_pass(rel_path, text))
        findings.extend(scan_avoid_design_cause(rel_path, text))
        findings.extend(scan_avoid_alignment_record(rel_path, text))
        findings.extend(scan_avoid_bare_condition(rel_path, text))
        findings.extend(scan_avoid_certify_question(rel_path, text))
        findings.extend(scan_load_bearing_capitalization(rel_path, text))
        findings.extend(scan_avoid_should_not_prohibitions(rel_path, text))
        findings.extend(scan_avoid_definition_map_label(rel_path, text))
        findings.extend(scan_avoid_router_read_label(rel_path, text))
        findings.extend(scan_avoid_governance_layer_labels(rel_path, text))
        findings.extend(scan_avoid_cure_family(rel_path, text))
        findings.extend(scan_avoid_exculpatory_family(rel_path, text))
        if rel_path != "doc_architecture.md":  # its dated move log keeps the wording each move used
            findings.extend(scan_avoid_salience_family(rel_path, text))
            findings.extend(scan_avoid_disparate_impact(rel_path, text))
        if rel_path != "doc_architecture.md":  # its dated move log keeps the wording each move used
            findings.extend(scan_review_in_tier_window(rel_path, text))
        if rel_path != "doc_architecture.md":  # its dated move log keeps the wording each move used
            findings.extend(scan_avoid_window_clock_names(rel_path, text))
        if rel_path != "doc_architecture.md":  # its dated move log keeps the wording each move used
            findings.extend(scan_avoid_bare_adoption_transition(rel_path, text))
            findings.extend(scan_avoid_transition_senses(rel_path, text))
        if rel_path not in _BREACH_FAMILY_EXEMPT:
            findings.extend(scan_avoid_breach_family(rel_path, text))
        if _in_instrument_scope(rel_path):
            findings.extend(scan_avoid_instrument(rel_path, text))
        if _in_instrument_scope(rel_path):
            findings.extend(scan_avoid_segregation(rel_path, text))
            findings.extend(scan_avoid_disinterested(rel_path, text))
            findings.extend(scan_avoid_merits_authority(rel_path, text))
            findings.extend(scan_avoid_versions_verb(rel_path, text))
            findings.extend(scan_avoid_four_seat_floor(rel_path, text))
        if _in_verifier_scope(rel_path):
            findings.extend(scan_avoid_verifier(rel_path, text))
        if _in_instrument_scope(rel_path):
            findings.extend(scan_avoid_vehicle(rel_path, text))
        if _in_bullet_scope(rel_path):
            findings.extend(scan_avoid_bullet(rel_path, text))

    if not args.scope:
        # The instrument ban also covers reader-facing files outside the binding scope (kits, guides, front doors).
        for pattern in ("implementation/**/*.md", "guides/**/*.md", "docs/*.md", "evaluation/**/*.md", "project/**/*.md", "START_HERE.md"):
            for extra in sorted(root.glob(pattern)):
                rel_path = extra.relative_to(root).as_posix()
                if rel_path in scope or not _in_instrument_scope(rel_path):
                    continue
                findings.extend(scan_avoid_instrument(rel_path, load_text(extra)))
                findings.extend(scan_avoid_segregation(rel_path, load_text(extra)))
                findings.extend(scan_avoid_disinterested(rel_path, load_text(extra)))
                findings.extend(scan_avoid_merits_authority(rel_path, load_text(extra)))
                findings.extend(scan_avoid_versions_verb(rel_path, load_text(extra)))
                findings.extend(scan_avoid_four_seat_floor(rel_path, load_text(extra)))
                if _in_verifier_scope(rel_path):
                    findings.extend(scan_avoid_verifier(rel_path, load_text(extra)))
                findings.extend(scan_avoid_vehicle(rel_path, load_text(extra)))
                findings.extend(scan_avoid_salience_family(rel_path, load_text(extra)))
                findings.extend(scan_avoid_disparate_impact(rel_path, load_text(extra)))

    report = report_markdown(args.date, scope, findings)
    if args.write_evidence:
        evidence_path = write_evidence(root, args.date, report)
        print(f"Wrote evidence report: {evidence_path}")
    else:
        print(report)

    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Audit selected Chapter Three compound heading/member order contracts.

The goal is not to infer every possible semantic grouping. This checker is a
deliberately narrow drift tripwire for headings whose visible term sequence is
intended to mirror the internal reading order or member list.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


from ch5_paths import CH5_BANDS, CH5_INDEX


# Membership and alphabetical IDs follow the migration map. Cluster rosters retain their own order.
EXPECTED_TOPIC_GROUPS = {'### Def.A-S1 Accountability, Contestability, and Redress Pathways': ['Def.A-S1.1 Adjudication and Dispute '
                                                                       'Resolution',
                                                                       'Def.A-S1.2 Attributable Action',
                                                                       'Def.A-S1.3 Attribution Integrity',
                                                                       'Def.A-S1.4 Binding Order',
                                                                       'Def.A-S1.5 Class Repair Window',
                                                                       'Def.A-S1.6 Collective Accountability '
                                                                       'Failure',
                                                                       'Def.A-S1.7 Contestability',
                                                                       'Def.A-S1.8 Due Process',
                                                                       'Def.A-S1.9 Enforcement Record',
                                                                       'Def.A-S1.10 Force Majeure',
                                                                       'Def.A-S1.11 Formation Check',
                                                                       'Def.A-S1.12 Freeze',
                                                                       'Def.A-S1.13 Interim Hold',
                                                                       'Def.A-S1.14 Merits Determination',
                                                                       'Def.A-S1.15 Negligence',
                                                                       'Def.A-S1.16 Obstruction',
                                                                       'Def.A-S1.17 Proposal Publication Integrity',
                                                                       'Def.A-S1.18 Record Integrity',
                                                                       'Def.A-S1.19 Redress and Remediation',
                                                                       'Def.A-S1.20 Remediation Readiness',
                                                                       'Def.A-S1.21 Remedy System',
                                                                       'Def.A-S1.22 Restorative Justice',
                                                                       'Def.A-S1.23 Timely Resolution',
                                                                       'Def.A-S1.24 Under Challenge'],
 '### Def.A-S6 Contingent Claim, Event-Contract Market, Game of Chance, and Insider Advantage': ['Def.A-S6.1 '
                                                                                                 'Contingent '
                                                                                                 'Claim',
                                                                                                 'Def.A-S6.2 '
                                                                                                 'Event-Contract '
                                                                                                 'Market',
                                                                                                 'Def.A-S6.3 '
                                                                                                 'Game of '
                                                                                                 'Chance',
                                                                                                 'Def.A-S6.4 '
                                                                                                 'Insider '
                                                                                                 'Advantage',
                                                                                                 'Def.A-S6.5 '
                                                                                                 'Settlement '
                                                                                                 'Source'],
 '### Def.A-S3 Governance Seats, Records, and Binding Acts': ['Def.A-S3.10 Competency Gate',
                                                              'Def.A-S3.1 Contest Seat',
                                                              'Def.A-S3.13 Contract Record',
                                                              'Def.A-S3.14 Contractor Record',
                                                              'Def.A-S3.2 Initiating Seat',
                                                              'Def.A-S3.3 Materially Binding Act',
                                                              'Def.A-S3.4 Materially Binding Act Record',
                                                              'Def.A-S3.5 Primary Role',
                                                              'Def.A-S3.11 Public Draw',
                                                              'Def.A-S3.6 Record Custodian',
                                                              'Def.A-S3.7 Record Seat',
                                                              'Def.A-S3.8 Record-Opening Authority',
                                                              'Def.A-S3.12 Sortition',
                                                              'Def.A-S3.9 Verify-or-Authorize Seat'],
 '### Def.A-S4 Governance, Covered Bodies, and Influence': ['Def.A-S4.1 Covered Body',
                                                            'Def.A-S4.2 Decentralization',
                                                            'Def.A-S4.3 Governance',
                                                            'Def.A-S4.4 Independence',
                                                            'Def.A-S4.5 Integrity Trigger',
                                                            'Def.A-S4.6 Interested Party',
                                                            'Def.A-S4.7 Major Influencer',
                                                            'Def.A-S4.8 Material Control Line',
                                                            'Def.A-S4.9 Public Figure',
                                                            'Def.A-S4.10 Standardization'],
 '### Def.A-S5 Market Structure and Concentration': ['Def.A-S5.1 Consolidation Ceiling',
                                                     'Def.A-S5.2 Market Concentration Threshold',
                                                     'Def.A-S5.3 Market Structure'],
 '### Def.A-S2 Protected Reporting and Anti-Retaliation': ['Def.A-S2.1 Protected Reporting (Whistleblowing)',
                                                           'Def.A-S2.2 Protected Reporting Retaliation and '
                                                           'Access Interference'],
 '### Def.C-S1 Community-Anchored Continuity: Indigenous, Language, Culture, and Heritage': ['Def.C-S1.1 '
                                                                                             'Indigenous '
                                                                                             'Continuity',
                                                                                             'Def.C-S1.2 '
                                                                                             'Language, '
                                                                                             'Culture, and '
                                                                                             'Heritage'],
 '### Def.C-S10 Systemic Effects and Capture': ['Def.C-S10.1 Anti-Capture',
                                                'Def.C-S10.2 System Capture',
                                                'Def.C-S10.3 Systemic',
                                                'Def.C-S10.4 Systemic Materiality'],
 '### Def.C-S2 Constitutional Efficiency, Productive Capacity, Avoidable Burden, and Burden-Reduction Duty': ['Def.C-S2.1 '
                                                                                                              'Avoidable '
                                                                                                              'Burden',
                                                                                                              'Def.C-S2.2 '
                                                                                                              'Burden-Reduction '
                                                                                                              'Duty',
                                                                                                              'Def.C-S2.3 '
                                                                                                              'Constitutional '
                                                                                                              'Efficiency',
                                                                                                              'Def.C-S2.4 '
                                                                                                              'Productive '
                                                                                                              'Capacity',
                                                                                                              'Def.C-S2.5 '
                                                                                                              'Shared-System '
                                                                                                              'Capacity'],
 '### Def.C-S3 Dependency and Cross-System Support': ['Def.C-S3.1 Cross-System Extraction',
                                                      'Def.C-S3.2 Dependency',
                                                      'Def.C-S3.3 Proportionate Cross-System Support'],
 '### Def.C-S4 Ecological Integrity, Footprint, and Sustainability': ['Def.C-S4.1 Ecological Footprint',
                                                                      'Def.C-S4.2 Ecological Integrity',
                                                                      'Def.C-S4.3 Ecological Recovery '
                                                                      'Capacity',
                                                                      'Def.C-S4.4 Environmental Stress '
                                                                      'Share',
                                                                      'Def.C-S4.5 Intergenerational '
                                                                      'Responsibility',
                                                                      'Def.C-S4.6 Sustainability'],
 '### Def.C-S5 Emergency and Contingency Cluster': ['Def.C-S5.1 Constitutional Emergency and Contingency',
                                                    'Def.C-S5.2 Emergency and Contingency',
                                                    'Def.C-S5.3 Emergency Pre-Deliberation Action (Binding '
                                                    'Collective Choice)',
                                                    'Def.C-S5.4 Stakeholder Emergency and Contingency',
                                                    'Def.C-S5.5 Temporary Continuity Authority'],
 '### Def.C-S6 Resilience, Safety, Reversibility, Self-Healing, Cascading Failure, Existential Risk, Environmental Preconditions, and Wellbeing': ['Def.C-S6.1 '
                                                                                                                                                   'Cascading '
                                                                                                                                                   'Failure',
                                                                                                                                                   'Def.C-S6.2 '
                                                                                                                                                   'Environmental '
                                                                                                                                                   'Preconditions',
                                                                                                                                                   'Def.C-S6.3 '
                                                                                                                                                   'Existential '
                                                                                                                                                   'Risk',
                                                                                                                                                   'Def.C-S6.4 '
                                                                                                                                                   'Reversibility',
                                                                                                                                                   'Def.C-S6.5 '
                                                                                                                                                   'Risk',
                                                                                                                                                   'Def.C-S6.6 '
                                                                                                                                                   'Risk '
                                                                                                                                                   'Evaluation',
                                                                                                                                                   'Def.C-S6.7 '
                                                                                                                                                   'Safety '
                                                                                                                                                   '(Constitutional '
                                                                                                                                                   'Constraint)',
                                                                                                                                                   'Def.C-S6.8 '
                                                                                                                                                   'Self-Healing',
                                                                                                                                                   'Def.C-S6.9 '
                                                                                                                                                   'Wellbeing'],
 '### Def.C-S7 Survival-Floor Continuity: Bodily Maintenance, Occupancy, and Environment': ['Def.C-S7.1 '
                                                                                            'Bodily-Maintenance '
                                                                                            'Access',
                                                                                            'Def.C-S7.2 '
                                                                                            'Occupancy '
                                                                                            'Continuity'],
 '### Def.C-S8 System Alignment Certification, System Certification Record, System Classification Record, and System Data Types Record': ['Def.C-S8.1 '
                                                                                                                                          'System '
                                                                                                                                          'Alignment '
                                                                                                                                          'Certification',
                                                                                                                                          'Def.C-S8.2 '
                                                                                                                                          'System '
                                                                                                                                          'Certification '
                                                                                                                                          'Record',
                                                                                                                                          'Def.C-S8.3 '
                                                                                                                                          'System '
                                                                                                                                          'Classification '
                                                                                                                                          'Record',
                                                                                                                                          'Def.C-S8.4 '
                                                                                                                                          'System '
                                                                                                                                          'Data '
                                                                                                                                          'Types '
                                                                                                                                          'Record'],
 '### Def.C-S9 System Boundaries, Integrity, and Exit': ['Def.C-S9.1 Charter Pointer',
                                                         'Def.C-S9.2 Charter Role Map',
                                                         'Def.C-S9.3 Chartered Party',
                                                         'Def.C-S9.4 Constitutional Charter',
                                                         'Def.C-S9.5 Institution',
                                                         'Def.C-S9.6 Institutional Charter',
                                                         'Def.C-S9.7 Process',
                                                         'Def.C-S9.8 System',
                                                         'Def.C-S9.9 System Boundaries',
                                                         'Def.C-S9.10 System Boundary Integrity',
                                                         'Def.C-S9.11 System Charter',
                                                         'Def.C-S9.12 Systemic Lock-In'],
 '### Def.I-S1 Incentive Alignment, Proxy Integrity, and Contingent Settlement': ['Def.I-S1.1 Incentive '
                                                                                  'Alignment',
                                                                                  'Def.I-S1.2 Incentive '
                                                                                  'Alignment — Baseline '
                                                                                  'Constitutional Alignment',
                                                                                  'Def.I-S1.3 Incentive '
                                                                                  'Alignment — Contingent '
                                                                                  'Claims, Games of Chance, '
                                                                                  'and Event-Contract '
                                                                                  'Markets',
                                                                                  'Def.I-S1.4 Incentive '
                                                                                  'Alignment — Strategic, '
                                                                                  'Scaled, and Adversarial '
                                                                                  'Evaluation',
                                                                                  'Def.I-S1.5 Misaligned '
                                                                                  'Reward Correction',
                                                                                  'Def.I-S1.6 Misalignment '
                                                                                  'Detection',
                                                                                  'Def.I-S1.7 Open Systems, '
                                                                                  'Data, and Auditing'],
 '### Def.O-S1 Materiality, Impact, Risk, and Proxy Integrity': ['Def.O-S1.1 Domain-Specific Materiality',
                                                                 'Def.O-S1.2 Material',
                                                                 'Def.O-S1.3 Material Degradation',
                                                                 'Def.O-S1.4 Material Impact',
                                                                 'Def.O-S1.5 Material Risk',
                                                                 'Def.O-S1.6 Materiality',
                                                                 'Def.O-S1.7 Materiality Integrity '
                                                                 'Constraint',
                                                                 'Def.O-S1.8 Materiality under Uncertainty',
                                                                 'Def.O-S1.9 Proxy Divergence'],
 '### Def.P-S1 Agency, Consent, and Anti-Coercion': ['Def.P-S1.1 Coercion and Manipulation',
                                                     'Def.P-S1.2 Consent',
                                                     'Def.P-S1.3 Consent, Sexual',
                                                     'Def.P-S1.4 Meaningful Agency'],
 '### Def.P-S2 Assembly, Collective Organization, and Institutional Formation': ['Def.P-S2.1 Assembly',
                                                                                 'Def.P-S2.2 Business '
                                                                                 'Creation',
                                                                                 'Def.P-S2.3 Collective '
                                                                                 'Organization',
                                                                                 'Def.P-S2.4 Commercial '
                                                                                 'Compliance',
                                                                                 'Def.P-S2.8 Political Party',
                                                                                 'Def.P-S2.6 Public and Shared '
                                                                                 'Spaces',
                                                                                 'Def.P-S2.5 System '
                                                                                 'Creation',
                                                                                 'Def.P-S2.7 Worker Union'],
 '### Def.P-S3 Fairness, Protected Characteristics, and Nondiscrimination': ['Def.P-S3.1 Procedural Fairness',
                                                                             'Def.P-S3.2 Protected '
                                                                             'Characteristic Proxying and '
                                                                             'Unequal Impact',
                                                                             'Def.P-S3.3 Protected '
                                                                             'Characteristics',
                                                                             'Def.P-S3.4 Protected '
                                                                             'Intimate-Signal Gating and '
                                                                             'Article VII-E (Adult '
                                                                             'Consensual Commercial Sexual '
                                                                             'Services and Sexual '
                                                                             'Exploitation) Status '
                                                                             'Circumvention',
                                                                             'Def.P-S3.5 Substantive '
                                                                             'Fairness'],
 '### Def.P-S4 Family, Care, Reproductive Autonomy, and Instantiation': ['Def.P-S4.1 Derived Sentient',
                                                                         'Def.P-S4.2 Family and Care '
                                                                         'Relationships',
                                                                         'Def.P-S4.3 Instantiation Consent',
                                                                         'Def.P-S4.4 Non-Separation',
                                                                         'Def.P-S4.5 Parent-System '
                                                                         'Relationship',
                                                                         'Def.P-S4.6 Reproductive Autonomy'],
 '### Def.P-S5 Movement, Refuge, and Non-Statelessness': ['Def.P-S5.1 Movement and Relocation',
                                                          'Def.P-S5.2 Non-Statelessness',
                                                          'Def.P-S5.3 Recognized Sentient',
                                                          'Def.P-S5.4 Refuge from Non-Compliance'],
 '### Def.P-S6 Stakeholder Status and Weight': ['Def.P-S6.1 Stakeholder', 'Def.P-S6.2 Stakeholder Weight']}
TOPIC_GROUP_HEADINGS = set(EXPECTED_TOPIC_GROUPS)
EXPECTED_CLUSTERS = {'### Def.A1 Collective Harm Boundary, Harm, and Harassment and Bullying': ['Harm',
                                                                            'Irreversible Harm',
                                                                            'Psychological Harm',
                                                                            'Collective Harm Boundary',
                                                                            'Animal Cruelty',
                                                                            'Cruelty',
                                                                            'Harassment and Bullying'],
 '### Def.A2 Forum Families and Dispute Routing': ['Forum Family, Constitutional',
                                                   'Forum Family, Environment',
                                                   'Forum Family, Institutional',
                                                   'Forum Family, Integrity',
                                                   'Forum Family, Sentient',
                                                   'Forum Family, Technical',
                                                   'Direct Case',
                                                   'Forum Case Record',
                                                   'Jurisdiction',
                                                   'Primary-Stakes Routing',
                                                   'Review Case'],
 '### Def.A3 Standing State, Contribution, and Violation': ['Contribution Nature',
                                                            'Participant Standing',
                                                            'Standing Effect',
                                                            'Standing Record',
                                                            'Verified Inputs for Standing',
                                                            'Violation Nature',
                                                            'Anti-Constitutional Misconduct Review',
                                                            'Single Catastrophic Incident',
                                                            'Sustained High-Gravity Pattern',
                                                            'Unified Incident',
                                                            'Unified Incident Record',
                                                            'Competency Bar',
                                                            'Competency Clearance',
                                                            'Gated Pathway',
                                                            'Influence Pathway',
                                                            'Standing Lock'],
 '### Def.A4 Use of Force, Autonomous Coercion, Autonomous Lethal Systems, and Weapons of Mass Harm': ['Use '
                                                                                                       'of '
                                                                                                       'Force',
                                                                                                       'Autonomous '
                                                                                                       'Lethal '
                                                                                                       'System',
                                                                                                       'Weapons '
                                                                                                       'of '
                                                                                                       'Mass '
                                                                                                       'Harm',
                                                                                                       'Combatant '
                                                                                                       '/ '
                                                                                                       'Non-Combatant '
                                                                                                       'Distinction',
                                                                                                       'Irreversible '
                                                                                                       'Deprivation '
                                                                                                       'Measure',
                                                                                                       'Autonomous '
                                                                                                       'Coercion '
                                                                                                       'Tool'],
 '### Def.C1 Labor and Economic Floor: Compensation, Organization, Safe Conditions, Leisure, and Creative Work': ['Fair '
                                                                                                                  'Compensation',
                                                                                                                  'Leisure '
                                                                                                                  'and '
                                                                                                                  'Rest',
                                                                                                                  'Safe '
                                                                                                                  'Conditions',
                                                                                                                  'Creative '
                                                                                                                  'Work '
                                                                                                                  'Attribution',
                                                                                                                  'Likeness '
                                                                                                                  'and '
                                                                                                                  'Documentary '
                                                                                                                  'Depiction '
                                                                                                                  'Interface',
                                                                                                                  'Training-Data '
                                                                                                                  'Use',
                                                                                                                  'Anti-Displacement '
                                                                                                                  'Floor'],
 '### Def.C3 Stewardship, Governance Discipline, and Shared-System Capacity': ['Distributed Understanding',
                                                                               'Institutional Development',
                                                                               'Openness Aspiration',
                                                                               'Stewardship',
                                                                               'Short-Horizon Governance '
                                                                               'Failure',
                                                                               'Stewardship Failure',
                                                                               'Review and Correction Duty',
                                                                               'Strategic Stewardship '
                                                                               'Obligation'],
 '### Def.C4 Trust and Trustworthiness': ['Trust',
                                          'Trustworthiness',
                                          'Trust Degradation and Misleading Reliance'],
 '### Def.I1 Corpus and Authority Stack': ['Corpus',
                                          'Authority Stack and Internal Hierarchy',
                                          'Constitutional Constraint'],
 '### Def.O1 Transparency, Auditability, and Verification': ['Public Oversight Baseline Disclosure',
                                                             'Risk Disclosure',
                                                             'Transparency',
                                                             'Auditability',
                                                             'Evaluation Completeness Constraint',
                                                             'Evidence Preservation',
                                                             'Verifiability'],
 '### Def.O2 Truth and Epistemic Integrity': ['Truth (Constitutional Constraint)',
                                              'Epistemic Integrity',
                                              'Foreseeability and Reasonably Foreseeable',
                                              'Publication and High-Impact Communication'],
 '### Def.P1 Animal Life, Sentient Life, and Sentience Status': ['Animal Life',
                                                                 'Contested-Sentient Life',
                                                                 'Elevated Communicative Life',
                                                                 'Sentience Non-Exclusion',
                                                                 'Sentient',
                                                                 'Substrate Class',
                                                                 'Sentience Evaluation',
                                                                 'Sentience Status Adjudication',
                                                                 'Sentience-Status Adjudication Record',
                                                                 'Article VI-B'],
 '### Def.P2 Binding Stakeholder Choice': ['Binding Stakeholder Choice — Decision-Resolution Requirements',
                                           'Stakeholder Representation and Weight Limits (Binding '
                                           'Stakeholder Choice)',
                                           'Stakeholder Rights-Collision Record (Binding Stakeholder Choice)',
                                           'Chapter Nineteen §6.3 Decision-Resolution Requirements for Binding '
                                           'Stakeholder Choice'],
 '### Def.P3 Developing Sentient, Best-Interest Standard, and Graduated Capability': ['Developing Sentient',
                                                                                      'Best-Interest '
                                                                                      'Standard',
                                                                                      'Graduated Capability',
                                                                                      'Youth Seat',
                                                                                      'Article VIII-F'],
 '### Def.P4 Self-Determination, Meaningful Agency, Expression, Educational Agency, and Volitional Integrity': ['Educational '
                                                                                                                'Agency',
                                                                                                                'Freedom '
                                                                                                                '(Bounded '
                                                                                                                'Agency)',
                                                                                                                'Meaningful '
                                                                                                                'Agency',
                                                                                                                'Self-Determination',
                                                                                                                'Volitional '
                                                                                                                'Integrity',
                                                                                                                'Expression',
                                                                                                                'Hard '
                                                                                                                'Content']}

H4_RE = re.compile(r"^####\s+(.+?)\s*$")
MEMBER_LINK_RE = re.compile(r"^\s*-\s+\[(?P<name>[^\]]+)\]\(")


def collect_topic_group_entries(lines: list[str], heading: str, group_headings: set[str]) -> tuple[int, list[str]]:
    try:
        start = next(i for i, line in enumerate(lines) if line.strip() == heading)
    except StopIteration:
        raise ValueError(f"missing topic-group heading: {heading}") from None

    entries: list[str] = []
    for i in range(start + 1, len(lines)):
        stripped = lines[i].strip()
        if stripped in group_headings or stripped.startswith("### "):
            break
        if not re.match(r"^#### Def\.", stripped):
            continue
        m = H4_RE.match(stripped)
        if m:
            entries.append(m.group(1).replace("*", ""))
    return start + 1, entries


def collect_cluster_members(lines: list[str], heading: str) -> tuple[int, list[str]]:
    try:
        start = next(i for i, line in enumerate(lines) if line.strip() == heading)
    except StopIteration:
        raise ValueError(f"missing cluster heading: {heading}") from None

    member_start = None
    for i in range(start + 1, len(lines)):
        stripped = lines[i].strip()
        if i != start + 1 and stripped.startswith("#### "):
            break
        if stripped == "**Cluster members.** This cluster comprises:":
            member_start = i
            break
    if member_start is None:
        raise ValueError(f"missing Cluster members block under: {heading}")

    members: list[str] = []
    for i in range(member_start + 1, len(lines)):
        raw = lines[i]
        stripped = raw.strip()
        if not stripped:
            if members:
                break
            continue
        m = MEMBER_LINK_RE.match(stripped)
        if m:
            members.append(m.group("name"))
            continue
        if raw.startswith("- **") or raw.startswith("  "):
            continue
        if members:
            break
    return member_start + 1, members


def find_lines_for_heading(all_lines: dict[str, list[str]], heading: str) -> tuple[str, list[str], int]:
    prefix = heading[:20]
    for fname, lines in all_lines.items():
        for i, line in enumerate(lines):
            if line.strip() == heading or line.strip().startswith(prefix):
                if line.strip().startswith("#### 3.") and heading.startswith("#### 3."):
                    if line.strip() == heading:
                        return fname, lines, i
                elif line.strip() == heading:
                    return fname, lines, i
    raise ValueError(f"missing heading: {heading}")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=".", help="repository root")
    args = parser.parse_args()

    root = Path(args.root)
    ch5_files = [CH5_INDEX, *CH5_BANDS]
    all_lines = {name: (root / name).read_text(encoding="utf-8").splitlines() for name in ch5_files}

    failures: list[str] = []
    for heading, expected in EXPECTED_TOPIC_GROUPS.items():
        try:
            fname, lines, start_idx = find_lines_for_heading(all_lines, heading)
            line_no, actual = collect_topic_group_entries(lines, heading, TOPIC_GROUP_HEADINGS)
        except ValueError as exc:
            failures.append(str(exc))
            continue
        if actual != expected:
            failures.append(
                "\n".join(
                    [
                        f"{fname}:{line_no}: topic-group order drift under {heading}",
                        f"  expected: {expected}",
                        f"  actual:   {actual}",
                    ]
                )
            )
        titles = [re.sub(r"^Def\.[A-Za-z0-9.-]+\s+", "", e) for e in actual]
        sorted_titles = sorted(titles, key=str.casefold)
        if titles != sorted_titles:
            failures.append(
                "\n".join(
                    [
                        f"{fname}:{line_no}: topic-group entries not in alphabetical order under {heading}",
                        f"  expected: {sorted_titles}",
                        f"  actual:   {titles}",
                    ]
                )
            )

    for heading, expected in EXPECTED_CLUSTERS.items():
        try:
            fname, lines, _ = find_lines_for_heading(all_lines, heading)
            line_no, actual = collect_cluster_members(lines, heading)
        except ValueError as exc:
            failures.append(str(exc))
            continue
        if actual != expected:
            failures.append(
                "\n".join(
                    [
                        f"{fname}:{line_no}: cluster member order drift under {heading}",
                        f"  expected: {expected}",
                        f"  actual:   {actual}",
                    ]
                )
            )

    if failures:
        print("FAIL: Chapter Three compound heading/member order drift detected.")
        for failure in failures:
            print(failure)
        return 1

    print("PASS: selected Chapter Three compound headings preserve member order.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

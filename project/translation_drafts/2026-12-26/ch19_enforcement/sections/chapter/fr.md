<!-- locale: fr -->
<!-- source-file-sha256: f01085193e361d5624cd392d6560d6282795cee2116d9dce1195eef12acc3a4f -->
<!-- canonical-section-sha256: 690c8f9249fd5430cff8c282cd9ff3e61ee8f47e55725160121a81b9f8605cc6 -->
<!-- source-title: CHAPTER NINETEEN: ENFORCEMENT -->
<!-- source-anchor: #chapter-nineteen-enforcement -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="chapter-nineteen-enforcement"></a>
# CHAPITRE DIX-NEUF : EXÉCUTION
<details>
<summary><strong><span style="color: #2563eb;">Place dans le corpus (non opératoire) : structure du fichier et règles de lecture</span></strong></summary>

> Ce fichier fait **partie de la Constitution des sentients** et n’est **contraignant qu’avec** le reste du noyau, lu comme un seul texte. Il contient le **Chapitre Dix-neuf** (*Exécution*) : comment sont exécutés les [ordres contraignants](definitions/accountability_and_redress.md#defa-s14-binding-order) issus du processus de détermination du statut, des forums et de la certification, par qui et comment leur contournement ou leur retard est empêché. Il suit [Chapitre Seize Normes, orientation et affaires des forums](core_16.000_forum.md#chapter-sixteen-standards-routing-and-forum-cases) et [Chapitre Dix-sept Familles de forums, escalade, résolution en temps utile et soutien](core_17.000_forum_families_escalation_timeliness_support.md#chapter-seventeen-forum-families-escalation-timely-resolution-and-support), qui disent qui décide. Il précède [Sous-noyau 19-A — Exécution spéciale](subcore_19.010_special_enforcement.md#subcore-19-a-special-enforcement), qui ajoute des règles spéciales, et [Chapitre Vingt Gouvernance](core_20.000_governance.md#chapter-twenty-constitutional-contract-legitimacy-authorization-and-stewardship), qui régit l’autorité exécutant les ordres. La numérotation et les renvois correspondent au registre dans `tools/architecture/chapter_numbers.json`.
>
> - **Responsabilité constitutionnelle :** comment un ordre devient réel : qui l’exécute, quand et ce qui empêche son contournement, son retard ou son abandon silencieux.
> - **Règle contre le déplacement :** ce chapitre ne répète pas comment les ordres sont décidés ni qui tranche les différends. Les chapitres qui les produisent gardent leurs règles, et le [§1](#1-purpose-role-and-scope) précise ce que couvre ce chapitre et ce qu’il laisse de côté.

</details>

<details>
<summary><strong><span style="color: #2563eb;">Traçabilité</span></strong></summary>

- En amont :
  - **Statut et conséquences :**
    - [Sous-noyau 10-F — Intégration du statut — Question 3 : Que s’ensuit-il](subcore_10.060_standing_integration.md#subcore-10-f-standing-integration--question-3-what-follows) (*l’ordre de décision qui établit les suites*) ;
    - [Chapitre Douze §4](core_12.000_violation_consequences.md#4-lock-design-and-enforcement) (12.000 §4) (*conception et exécution des verrous*) ;
    - [Chapitre Treize](core_13.000_final_effect_restoration_enforcement.md#chapter-thirteen-final-standing-effect-restoration-and-enforcement) (13.000) (*l’effet définitif sur le statut et §5 réalisme de l’exécution et systèmes de réparation*).
  - **Faute et forums :**
    - [Sous-noyau 14-A §6](subcore_14.010_misconduct_pattern_applications.md#6-shielding-misconduct-and-failing-to-enforce) (*protection des fautes et défaut d’exécution*) ;
    - [Chapitre Seize](core_16.000_forum.md#chapter-sixteen-standards-routing-and-forum-cases) (16.000) (*forums et compétence*).
- Ce fichier couvre le but et sa raison (§§1–2), les ordres et leur exécution (§§3–4), les délais et le contournement (§§5–6), les limites de l’exécution (§7) et le renvoi à l’exécution spéciale (§8).
- En aval :
  - **Sous-noyaux d’exécution :**
    - [Sous-noyau 19-A — Exécution spéciale](subcore_19.010_special_enforcement.md#subcore-19-a-special-enforcement) (S19-A) ;
    - [Sous-noyau 19-B — Procédure d’exécution spéciale](subcore_19.020_special_enforcement_procedure.md#subcore-19-b-special-enforcement-procedure) (S19-B) ;
    - [Sous-noyau 19-C — Violence domestique et contrôle coercitif](subcore_19.030_domestic_violence_and_coercive_control.md#subcore-19-c-domestic-violence-and-coercive-control) ;
    - [Sous-noyau 19-D — Garanties pour les personnes exposées à la violence et les survivants](subcore_19.040_violence_risk_and_survivor_safeguards.md#subcore-19-d-safeguards-for-those-at-risk-of-violence-and-survivors).
- **Garanties communes :** [Sous-noyau 19-E — Participation tenant compte du traumatisme, contact sûr et protection des données](subcore_19.050_trauma_informed_participation_safe_contact_and_data_protection.md#subcore-19-e-trauma-informed-participation-safe-contact-and-data-protection).
- **Pouvoirs exceptionnels :** [Sous-noyau 19-F — Surveillance des pouvoirs exceptionnels](subcore_19.060_exceptional_powers_oversight.md#subcore-19-f-exceptional-powers-oversight) et [Sous-noyau 19-G — Défense](subcore_19.070_defense.md#subcore-19-g-defense).
- **Anticontournement :** [Chapitre Vingt et un §5](core_21.000_non_regression.md#5-anti-evasion-clause) (21.000 §5) (*la clause anticontournement, que ce chapitre ne doit pas restreindre*).
- À lire avec :
  - **Séparation et socles des droits :**
    - [Chapitre Six](core_06.000_functional_independence_separation_of_duties.md#chapter-six-functional-independence-and-separation-of-duties) (6.000) (*la séparation entre ceux qui jugent et ceux qui exécutent*) ;
    - [Chapitre Quatre §2.1](core_04.000_rights_part_a.md#21-practical-enforcement) (4.000 §2.1) (*mise en œuvre pratique du socle des droits*) ;
    - [Article XVII-B : Droit au redressement et à la réparation](core_04.030_rights_part_d.md#article-xvii-b-right-to-redress-and-remedy).
  - **Offices publics et normes d’évaluation :**
    - [Sous-noyau 7-L — Office public de réparation et de restauration](subcore_07.120_public_remedy_and_restoration_office.md#subcore-7-l-public-remedy-and-restoration-office) (*administration des réparations après ordre et renvoi des défauts à l’exécution*) ;
    - [Sous-noyau 3-C §3](subcore_03.030_burden_traceability_verification.md#3-exclusive-enforcement-and-burden-allocation) (*autre sens d’“exécution” : voie exclusive des normes d’évaluation des sous-noyaux 3-A à 3-C, et non exécution des ordres contraignants*).
</details>

<br>

Le chapitre Dix-neuf est responsable, dans la Constitution, de **la manière dont les [ordres contraignants](definitions/accountability_and_redress.md#defa-s14-binding-order) sont exécutés** : qui peut le faire, dans quel délai et quelles garanties empêchent leur contournement ou retard.

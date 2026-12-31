<!-- locale: fr -->
<!-- source-file-sha256: 0b3511e87c1aa5a723aacc579ba1a6c2ef7c8467363037583b00f1e3e12891f2 -->
<!-- canonical-section-sha256: e1374028362b61473e4051301f2ddc7ab58503efd5a4528ac544d4e0ae85be8f -->
<!-- source-title: CHAPTER EIGHTEEN: ENFORCEMENT -->
<!-- source-anchor: #chapter-eighteen-enforcement -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="chapter-nineteen-enforcement"></a>
# CHAPITRE DIX-HUIT : EXÉCUTION
<details>
<summary><strong><span style="color: #2563eb;">Place dans le corpus (non opératoire) : structure du fichier et règles de lecture</span></strong></summary>

> Ce fichier fait **partie de la Constitution des sentients** et n’est **contraignant qu’avec** le reste du noyau, lu comme un seul texte. Il contient le **Chapitre Dix-Huit** (*Exécution*) : comment sont exécutés les [ordres contraignants](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s14-binding-order) issus du processus de détermination du statut, des forums et de la certification, par qui et comment leur contournement ou leur retard est empêché. Il suit [Chapitre Quinze Normes, orientation et affaires des forums](core_15.000_forum.md#chapter-fifteen-standards-routing-and-forum-cases) et [Chapitre Seize Familles de forums, escalade, résolution en temps utile et soutien](core_15.000_forum_families_escalation_timeliness_support.md#chapter-sixteen-forum-families-escalation-timely-resolution-and-support), qui disent qui décide. Il précède [Sous-noyau 18-A — Exécution spéciale](subcore_18.010_special_enforcement.md#subcore-18-a-special-enforcement), qui ajoute des règles spéciales, et [Chapitre Dix-Neuf Gouvernance](core_18.000_governance.md#chapter-nineteen-constitutional-contract-legitimacy-authorization-and-stewardship), qui régit l’autorité exécutant les ordres. La numérotation et les renvois correspondent au registre dans `tools/architecture/chapter_numbers.json`.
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
    - [Chapitre Quinze](core_15.000_forum.md#chapter-fifteen-standards-routing-and-forum-cases) (15.000) (*forums et compétence*).
- Ce fichier couvre le but et sa raison (§§1–2), les ordres et leur exécution (§§3–4), les délais et le contournement (§§5–6), les limites de l’exécution (§7) et le renvoi à l’exécution spéciale (§8).
- En aval :
  - **Sous-noyaux d’exécution :**
    - [Sous-noyau 18-A — Exécution spéciale](subcore_18.010_special_enforcement.md#subcore-18-a-special-enforcement) (S17-A) ;
    - [Sous-noyau 18-B — Procédure d’exécution spéciale](subcore_18.020_special_enforcement_procedure.md#subcore-18-b-special-enforcement-procedure) (S17-B) ;
    - [Sous-noyau 18-C — Violence domestique et contrôle coercitif](subcore_18.030_domestic_violence_and_coercive_control.md#subcore-18-c-domestic-violence-and-coercive-control) ;
    - [Sous-noyau 18-D — Garanties pour les personnes exposées à la violence et les survivants](subcore_18.040_violence_risk_and_survivor_safeguards.md#subcore-18-d-safeguards-for-those-at-risk-of-violence-and-survivors).
- **Garanties communes :** [Sous-noyau 18-E — Participation tenant compte du traumatisme, contact sûr et protection des données](subcore_18.050_trauma_informed_participation_safe_contact_and_data_protection.md#subcore-18-e-trauma-informed-participation-safe-contact-and-data-protection).
- **Pouvoirs exceptionnels :** [Sous-noyau 18-F — Surveillance des pouvoirs exceptionnels](subcore_18.060_exceptional_powers_oversight.md#subcore-18-f-exceptional-powers-oversight) et [Sous-noyau 18-G — Défense](subcore_18.070_defense.md#subcore-18-g-defense).
- **Anticontournement :** [Chapitre Vingt §5](core_19.000_non_regression.md#5-anti-evasion-clause) (20.000 §5) (*la clause anticontournement, que ce chapitre ne doit pas restreindre*).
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

Le chapitre Dix-Huit est responsable, dans la Constitution, de **la manière dont les [ordres contraignants](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s14-binding-order) sont exécutés** : qui peut le faire, dans quel délai et quelles garanties empêchent leur contournement ou retard.

# Def.O1.2 - fr

<!-- AI-assisted draft, unreviewed. Source: definitions/transparency_and_audit.md, definition SHA-256 05f61695ae5424c2fe77fe46b8f23edaf15e06cb656ba546eda48efef2ee2dec. -->

<a id="evaluation-completeness-constraint"></a>

#### Def.O1.2 Contrainte de complétude de l’évaluation

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Lire avec: [Transparence, auditabilité et vérification](../../../../definitions/transparency_and_audit.md#defo1-transparency-auditability-and-verification).
- Sources en aval: Famille de mesure Supervision.
  - **Systèmes:** [Subcore 8-B §4 Whole-System Certification Evaluation](../../../../subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) — [Subcore 8-B §6 Rights-Floor and Domain Evaluations](../../../../subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations); [Subcore 8-F §3.1 Minimum Record Contents](../../../../subcore_08.060_system_alignment_certification_records_recertification.md#31-minimum-record-contents); [CS-4.345 — System lifecycle](../../../../corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle).
  - **Institutions:** [Subcore 9-B §4 Whole-Institution Certification Evaluation](../../../../subcore_09.020_institutional_alignment_certification_evaluation.md#4-whole-institution-certification-evaluation) — [Subcore 9-B §6 Rights-Floor and Domain Evaluations](../../../../subcore_09.020_institutional_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations); [Subcore 9-F §3.1 Minimum Record Contents](../../../../subcore_09.060_institutional_alignment_certification_records_recertification.md#31-minimum-record-contents).
- Lire avec:
  - **Mesurer et évaluer:** [Auditabilité](../../../../definitions/transparency_and_audit.md#defo11-auditability), [System Alignment Certification](../../../../definitions/system_certification.md#defc-s81-system-alignment-certification), [Institutional Alignment Certification](../../../../definitions/institutional_certification.md#defc-i21-institutional-alignment-certification).
  - **Dans la portée:** [System Charter](../../../../definitions/systems_institutions_charters.md#defc-s911-system-charter), [Institutional Charter](../../../../definitions/systems_institutions_charters.md#defc-s96-institutional-charter), [System Boundaries](../../../../definitions/systems_institutions_charters.md#defc-s99-system-boundaries), [System Boundary Integrity](../../../../definitions/systems_institutions_charters.md#defc-s910-system-boundary-integrity).
  - **Demandez aussi:** [Détermination de matérialité](../../../../definitions/materiality_and_scrutiny.md#defo-s16-materiality), [Conditions adversaires, mises à l’échelle et exploitées](../../../../definitions/materiality_and_scrutiny.md#defo-i3-adversarial-scaled-and-exploited-conditions), [System Creation](../../../../definitions/collective_choice_and_association.md#defp-s25-system-creation), [Business Creation](../../../../definitions/collective_choice_and_association.md#defp-s22-business-creation).

</details>

<br>

*Ne revendiquez pas la conformité sur la foi d’une démonstration limitée. L’évaluation doit couvrir les voies pertinentes de défaillance, de mésusage, d’interaction et d’adversité. Une charte indique la portée prévue, la certification vérifie l’évaluation des voies difficiles.*

- **Définition**
  - **Dans la portée:**
    - **Couvre:** Une contrainte exige que l’évaluation et l’assurance couvrent les voies de dommage matériellement plausibles avant d’étayer une affirmation de conformité, dont défaillance, mésusage, interaction et voies adversariales.
    - **Règle:**
      - **Devoir continu:** La contrainte s’applique chaque fois que des opérateurs, institutions, responsables ou examinateurs affirment conformité constitutionnelle, préparation ou confiance sûre sur la base de l’évaluation, y compris hors des cycles de certification.
      - **Règle:** Lorsqu’une charte de système ou institutionnelle existe pour un système, une institution, une entreprise ou une forme comparable, tester son but et ses limites contre les frontières observées et les voies plausibles de dommage dans la portée et à sa limite. Le texte de la charte ne réduit pas les voies à évaluer. ([System Charter](../../../../definitions/systems_institutions_charters.md#defc-s911-system-charter); [Institutional Charter](../../../../definitions/systems_institutions_charters.md#defc-s96-institutional-charter); [System Boundaries](../../../../definitions/systems_institutions_charters.md#defc-s99-system-boundaries))
      - **Vérification en certification:**
        - **Systèmes:** Pour les systèmes, [System Alignment Certification](../../../../definitions/system_certification.md#defc-s81-system-alignment-certification) vérifie la contrainte avec constats dans [System Certification Record](../../../../definitions/system_certification.md#defc-s82-system-certification-record), couvrant [Subcore 8-B §4 Whole-System Certification Evaluation](../../../../subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) à [Subcore 8-B §6 Rights-Floor and Domain Evaluations](../../../../subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations), la comparaison à la frontière fonctionnelle selon [Subcore 8-B §4.2 Systemic Scope and Risk Factors](../../../../subcore_08.020_system_alignment_certification_evaluation.md#42-systemic-scope-and-risk-factors) et les tests et régressions adaptés à la classe selon [CS-4.345 §10 Recertification, Regression Testing, and Certification Defects](../../../../corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-10-recertification-regression-testing-and-certification-defects).
        - **Institutions:** Pour les institutions, [Institutional Alignment Certification](../../../../definitions/institutional_certification.md#defc-i21-institutional-alignment-certification) couvre [Subcore 9-B §4 Whole-Institution Certification Evaluation](../../../../subcore_09.020_institutional_alignment_certification_evaluation.md#4-whole-institution-certification-evaluation) à [Subcore 9-B §6 Rights-Floor and Domain Evaluations](../../../../subcore_09.020_institutional_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations), avec constats dans [Institutional Certification Record](../../../../definitions/institutional_certification.md#defc-i22-institutional-certification-record).
  - **Hors portée:**
    - le seul texte de [System Charter](../../../../definitions/systems_institutions_charters.md#defc-s911-system-charter) ou [Institutional Charter](../../../../definitions/systems_institutions_charters.md#defc-s96-institutional-charter), qui indique la portée prévue et ne constitue pas une couverture d’évaluation ;
    - la mécanique de [System Alignment Certification](../../../../definitions/system_certification.md#defc-s81-system-alignment-certification) ou [Institutional Alignment Certification](../../../../definitions/institutional_certification.md#defc-i21-institutional-alignment-certification) : la certification peut vérifier la contrainte sans être son seul contexte ; ou
    - les tests ordinaires d’unité ou de fonction non présentés comme évaluation constitutionnelle complète.
<a id="evaluation-completeness-constraint-a"></a>
- **Mesurer et évaluer**
  - **Mesure primaire:** [Famille de mesure Supervision](../../../../definitions/apex_oversight_leg.md#measuring-oversight-preamble-measurement-family) — *Les êtres sentients peuvent-ils voir, vérifier et s’appuyer sur ce que les systèmes représentent ?*
    - **Utiliser ici pour demander:** Utilisez la famille de surveillance pour vérifier si les voies plausibles de défaillance, mésusage, interaction et adversité sont couvertes au-delà des démonstrations choisies.

    **Évaluation primaire:** Montrez une couverture suffisante proportionnée à l’impact, à [Dependency](../../../../definitions/efficiency_capacity_dependency.md#defc-s32-dependency) et au [Risk](../../../../definitions/safety_resilience_emergency.md#defc-s65-risk), incluant défaillance, mésusage, interaction et [Conditions adversaires, mises à l’échelle et exploitées](../../../../definitions/materiality_and_scrutiny.md#defo-i3-adversarial-scaled-and-exploited-conditions) lorsque matériels.

    Demandez aussi:
    - Vérifiez si la portée de [System Charter](../../../../definitions/systems_institutions_charters.md#defc-s911-system-charter) ou [Institutional Charter](../../../../definitions/systems_institutions_charters.md#defc-s96-institutional-charter) a été testée contre les frontières observées, sans prendre la charte pour une liste exhaustive.
    - Lorsque [System Alignment Certification](../../../../definitions/system_certification.md#defc-s81-system-alignment-certification) a lieu, vérifiez si l’évaluation du système entier et les constats reflètent cette couverture selon [Subcore 8-B §4 Whole-System Certification Evaluation](../../../../subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation), [Subcore 8-B §5 Evaluations Where Implicated](../../../../subcore_08.020_system_alignment_certification_evaluation.md#5-evaluations-where-implicated) et [Subcore 8-B §6 Rights-Floor and Domain Evaluations](../../../../subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations).
    - Lorsque [Institutional Alignment Certification](../../../../definitions/institutional_certification.md#defc-i21-institutional-alignment-certification) a lieu, vérifiez si l’évaluation de l’institution entière et les constats reflètent cette couverture selon [Subcore 9-B §4 Whole-Institution Certification Evaluation](../../../../subcore_09.020_institutional_alignment_certification_evaluation.md#4-whole-institution-certification-evaluation), [Subcore 9-B §5 Evaluations Where Implicated](../../../../subcore_09.020_institutional_alignment_certification_evaluation.md#5-evaluations-where-implicated) et [Subcore 9-B §6 Rights-Floor and Domain Evaluations](../../../../subcore_09.020_institutional_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations).
<a id="evaluation-completeness-constraint-c"></a>
- **Ce qui doit tenir**
  - **Échec primaire:**
    - utiliser des démonstrations choisies ou des tests marketing comme évaluation complète en omettant des voies plausibles ;
    - une évaluation incomplète ou sélective qui compromet [Détermination de matérialité](../../../../definitions/materiality_and_scrutiny.md#defo-s16-materiality), [Auditabilité](../../../../definitions/transparency_and_audit.md#defo11-auditability) ou [System Boundary Integrity](../../../../definitions/systems_institutions_charters.md#defc-s910-system-boundary-integrity) ; ou
    - considérer [System Alignment Certification](../../../../definitions/system_certification.md#defc-s81-system-alignment-certification) ou [Institutional Alignment Certification](../../../../definitions/institutional_certification.md#defc-i21-institutional-alignment-certification) comme seul contexte d’application.
  - **Échec secondaire:** présenter le texte d’une charte, un mandat institutionnel, un but commercial ou une démonstration étroite comme évaluation complète si défaillance, mésusage, interaction ou adversité restent sans évaluation.

---

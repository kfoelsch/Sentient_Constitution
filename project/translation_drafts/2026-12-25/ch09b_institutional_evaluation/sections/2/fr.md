<!-- locale: fr -->
<!-- source-file-sha256: 6cb8f8dddc6ac7e990564b14b443487af3d736dd69a61c1f05da45344415d567 -->
<!-- canonical-section-sha256: 529111712a0d4f2a17102e13468d5b4f411f91459ba86d977ca87571399945aa -->
<!-- source-title: 2. Why Institutional Alignment Certification Exists -->
<!-- source-anchor: #2-why-institutional-alignment-certification-exists -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="2-why-institutional-alignment-certification-exists"></a>

### 2. Pourquoi la certification de l’alignement institutionnel existe

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- En amont [Sous-noyau 8-B §2 Pourquoi la certification de l’alignement des systèmes existe](subcore_08.020_system_alignment_certification_evaluation.md#2-why-system-alignment-certification-exists); [Chapitre cinq §3 Quand les chartes des systèmes et institutions sont requises](core_05.000_charters.md#3-when-system-and-institutional-charters-are-required).
- À lire avec **Article XIII-B** (*Formation institutionnelle et création d’entreprise*); [Sous-noyau 9-D §4.1 Mise en fonctionnement d’une institution](subcore_09.040_institutional_alignment_certification_forum_process_outcomes.md#41-go-live-for-an-institution).

</details>

<br>

La certification de l’alignement institutionnel et la certification de l’alignement des systèmes sont deux certifications liées par un lien. Leur relation relève de la **composition par lien**, et non de l’inclusion. Dans la figure, une flèche part d’un Registre de certification de système vers chaque Registre de certification institutionnelle qui le cite. Un système qui ne relève d’aucune institution n’a pas de flèche et n’en a pas besoin ; une institution qui n’exploite aucun système n’a qu’un Registre de certification institutionnelle.

```mermaid
%%{init: {"flowchart": {"rankSpacing": 50, "nodeSpacing": 40, "padding": 12}}}%%
flowchart TB
    S1["Sous-noyau 8-B (hors de ce fichier)<br/>Registre de certification du système<br/>Système 1<br/><br/>Appartient au système, cité par lien, jamais copié"]
    S2["Sous-noyau 8-B (hors de ce fichier)<br/>Registre de certification du système<br/>Système 2<br/><br/>Appartient au système, cité par lien, jamais copié"]
    I1["Sous-noyau 9-F §3<br/>&nbsp;&nbsp;Registre de certification institutionnelle&nbsp;&nbsp;<br/>Institution A<br/><br/>Cite les systèmes 1 et 2 par lien et version, et ajoute seulement ce dont l’institution répond"]
    I2["Sous-noyau 9-F §3<br/>&nbsp;&nbsp;Registre de certification institutionnelle&nbsp;&nbsp;<br/>Institution B<br/><br/>Cite le système 2 par le même lien, sans le copier ni statuer à nouveau"]
    S1 -.-> I1
    S2 -.-> I1
    S2 -.-> I2
    style S1 fill:#1e293b,stroke:#16a34a,color:#ffffff
    style S2 fill:#1e293b,stroke:#16a34a,color:#ffffff
    style I1 fill:#1e293b,stroke:#2563eb,color:#ffffff
    style I2 fill:#1e293b,stroke:#2563eb,color:#ffffff
```

La composition par lien fonctionne dans les deux sens, en commençant par celui de l’institution.

Du côté de l’institution :

- **Le dossier de certification institutionnelle cite le dossier du système sans le refaire :** il cite par lien le dossier de certification du système et en indique la version. Le présent chapitre ne répète jamais une évaluation de système, ne statue pas à nouveau sur sa classe et ne modifie jamais son résultat, son statut ou ses conditions de certification.
- **La certification de l’institution ne peut pas lever le statut non certifié d’un système :** un système non certifié le reste, quel que soit le statut de l’institution. Un système certifié n’est pas protégé contre une conclusion concernant l’institution.
- **Les faits institutionnels ne sont constatés qu’une fois :** lorsque [Sous-noyau 8-B §4.1 Governance, Incentive, and Contestability Discipline](subcore_08.020_system_alignment_certification_evaluation.md#41-governance-incentive-and-contestability-discipline) examine la gouvernance et les incitations de l’exploitant, un dossier de certification institutionnelle en vigueur pour cet exploitant peut fournir ces faits par lien. Les forums du système décident tout de même si ces faits sont suffisants pour celui-ci. Ils ne peuvent tirer une conclusion différente sur le même fait institutionnel sans en expliquer la raison dans le dossier de certification du système.

Du côté du système :

- **Le registre de certification du système appartient au système :** c’est son propre registre au titre du [Sous-noyau 8-B](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation).
- **Un même Registre de certification de système peut être cité par plusieurs institutions :** selon le [Chapitre cinq §3 Quand les chartes des systèmes et institutions sont requises](core_05.000_charters.md#3-when-system-and-institutional-charters-are-required), plusieurs institutions peuvent exploiter, gérer ou contrôler substantiellement un système. Chacune cite le même Registre de certification de système.
- **Un système n’a pas besoin de relever d’une institution :** un être sentient à lui seul n’est pas une institution ; un système peut donc n’en avoir aucune. Un système sans institution est certifié selon le seul [Sous-noyau 8-B](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation) et n’a besoin d’aucun élément du présent chapitre. Un système relevant d’une institution est certifié de la même façon : ce chapitre ajoute un dossier distinct pour l’institution et ne constitue pas une étape de la certification propre au système.

Fondements

- Préambule
  - [Tétrade constitutionnelle](core_00.000_preamble.md#constitutional-tetrad): les dimensions couvertes par ce fichier:
    - [Participation](definitions/subcore_03.apex_participation_leg.md#participation): les personnes touchées par une institution peuvent soulever des préoccupations lors de son évaluation;
    - [Responsabilité](definitions/subcore_03.apex_accountability_leg.md#accountability): une institution est jugée selon ce qu’elle décide et détient réellement;
    - [Supervision](definitions/subcore_03.apex_oversight_leg.md#oversight): plus la classe est élevée, plus l’examen est indépendant;
  - [Deux finalités constitutionnelles](core_00.000_preamble.md#two-constitutional-aims): les deux finalités auxquelles ce fichier contribue:
    - [Épanouissement](core_00.000_preamble.md#flourishing): la certification est réservée aux institutions dont les décisions servent les êtres sentients concernés;
    - [Continuité](core_00.000_preamble.md#continuity): l’évaluation repère les faiblesses avant qu’elles ne menacent les systèmes partagés;
- Principes du chapitre deux
  - [§7.2 Assemblée, organisation collective et formation institutionnelle](core_02.000_values_principles.md#72-assembly-collective-organization-and-institutional-formation);
  - [§17.1 Gouvernance comme structure autorisée](core_02.050_governance_incentive_application.md#171-governance-as-authorized-structure);
  - [§19.1.4 Parcours de profondeur des rôles et de responsabilité matérielle](core_02.050_governance_incentive_application.md#1914-role-depth-and-material-responsibility-pathways);
  - [§19.6 Maintenir la responsabilité lors des changements de propriété ou de structure](core_02.050_governance_incentive_application.md#196-keeping-responsibility-when-ownership-or-structure-changes);
- Articles du chapitre quatre
  - [Article XIII-B](core_04.020_rights_part_c.md#article-xiii-b-institutional-formation-and-business-creation) (*Formation institutionnelle et création d’entreprise*);
  - [Article XIII-C](core_04.020_rights_part_c.md#article-xiii-c-recertification-for-new-material-authority) (*Recertification pour une nouvelle autorité matérielle*);
  - [Article XV-A](core_04.020_rights_part_c.md#article-xv-a-non-capture-structure) (*Structure anti-captation*);
  - [Article XVIII](core_04.030_rights_part_d.md#article-xviii-audit-transparency-and-independent-verification) (*Audit, transparence et vérification indépendante*).


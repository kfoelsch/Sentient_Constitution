> Unreviewed migration preview. [English source](../../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md)

# Materiality And Scrutiny


<a id="adversarial-scaled-and-exploited-conditions"></a>
<a id="conditions-adversaires-mises-à-léchelle-et-exploitées"></a>

### Def.O-I3 Conditions adversaires, mises à l’échelle et exploitées



<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Lire avec : [Risque](../../../core_05.040_band_continuity.md#risk), [Dépendance](../../../core_05.040_band_continuity.md#dependency), and [Capture du système](../../../core_05.040_band_continuity.md#system-capture).

</details>

<br>

*En termes simples : how a system behaves under pressure — when sentients game it, coordinate across accounts, run it at massive scale, or deliberately misuse it.*

- **Ce que c’est**
  - **Dans la portée :** Operating conditions in which systems or actors behave to maximize advantage in ways that can alter [Risque](../../../core_05.040_band_continuity.md#risk), [Dépendance](../../../core_05.040_band_continuity.md#dependency), or [Capture du système](../../../core_05.040_band_continuity.md#system-capture), including:
    - abus de la structure du système ;
    - coordination entre instances ;
    - high-scale deployment — volume, concurrency, or reach at which behavior or effects can differ from small-scale or ideal-lab use;
    - interaction répétée ; et
    - mésusage adaptatif ou intentionnel.
  - **Hors portée :** Ordinary benign use, ideal-lab testing, or one-off misuse anecdotes — those sit outside pressure, scale, cross-instance coordination, or deliberate exploitation.
<a id="adversarial-scaled-and-exploited-conditions-a"></a>
- **Comment mesurer et évaluer**
  - **Mesure primaire :** [Famille de mesure Supervision](subcore_03.apex_oversight_leg.md#oversight-measurement-family) — *Les êtres sentients peuvent-ils voir, vérifier et s’appuyer sur ce que les systèmes représentent ?* Utilisez-la ici pour demander si oversight still works under gaming, scale, coordination, and deliberate misuse — not only under ordinary or ideal-lab conditions.

    **Évaluation primaire :** Include plausible strategies that could reasonably emerge given system incentives, access, and capabilities, read together with [Risque](../../../core_05.040_band_continuity.md#risk) and [Dépendance](../../../core_05.040_band_continuity.md#dependency), covering:
    - mésusage ;
    - coordination ;
    - mise à l’échelle ; et
    - réponse adaptative.
<a id="adversarial-scaled-and-exploited-conditions-c"></a>
- **Ce qui doit tenir**
  - **Défaillance primaire :** Failure to evaluate these conditions where relevant is non-compliant, especially where it understates [Risque](../../../core_05.040_band_continuity.md#risk) or masks [Capture du système](../../../core_05.040_band_continuity.md#system-capture) — including using any of the following as a stand-in for pressure, scale, cross-instance coordination, or deliberate exploitation:
    - usage bénin ordinaire ;
    - tests de laboratoire idéal ; ou
    - anecdotes de mésusage ponctuel.

---


<a id="capability-requirement"></a>
<a id="exigence-de-capacité"></a>

### Def.O-I4 Exigence de capacité

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Composante de groupe : [Matérialité, impact, risque et intégrité des indicateurs substituts](subcore_03.oversight_materiality_and_scrutiny.md#materiality-semi-independent).
- Lire avec : [Impact matériel](subcore_03.oversight_materiality_and_scrutiny.md#impact-matériel), [Transparence](subcore_03.oversight_transparency_and_audit.md#transparence), and [Limites du système](../../../core_05.040_band_continuity.md#system-boundaries).

</details>

<br>

- **Ce que c’est**
  - **Dans la portée :** A mandatory functionality that a [Système](../../../core_03.000_definitions_home.md#accountability-band) possesses sufficient to achieve a specified outcome, independent of implementation mechanism.
  - **Hors portée :** optional features, aspirational roadmap items, or design preferences that are not claimed as a mandatory capability for a specified outcome.
<a id="capability-requirement-a"></a>
- **Comment mesurer et évaluer**
  - **Mesure primaire :** [Famille de mesure Supervision](subcore_03.apex_oversight_leg.md#oversight-measurement-family) — *Les êtres sentients peuvent-ils voir, vérifier et s’appuyer sur ce que les systèmes représentent ?* Utilisez-la ici pour demander si claimed capability is demonstrated in practice — not only declared in design or documentation.

    **Évaluation primaire :** Judge capability by what the system actually does — not by:
    - docs de conception ;
    - plans ; ou
    - comportement visé.
    That proof must be clear enough for [Transparence](subcore_03.oversight_transparency_and_audit.md#transparence) and for outsiders to evaluate [Impact matériel](subcore_03.oversight_materiality_and_scrutiny.md#impact-matériel).
<a id="capability-requirement-c"></a>
- **Ce qui doit tenir**
  - The system must demonstrably achieve the specified outcome in practice within auditable [Limites du système](../../../core_05.040_band_continuity.md#system-boundaries).
  - **Défaillance primaire :** a claimed, documented, or planned capability with no demonstrated achievement of the specified outcome under the conditions in which the system is represented, authorized, or used.

---


<a id="classification-scaled-governance"></a>
<a id="gouvernance-mise-à-léchelle-de-la-classification"></a>

### Def.O-I5 Gouvernance mise à l’échelle de la classification

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- En amont : Principes : [Tétrade constitutionnelle](../core_00_preamble.md#constitutional-tetrad) — [enjeu matériel](../core_00_preamble.md#material-stake) scaling.
- Composante de groupe : [Matérialité, impact, risque et intégrité des indicateurs substituts](subcore_03.oversight_materiality_and_scrutiny.md#materiality-semi-independent).
- Lire avec : [Dépendance](../../../core_05.040_band_continuity.md#dependency), [Impact matériel](subcore_03.oversight_materiality_and_scrutiny.md#impact-matériel), [Risque](../../../core_05.040_band_continuity.md#risk), [Intégrité de la limite du système](../../../core_05.040_band_continuity.md#system-boundary-integrity), and [Supervision](subcore_03.apex_oversight_leg.md#oversight-constitutional).
- En aval : [Chapitre neuf §3 Évaluation de la certification du système complet] (../../core_09.000_system_alignment_certification_evaluation.md#3-whole-system-certification-evaluation) (9.000 §3) jusqu'à [§5 Évaluations des droits d'étage et de domaine] (../../core_09.000_system_alignment_certification_evaluation.md#5-rights-floor-and-domain-evaluations) — obligation d'évaluation du système entier à l'échelle de la classe.

</details>

<br>

*En termes simples : bigger stake means harder oversight — how closely a system is watched and checked must match how much it actually matters, not a convenient low label.*

- **Ce que c’est**
  - **Dans la portée :** How hard [Supervision](subcore_03.apex_oversight_leg.md#oversight-constitutional), verification, and process discipline must be — scaled to [enjeu matériel](../core_00_preamble.md#material-stake), covering:
    - [Impact matériel](subcore_03.oversight_materiality_and_scrutiny.md#impact-matériel);
    - [Dépendance](../../../core_05.040_band_continuity.md#dependency); and
    - [Risque](../../../core_05.040_band_continuity.md#risk).
    The system's class under *[corpus_systems.md](../../../corpus_systems.md)*, CS-3 — Classification et traitement des systèmes, and related rules sets that intensity.
  - **Hors portée :**
    - ordinary uniform process detail among systems that share the same real class under CS-3; or
    - implementation typing and class-assignment mechanics owned by CS-3 —
    ceux-là relèvent de leurs propres foyers; this entry owns stake-scaled intensity, not the typing rules themselves.
<a id="classification-scaled-governance-a"></a>
- **Comment mesurer et évaluer**
  - **Mesure primaire :** [Famille de mesure Supervision](subcore_03.apex_oversight_leg.md#oversight-measurement-family) — *Les êtres sentients peuvent-ils voir, vérifier et s’appuyer sur ce que les systèmes représentent ?* Utilisez-la ici pour demander si oversight depth and verification burden match the system's real stake, impact, dependency, and risk — not a self-assigned low class.

**Évaluation principale :** Utilisez la classe réelle selon les règles d'implémentation, lisez avec [Matérialité](../../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality) et [Intégrité des limites du système](../../../core_05.040_band_continuity.md#system-boundary-integrity). Une classe inférieure auto-attribuée ou informelle ne suffit pas lorsque les pleins effets du système nécessitent une [supervision](subcore_03.apex_oversight_leg.md#oversight-constitutional) ou une gouvernance plus forte. L'examen de l'ensemble du système dans le cadre du [Chapitre neuf §3 Évaluation de la certification du système complet] (../../core_09.000_system_alignment_certification_evaluation.md#3-whole-system-certification-evaluation), [§4 Évaluations si impliquées] (../../core_09.000_system_alignment_certification_evaluation.md#4-evaluations-where-implicated) et [§5 Évaluations des droits d'étage et de domaine] (../../core_09.000_system_alignment_certification_evaluation.md#5-rights-floor-and-domain-evaluations) est évalué par classe :
    - **Class A**, **Class B**, and **Class C** — full depth, mandatory;
    - **Class L** — mandatory, but sized to the impact; and
    - **Class P** — encouraged while the system is validly **Class P**.
<a id="classification-scaled-governance-c"></a>
- **Ce qui doit tenir**
  - **Défaillance primaire :**
    - one-size-fits-all oversight that ignores real stake differences;
    - a class label that understates the system's real stake, impact, dependency, or risk;
    - running or labeling a system below what its full effects warrant; or
    - skipping class-based duties when [Impact matériel](subcore_03.oversight_materiality_and_scrutiny.md#impact-matériel), [Dépendance](../../../core_05.040_band_continuity.md#dependency), or [Risque](../../../core_05.040_band_continuity.md#risk) require stronger governance.

---

<a id="partie-exploitante"></a>

### Def.O-I7 Partie exploitante

<a id="operating-party"></a>

<details>
<summary><strong><span style="color: #2563eb;">Traçabilité</span></strong></summary>

- Cadre constitutionnel : [Tétrade constitutionnelle](../../../core_00.000_preamble.md#constitutional-tetrad) — contrôle, responsabilité et délais ; [Deux finalités constitutionnelles](../../../core_00.000_preamble.md#two-constitutional-aims) ; échelle proportionnée à l’enjeu matériel.
- En aval : [Matérialité spécifique au domaine](subcore_03.oversight_materiality_and_scrutiny.md#domain-specific-materiality) (*les neuf questions sont posées à un Partie exploitante*) ; [Chapitre sept §1 lorsque des chartes système et institutionnelles sont requises] (../../core_07_charters.md#1-when-system-and-institutional-charters-are-required) (7.000 §1) (*si un Partie exploitante doit publier un Charte de système ou un Charte institutionnelle*) ; **CS-9.305 (*Machines de classification du système*) et CS-9.310** (*Classifications d'impact du système*) (*sa classe*) ; [Partie titulaire d’une charte](../../../core_05.040_band_continuity.md#chartered-party) (*un Partie exploitante qui a publié un Charte de système ou un Charte institutionnelle, ou doit*).
- À lire avec la Matérialité propre à chaque domaine, la Partie titulaire d’une charte, le Système, l’Institution, la Ligne de contrôle matériel, la Gouvernance et la Contrainte d’intégrité de la matérialité.
- La Partie exploitante est celle à laquelle s’appliquent les neuf questions de Matérialité propre à chaque domaine, avant de savoir s’il s’agit d’un Système, d’une Institution ou d’un groupe plus restreint. Sa portée dépasse celles du Système, de l’Institution et de la Partie titulaire d’une charte. Toute Partie titulaire d’une charte est une Partie exploitante ; une Partie exploitante de Classe P qui n’a pas publié de charte de Système ou d’Institution n’est pas titulaire d’une charte. Le test, la règle d’agrégation et la voie de contestation figurent dans la Matérialité propre à chaque domaine. Le nom n’ajoute ni devoir, ni classe, ni obstacle.

</details>

<br>

*En termes simples : une **Partie exploitante** est celle qui exerce réellement l’activité : un sentient, un groupe de sentients agissant ensemble, un système ou une institution. Les neuf questions lui sont appliquées. Si son activité est matérielle dans un domaine, elle relève au moins de la Classe L et doit publier une charte de Système ou d’Institution ; elle devient alors une Partie titulaire d’une charte. Sinon, elle reste en Classe P. La désignation ne donne aucune permission et n’impose aucun devoir.*

- **Définition**
  - **Dans le champ :** un sentient, un groupe agissant de concert, un [Système](../../../core_05.040_band_continuity.md#system) ou une [Institution](../../../core_05.040_band_continuity.md#institution) qui accomplit un acte en son nom ou en organise l’exécution — foyer, club de lecture, petite entreprise, coopérative, clinique ou banque, par exemple. Sont aussi incluses les Parties exploitantes liées que la Matérialité propre à chaque domaine compte ensemble comme une seule opération.
  - **Hors champ :** le membre qui agit seul sans rendre matérielle l’activité du groupe ; l’acte ou l’activité soumis au test ; une fonction ou son titulaire ; toute licence ou tout obstacle.
<a id="operating-party-a"></a>
- **Mesure et évaluation :** identifiez la partie selon ce qu’elle fait, décide, conserve et affecte réellement, non d’après son nom, sa taille ou sa forme juridique. Vérifiez l’attribution de chaque activité à celle qui l’accomplit en son nom ou la met en place, le regroupement des parties dirigées par un même centre de pouvoir en une seule opération et le maintien des devoirs après renommage, division, fusion, succession ou changement de forme juridique. Identifiez aussi tout acteur qui dirige l’activité sans être désigné comme partie.
<a id="operating-party-c"></a>
- **Exigence :** tout devoir applicable suit l’activité malgré un renommage, une division, une fusion, une succession ou un changement de forme juridique. **Défaillance principale :** invoquer un nom, une taille, une forme ou un découpage pour nier que la partie qui exerce l’activité est la Partie exploitante ou pour la maintenir sous un seuil. **Défaillance secondaire :** une activité dont aucune Partie exploitante ne répond.

---


<a id="materiality-semi-independent"></a>

<a id="materiality-impact-risk-and-proxy-integrity"></a>
<a id="matérialité-impact-risque-et-intégrité-des-indicateurs-substituts"></a>

### Def.O-S1 Matérialité, impact, risque et intégrité des indicateurs substituts

**Contexte semi-indépendant** (les définitions composantes peuvent encore opérer hors de la portée d’invocation conjointe) :

- **Invocation conjointe :** where materiality classification, material impact or risk, proxy integrity, or material degradation of a protected condition is material.
- **Scope:** where joint invocation is met, the Oversight home for two questions — when do effects matter enough constitutionally, and do the metrics still track reality? Evaluation must rest on real effects — not on manipulable proxies.

**Membres du groupe de thèmes.** Ce groupe comprend :
- [Matériel](subcore_03.oversight_materiality_and_scrutiny.md#matériel) — whether effects are big enough to matter constitutionally.
- [Détermination de matérialité](subcore_03.oversight_materiality_and_scrutiny.md#détermination-de-matérialité) — the method for classifying that, for systems or events.
- [Contrainte d’intégrité de la matérialité](subcore_03.oversight_materiality_and_scrutiny.md#contrainte-dintégrité-de-la-matérialité) — bars gaming boundaries to shrink the picture.
- [Impact matériel](subcore_03.oversight_materiality_and_scrutiny.md#impact-matériel) — how far, how large, and how severe the effects are.
- [Risque matériel](subcore_03.oversight_materiality_and_scrutiny.md#risque-matériel) — how likely, how fast, and how hard to undo the harm may be.
- [Matérialité sous incertitude](subcore_03.oversight_materiality_and_scrutiny.md#matérialité-sous-incertitude) — defaults to caution when the answer is unclear.
- [Divergence d’indicateurs substituts](subcore_03.oversight_materiality_and_scrutiny.md#divergence-dindicateurs-substituts) — flags when a metric no longer matches reality, including when the score is cooked while conditions worsen.
- [Dégradation matérielle](subcore_03.oversight_materiality_and_scrutiny.md#dégradation-matérielle) — a real drop in a protected condition such as safety, epistemic integrity, or meaningful agency.

<a id="materiality-operator-phrases"></a>

**Locutions d’opérateur** (corpus-wide reading aids owned with [Détermination de matérialité](subcore_03.oversight_materiality_and_scrutiny.md#détermination-de-matérialité)):

- <a id="materially-implicated"></a>**matériellement impliqué** — this duty, measure, or topic is *on the table* for the case because the stake is material.
- <a id="materially-misaligned"></a>**matériellement désaligné** / **désalignement constitutionnel** — conduct or structure is *out of constitutional alignment* at a material scale.

Implication can exist without misalignment. Misalignment always implies material implication.

*Mesures (routage de famille) :* Measured under the Oversight measurement family. Find the concrete measures on the member definitions below.

---


<a id="domain-specific-materiality"></a>
<a id="matérialité-propre-à-chaque-domaine"></a>

#### Def.O-S1.1 Matérialité propre à chaque domaine

- <a id="domain-specific-materiality-private-unit"></a>**Dans le champ d'application :** La signification de l'unité privée dans cette entrée et dans **CS-9.305 (*Machines de classification du système*) et CS-9.310** (*Classifications d'impact du système*) : un seul sensible, un ménage ou un cercle privé étroitement délimité dont les membres ont tous choisi d'en faire partie, et dont les actes et les effets restent parmi eux. Les effets qui atteignent les autres, ou sur lesquels d’autres comptent, dépassent l’unité privée. L'activité communautaire ordinaire ouverte aux autres n'est pas une unité privée ; les neuf questions le testent.

<a id="domain-specific-materiality-a"></a>
- **Règle centrale :** évaluer l’acte ou l’activité continue d’un Partie exploitante dans neuf domaines : survie et accès essentiel, sécurité, autorité sur autrui, moyens d’existence et conditions économiques, garde, information et vérité, dépendance et possibilité de sortie, écologie, effets systémiques et irréversibles. Un seul « oui » suffit à rendre l’activité matérielle ; un « non » dans un domaine n’annule pas un « oui » dans un autre. Si l’activité propre de l’Partie exploitante est matérielle dans un domaine et dépasse l’unité privée, l’Partie exploitante est au moins de classe L et doit publier une Charte système ou une Charte institutionnelle.
- Les choix ordinaires d’une petite entreprise — produits, prix dans le commerce courant, embauche et horaires — ne sont pas des actes matériellement contraignants si elle ne peut fixer les conditions du marché et si les personnes peuvent partir. Une politique récurrente est consignée une fois, lors de sa publication ou modification ; son application courante n’exige pas de siège distinct. Les limites des choix courants préautorisés doivent être publiques, révisables et ne peuvent dépasser ce que les neuf questions impliquent.
- **Évaluation :** consigner la réponse et son motif pour chaque domaine, selon les actes, décisions, biens gardés et effets réels, non selon le nom, la taille ou la forme juridique. Regrouper les Parties exploitantes soumis à un même pouvoir pratique, et compter aussi la part importante que chacun ajoute à une rivière, un marché ou un réseau partagé déjà sous tension. Le seuil est plus bas pour les personnes vulnérables ou dépendantes ; une voie causale crédible suffit en cas de dommage irréversible. L’activité communautaire ordinaire est présumée sous le seuil, mais l’Partie exploitante en donne une brève justification écrite. Le texte fondamental ne fixe aucun chiffre ; les chiffres adoptés ne sont que des repères et ne remplacent pas le test.
- **Aucune licence :** dépasser le seuil déclenche des devoirs, mais n’interdit pas de créer ou d’exploiter un Partie exploitante. Être sous le seuil ne dispense d’aucune contrainte constitutionnelle.
- **Exception à l’agrégation :** les Parties exploitantes constituent une seule opération lorsque les mêmes sentients, le même bureau ou le même Partie exploitante peuvent diriger ou outrepasser ce que fait chacun — ce qu’il fournit, à qui, à quelles conditions ou s’il poursuit son activité —, ou lorsqu’ils mènent la même activité comme composantes d’un même service. Il s’agit d’un test distinct portant sur le contrôle pratique commun de l’activité des Parties exploitantes, et non sur l’indépendance des sièges dans un acte. Le seul financement, le partage de locaux ou de fournisseurs, le chevauchement des membres et l’adoption de l’instrument d’un même hôte dans une pratique professionnelle conjointe (**CI-4.7**, *Practice licence, practice clearance, and joint professional practice*) ne font pas des Parties exploitantes une seule opération. Un financeur ne fait partie de l’opération que si son financement lui donne le pouvoir de diriger ou d’outrepasser l’activité.
<a id="domain-specific-materiality-survival"></a>**Survie et accès essentiel.** *Si l’Partie exploitante cessait ses activités, d’autres pourraient-ils perdre quelque chose dont ils ont besoin pour vivre ?*
      - **Matériel lorsque :** l’Partie exploitante fournit, contrôle ou peut interrompre l’accès à la nourriture, à l’eau, au logement, à l’énergie, aux soins de santé ou à un passage sûr, et les personnes qui en dépendent ne peuvent pas trouver de solution de remplacement à temps.
      - **Non matériel :** le partage d’une chose que les autres peuvent facilement obtenir ailleurs.
      - **Responsables :** **Article I** (*Survie environnementale*) et **Article III** (*Survie et accès essentiel*).
    - <a id="domain-specific-materiality-safety"></a>**Sécurité.** *L’activité pourrait-elle nuire à une personne qui n’a pas choisi ce risque et ne peut pas s’en éloigner ?*
      - **Matériel lorsque :** l’activité crée une voie causale crédible —un chemin plausible et traçable entre ce que fait l’Partie exploitante et le dommage— vers un [dommage](../../../core_05.035_band_accountability.md#harm) corporel ou psychologique subi par un être sentient qui n’a pas accepté le risque en connaissance de cause et ne peut pas le quitter librement. Cas typiques : soins aux personnes dépendantes ; produits et services susceptibles de blesser ; matières dangereuses et véhicules ; conseils donnés dans le cadre de soins médicaux ou psychologiques ; conditions de travail des personnes dirigées par l’Partie exploitante.
      - **Non matériel :** les risques que des adultes acceptent en connaissance de cause, qu’ils peuvent quitter librement et qui font déjà partie de la vie ordinaire.
      - **Responsables :** [Sécurité (contrainte constitutionnelle)](../../../core_05.040_band_continuity.md#safety-constitutional-constraint), **Article III-D** (*Conditions de travail sûres*), **Article VII** (*Propriété de soi*) et **Article VIII** (*Famille, soins et êtres sentients en développement*).
    - <a id="domain-specific-materiality-authority"></a>**Autorité sur autrui.** *L’Partie exploitante prend-il des décisions que d’autres doivent suivre ou peuvent tenir pour définitives, et qui changent ce qu’ils peuvent obtenir ou faire ?*
      - **Matériel lorsque :** l’Partie exploitante prend un acte officiel que d’autres doivent suivre ou peuvent tenir pour réglé, et qui affecte leur accès aux nécessités de survie, à l’éducation, à la sécurité, aux moyens de subsistance, aux droits ou au statut. Cet acte est alors un [Acte matériellement contraignant](../../../core_05.035_band_accountability.md#materially-binding-act) : sa matérialité vient de cette liste et ne modifie pas en retour cette liste. Exclure, sanctionner ou écarter un membre est aussi matériel si cela affecte matériellement l’un de ces éléments.
      - **Non matériel :** fournir une aide, des biens, du travail ou des services que personne n’est tenu d’accepter et qui ne bloquent l’accès de personne ; les choix au sein d’une unité privée ; les projets, recommandations et invitations qui ne lient personne.
      - **Responsables :** **Article VI** (*Égalité des droits fondamentaux*), **Article X** (*Autodétermination, capacité d’agir et participation*), **Article XII** (*Participation, représentation et procédure régulière du système de parties prenantes*) et le chapitre Huit.
    - <a id="domain-specific-materiality-livelihood"></a>**Moyens de subsistance et conditions économiques.** *D’autres dépendent-ils de l’Partie exploitante pour leurs revenus, ou de ses prix et conditions pour obtenir quelque chose dont ils ont besoin ?*
      - **Matériel lorsque :** l’Partie exploitante est une source importante de revenus pour autrui (employeur, payeur, acheteur ou plateforme) ; il fixe les prix ou conditions d’une chose dont d’autres ont besoin et qu’ils ne peuvent pas remplacer facilement ; ou il détient un pouvoir de marché au sens du [Chapitre Un §11 Structure du marché](../../../core_01.000_values_principles.md#11-market-structure).
      - **Non matériel :** les échanges occasionnels entre personnes qui peuvent se retirer, et le commerce ordinaire lorsque l’Partie exploitante ne peut pas fixer les conditions du marché.
      - **Responsables :** **Article III-C** (*Socle du travail et de l’économie*) et **Article V** (*Allocation des ressources, dépendances et financement des écosystèmes*).
    - <a id="domain-specific-materiality-custody"></a>**Garde.** *L’Partie exploitante détient-il des choses importantes pour autrui, qui dépend de lui pour les garder en sécurité ?*
      - **Matériel lorsque :** l’Partie exploitante détient des fonds, des actifs, des identifiants, des clés, des dossiers ou des données concernant d’autres êtres sentients —au-delà des apports de ses membres destinés à son propre fonctionnement— et que d’autres dépendent de lui pour les garder sûrs, exacts ou disponibles ; ou s’il détient des [Dossiers permanents](../../../core_05.035_band_accountability.md#standing-record), ou sert de forum, de certificateur ou de bureau des dossiers. Les données personnelles ou sensibles concernant des non-membres comptent aussi.
      - **Non matériel :** une caisse commune des membres consacrée aux fournitures du groupe, ou une liste de contacts connue des membres et utilisée pour les avis du groupe.
      - **Responsables :** **Article II-E** (*Traitement des données et dépendance aux réseaux*), **Article IX** (*Image, données expérientielles et droits de publication*), **Article XVI** (*Audit, transparence et vérification indépendante*) et [Chapitre Dix §3.7 Garde des dossiers et autorité d’ouverture](../core_11_standing_assessment.md#5-record-custody-and-opening-authority).
    - <a id="domain-specific-materiality-information"></a>**Information et vérité.** *D’autres se fieront-ils à ce que dit l’Partie exploitante comme étant vrai pour décider de questions de sécurité, d’argent, de santé, de droits ou de statut ?*
      - **Matériel lorsque :** l’Partie exploitante énonce, publie, évalue ou certifie quelque chose sur quoi d’autres personnes s’appuieront vraisemblablement comme vrai pour ces décisions, avec une portée dépassant les personnes qui connaissent la source ; ou il exploite une infrastructure de l’[Info-Sphère](../../../z_subcore_definitions/subcore_03.continuity_privacy_and_information.md#info-sphere), comme une plateforme, un index ou une notation, utilisée par d’autres pour trouver ou évaluer l’information.
      - **Non matériel :** les opinions, œuvres d’art, récits personnels et correspondances présentés comme tels, ainsi que les échanges exacts entre personnes qui connaissent la source.
      - **Responsables :** [Vérité (contrainte constitutionnelle)](../../../z_subcore_definitions/subcore_03.oversight_truth_and_publication.md#truth-constitutional-constraint), **Article IX-C** (*Publication véridique et limites des publications à fort impact*), **Article XIII-C** (*Interdiction de la fausse confiance et de la dépendance trompeuse*) et **Article XV** (*Intégrité de l’Info-Sphère*).
    - <a id="domain-specific-materiality-dependence"></a>**Dépendance et possibilité de sortie.** *D’autres perdraient-ils quelque chose de réel s’ils quittaient l’Partie exploitante, le remplaçaient ou s’il échouait ?*
      - **Matériel lorsque :** d’autres en sont venus à dépendre de l’Partie exploitante au point qu’une réduction, un remplacement ou un départ leur coûterait de façon importante —accès, données, revenus, communauté ou temps difficile à récupérer— ; ou que sa défaillance ou son retrait se propagerait à d’autres ([Dépendance](../../../core_05.040_band_continuity.md#dependency), [défaillance en cascade](../../../core_05.040_band_continuity.md#cascading-failure)).
      - **Non matériel :** une dépendance dont on peut se dégager sans perte importante.
      - **Responsables :** **Article V-A** (*Cartographie des dépendances et transparence des flux de ressources*), **Article XXI** (*Interopérabilité, portabilité et intégrité de sortie*) et **Article II-F** (*Continuité et arrêt de l’opérateur*).
    - <a id="domain-specific-materiality-ecology"></a>**Écologie.** *Si l’activité s’arrêtait aujourd’hui, l’écosystème se rétablirait-il de lui-même ? Et inversement : l’Partie exploitante aide-t-il une zone à se rétablir ?*
      - **Matériel lorsque :** l’activité porte atteinte à la [capacité de récupération écologique](../../../core_05.040_band_continuity.md#ecological-recovery-capacity). Un seul des tests suivants suffit :
        - l’écosystème ne retrouverait pas seul sa fonction antérieure dans le délai fixé pour ce type d’écosystème ;
        - selon les meilleures preuves disponibles pour cet écosystème, l’activité rapproche de manière mesurable la biodiversité, le sol, l’eau, la stabilité climatique ou la connectivité des habitats d’un point de bascule —niveau au-delà duquel l’écosystème ne peut plus retrouver seul sa fonction— ; ou
        - elle prélève une ressource renouvelable plus vite qu’elle ne se renouvelle.
      - **Toujours couvert :** à toute échelle, une voie causale crédible vers une perte irréversible de la capacité de récupération relève de l’**Article I-D** (*Risque existentiel et capacité de récupération écologique*), quel que soit le résultat des tests ci-dessus.
      - **Non matériel :** un usage qui reste dans les limites de régénération de l’écosystème. Les activités domestiques et communautaires ordinaires sont censées rester dans ces limites, sauf si l’écosystème est connu comme étant sous pression ou si l’espèce ou l’habitat est menacé. l’[Empreinte écologique](../../../core_05.040_band_continuity.md#ecological-footprint) est une mesure de divulgation et ne fixe pas ce seuil.
      - **Aider une zone à se rétablir :** les travaux de restauration active d’un écosystème —replantation, réparation d’un habitat ou d’un cours d’eau, retrait d’espèces invasives, restauration des sols ou nettoyage— ne constituent pas une atteinte et ne rendent pas l’Partie exploitante matériel au titre de cette question. Réalisés dans les limites de ce que l’écosystème peut soutenir, ils sont une activité communautaire ordinaire. Ils ne sont matériels que si :
        - la restauration elle-même satisfait à l’un des trois tests ci-dessus (par exemple, une espèce introduite qui se propage ou une modification du débit qui nuit à l’aval) ; ou
        - elle franchit un seuil dans un autre domaine (par exemple, détenir des terres ou des fonds dont d’autres dépendent, ou publier des affirmations sur la restauration auxquelles d’autres se fient).
      - **Travaux de restauration comme contribution :** ils sont reconnus comme Ecological Stewardship selon le [Chapitre Dix §4.3 Catalogue des descripteurs de voies de contribution et rôles de mesure](../../../core_10.000_standing_assessment.md#43-contribution-route-descriptor-catalog-and-measurement-roles). Chaque membre peut demander cette inscription en tant que demandeur individuel, sans Charte du système ni Charte institutionnelle ([Chapitre Dix §3.7 Garde des dossiers et autorité d’ouverture](../core_11_standing_assessment.md#5-record-custody-and-opening-authority)).
      - **Responsables :** **Article I-A** (*Conditions environnementales préalables et intégrité écologique*) et **Article I-D** (*Risque existentiel et capacité de récupération écologique*).
    - <a id="domain-specific-materiality-systemic"></a>**Effets systémiques et irréversibles.** *L’activité, seule ou avec d’autres, pourrait-elle concentrer le pouvoir, capter une ressource commune, propager une défaillance ou verrouiller un état impossible à inverser ?*
      - **Matériel lorsque :** l’activité de l’Partie exploitante, seule, avec d’autres sous contrôle commun ou sur le même système partagé, peut concentrer le pouvoir, capter une fonction commune, provoquer des défaillances en cascade entre systèmes ou verrouiller un état pratiquement irréversible ; ou crée une voie causale crédible vers un [Risque existentiel](../../../core_05.040_band_continuity.md#existential-risk).
      - **Non matériel :** des effets locaux, circonscrits et réversibles.
      - **Responsables :** [Matérialité systémique](../../../core_05.040_band_continuity.md#systemic-materiality), **Article XII-D** (*Garanties contre la captation*), **Article XVII** (*Cycle de vie du système, environnements et réversibilité*) et **Article I-D** (*Risque existentiel et capacité de récupération écologique*).
- **Mesure et évaluation :** appliquer séparément les neuf questions ; un seul « oui » suffit. Vérifier aussi que le résultat « sous le seuil » ne découle pas d’un fractionnement ou de l’oubli d’un système partagé.
  - **Compter ensemble les Parties exploitantes liées :** additionner leur activité lorsqu’elles constituent en pratique une seule opération, dans deux cas :
    - Les Parties exploitantes forment une seule opération si les mêmes sentients, un même bureau ou une même Partie exploitante peuvent diriger ou annuler l’activité de chacune (ce qu’elle fournit, à qui, à quelles conditions ou si elle continue), ou si elles accomplissent la même activité comme éléments d’un seul service. Ce test reprend l’idée de contrôle pratique commun de la [Ligne de contrôle matériel](../../../core_05.035_band_accountability.md#material-control-line), mais constitue un test distinct portant sur l’activité des Parties exploitantes, et non sur l’indépendance des sièges dans un même acte. Le seul financement, des locaux ou fournisseurs partagés, un chevauchement des membres ou l’adoption de l’instrument du même hôte dans une pratique professionnelle conjointe (**CI-4.7**) ne suffit pas à en faire une seule opération. Un financeur n’en fait partie que si son financement lui donne le pouvoir de diriger ou d’annuler l’activité ; et
    - Lorsque plusieurs Parties exploitantes sollicitent la même rivière, le même marché ou le même réseau partagé, déjà sous tension, évaluer chacune selon sa contribution marginale à la tension totale. Une contribution significative est matérielle ; une contribution négligeable ne l’est pas, même si le système entier dépasse son seuil.
<a id="domain-specific-materiality-c"></a>
- **Voie de contestation :** les voies existantes s’appliquent ; cette entrée ne crée ni service, ni forum, ni frais. Pour un système : [§7.4 Contester le dossier de classification du système](../../../corpus_systems/cs_09.305_system_classification_machinery.md#74-challenge-and-contestability) ; pour une institution : [chapitre neuf, partie D, §14.2](../core_10.000_institutional_alignment_certification.md#92-reopening-triggers) et [§14.4](../../../core_09.015_institutional_alignment_certification.md#144-challenge-path). La contestation nomme un franchissement précis dans un domaine ; l’Partie exploitante répond avec ses motifs écrits.
  - L’Partie exploitante répond d’abord par sa voie publiée, dans le délai de l’[Article XXVI-C](../../../core_06.020_rights_part_e.md#article-xxvi-c-timely-resolution-and-anti-delay-floor). Le forum intervient si la réponse ne règle pas l’affaire ou n’arrive pas, et directement si le délai menace des droits, des preuves ou l’indépendance.
  - Une contestation sans franchissement précis est retournée pour complément ; ce n’est pas une décision au fond, elle ne consomme pas le délai du contestataire et peut être redéposée. Au forum, elle relève de la classe d’admission ordinaire et n’est pas rejetée à l’accueil.
  - Les contestations du même franchissement contre le même Partie exploitante, ou des Parties exploitantes comptés comme une seule opération, sont entendues ensemble.
  - Une décision ne peut être rouverte qu’en cas de changement matériel de l’activité ou de nouvelle preuve concernant le franchissement ; sinon, la décision existante est rappelée.
  - Une contestation pendante n’arrête pas l’Partie exploitante. Si la classe L est établie, la date de la décision vaut date de demande de Charte : réponse en une semaine et publication sous trente jours. Un forum peut ordonner une protection provisoire si le préjudice à autrui est démontré.
  - Les forums prévoient la capacité nécessaire aux vagues prévisibles de contestations ; le texte fondamental ne fixe pas de nombre.

---


<a id="material"></a>
<a id="matériel"></a>

#### Def.O-S1.2 Matériel

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- [13.1 Principes de base des compromis](../core_01_b_interaction_interpretation.md#131-core-tradeoff-principles) (pile de proportionnalité lue avec effets de matériaux).
- Lire avec : [Impact matériel](subcore_03.oversight_materiality_and_scrutiny.md#impact-matériel), [Risque matériel](subcore_03.oversight_materiality_and_scrutiny.md#risque-matériel), [Matérialité systémique](../../../core_03.000_definitions_home.md#accountability-band), and [Gouvernance mise à l’échelle de la classification](subcore_03.oversight_materiality_and_scrutiny.md#gouvernance-mise-à-léchelle-de-la-classification).

</details>

<br>

*En termes simples : big enough to matter — not trivia, cosmetics, or paperwork that changes nothing real.*

- **Ce que c’est**
  - **Dans la portée :** Conditions that can produce meaningful [Impact matériel](subcore_03.oversight_materiality_and_scrutiny.md#impact-matériel) or [Risque matériel](subcore_03.oversight_materiality_and_scrutiny.md#risque-matériel).
  - **Hors portée :** Trivia, cosmetics, or mere paperwork with no meaningful material impact or material risk.
<a id="material-a"></a>
- **Comment mesurer et évaluer**
  - **Mesure primaire :** Matérialité Intégrative ([Détermination de matérialité](subcore_03.oversight_materiality_and_scrutiny.md#détermination-de-matérialité)) — threshold input for [Détermination de matérialité](subcore_03.oversight_materiality_and_scrutiny.md#détermination-de-matérialité).

    **Évaluation primaire :** Ask whether the conditions can produce meaningful [Impact matériel](subcore_03.oversight_materiality_and_scrutiny.md#impact-matériel) or [Risque matériel](subcore_03.oversight_materiality_and_scrutiny.md#risque-matériel) when you look at the whole system, not just a slice.
  - **Mesure secondaire :** [Impact matériel](subcore_03.oversight_materiality_and_scrutiny.md#impact-matériel), [Risque matériel](subcore_03.oversight_materiality_and_scrutiny.md#risque-matériel), and [Matérialité systémique](../../../core_03.000_definitions_home.md#accountability-band) — co-measures that can defeat material classification when effects are fragmented or understated.

    **Évaluation secondaire :** En vérifiant la mesure primaire, ask whether effects that look small one by one would still look small if you put them together — including system-wide [Matérialité systémique](../../../core_03.000_definitions_home.md#accountability-band) pathways.
<a id="material-c"></a>
- **Ce qui doit tenir**
  - **Défaillance primaire :** ignoring conditions that [Détermination de matérialité](subcore_03.oversight_materiality_and_scrutiny.md#détermination-de-matérialité) would treat as material.
  - **Défaillance secondaire :** calling individually small effects immaterial when, taken together or system-wide, they would count as material.

---


<a id="material-degradation"></a>
<a id="dégradation-matérielle"></a>

#### Def.O-S1.3 Dégradation matérielle

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- En aval : principes : [Chapitre neuf §3 Évaluation de la certification du système complet] (../../core_09.000_system_alignment_certification_evaluation.md#3-whole-system-certification-evaluation) (9.000 §3) jusqu'à [§5 Évaluations des droits d'étage et de domaine] (../../core_09.000_system_alignment_certification_evaluation.md#5-rights-floor-and-domain-evaluations) ; [2.1. Contraintes non négociables : sécurité et vérité](../core_01_a_values_principles.md#21-non-negotiable-principle-constraints-safety-and-truth) (**Chemins de dégradation Sécurité** / **Vérité**).
- Lire avec : [Détermination de matérialité](subcore_03.oversight_materiality_and_scrutiny.md#détermination-de-matérialité), [Matérialité systémique](../../../core_03.000_definitions_home.md#accountability-band), [Risque](../../../core_05.040_band_continuity.md#risk), [Sécurité (contrainte)](../../../core_05.040_band_continuity.md#safety-constraint), [Intégrité épistémique](subcore_03.oversight_truth_and_publication.md#intégrité-épistémique), and [Agence significative](../../../z_subcore_definitions/subcore_03.participation_agency_consent_expression.md#meaningful-agency).

</details>

<br>

*En termes simples : a real drop in how well a protected condition holds — safety, honest knowledge, or meaningful agency — not a brief blip, planned maintenance, or a worse score on a dashboard that does not track those conditions.*

- **Ce que c’est**
  - **Dans la portée :** A non-trivial drop in how well a protected constitutional condition holds, covering:
    - [Sécurité (contrainte)](../../../core_05.040_band_continuity.md#safety-constraint);
    - [Intégrité épistémique](subcore_03.oversight_truth_and_publication.md#intégrité-épistémique); or
    - [Agence significative](../../../z_subcore_definitions/subcore_03.participation_agency_consent_expression.md#meaningful-agency).
  - **Hors portée :** Trivial dips in operational metrics or system throughput, planned maintenance, or temporary blips that do not meaningfully reduce safety, epistemic integrity, or meaningful agency.
<a id="material-degradation-a"></a>
- **Comment mesurer et évaluer**
  - **Mesure primaire :** Matérialité Intégrative ([Détermination de matérialité](subcore_03.oversight_materiality_and_scrutiny.md#détermination-de-matérialité)) — degradation signal for materiality classification.

    **Évaluation primaire :** Include scaling and system-wide effects under [Matérialité systémique](../../../core_03.000_definitions_home.md#accountability-band) and [Risque](../../../core_05.040_band_continuity.md#risk) when judging a non-trivial drop in protected conditions.
  - **Mesure secondaire :** [Détermination de matérialité](subcore_03.oversight_materiality_and_scrutiny.md#détermination-de-matérialité), [Matérialité systémique](../../../core_03.000_definitions_home.md#accountability-band), [Risque](../../../core_05.040_band_continuity.md#risk), and [Divergence d’indicateurs substituts](subcore_03.oversight_materiality_and_scrutiny.md#divergence-dindicateurs-substituts) — co-measures that can defeat degradation assessment when proxies hide decline.

    **Évaluation secondaire :** En vérifiant la mesure primaire, apply [Détermination de matérialité](subcore_03.oversight_materiality_and_scrutiny.md#détermination-de-matérialité) and [Divergence d’indicateurs substituts](subcore_03.oversight_materiality_and_scrutiny.md#divergence-dindicateurs-substituts) where metrics hide material degradation.
<a id="material-degradation-c"></a>
- **Ce qui doit tenir**
  - **Défaillance primaire :** material degradation not treated as material under [Détermination de matérialité](subcore_03.oversight_materiality_and_scrutiny.md#détermination-de-matérialité).
  - **Défaillance secondaire :** keeping proxy indicators looking stable while [Sécurité (contrainte)](../../../core_05.040_band_continuity.md#safety-constraint), [Intégrité épistémique](subcore_03.oversight_truth_and_publication.md#intégrité-épistémique), or [Agence significative](../../../z_subcore_definitions/subcore_03.participation_agency_consent_expression.md#meaningful-agency) materially degrades.

---


<a id="material-impact"></a>
<a id="impact-matériel"></a>

#### Def.O-S1.4 Impact matériel

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- En aval : Matérialité Intégrative ([Détermination de matérialité](subcore_03.oversight_materiality_and_scrutiny.md#détermination-de-matérialité)) (*Materiality as constitutional measurement*); Principes : [enjeu matériel](../core_00_preamble.md#material-stake) scaling proxy; [§3](../../../core_09.000_system_alignment_certification_evaluation.md#3-whole-system-certification-evaluation); [§9.2 Compréhension distribuée](../core_01_c_stewardship_capacity_principles.md#161-distributed-understanding) (understanding scales with **Materiality**); [6.1.3 Proportionnalité](../core_01_b_interaction_interpretation.md#1313-proportionality) (material impact in the tradeoff index).
- Composante de groupe : [Matérialité, impact, risque et intégrité des indicateurs substituts](subcore_03.oversight_materiality_and_scrutiny.md#materiality-semi-independent).
- Lire avec : [Préjudice](../../../core_05.035_band_accountability.md#harm), [Risque](../../../core_05.040_band_continuity.md#risk), [Matérialité systémique](../../../core_03.000_definitions_home.md#accountability-band), [Dépendance](../../../core_05.040_band_continuity.md#dependency), [Gouvernance mise à l’échelle de la classification](subcore_03.oversight_materiality_and_scrutiny.md#gouvernance-mise-à-léchelle-de-la-classification), [Supervision](subcore_03.apex_oversight_leg.md#oversight-constitutional), and [Transparence](subcore_03.oversight_transparency_and_audit.md#transparence).

</details>

<br>

*En termes simples : how far the effects reach, how big they are, and how severe — looking at the whole system, not just the headline or the paperwork.*

- **Ce que c’est**
  - **Dans la portée :** Effects for [Préjudice](../../../core_05.035_band_accountability.md#harm), [Risque](../../../core_05.040_band_continuity.md#risk), and constitutional evaluation, covering:
    - how far they reach;
    - how large they are; and
    - how severe they are.
  - **Hors portée :**
    - mere attention, visibility, or paperwork significance with no reach, size, or severity stake; or
    - prospective [Risque matériel](subcore_03.oversight_materiality_and_scrutiny.md#risque-matériel) analysis —
    cela relève de son propre foyer.
<a id="material-impact-a"></a>
- **Comment mesurer et évaluer**
  - **Mesure primaire :** Matérialité Intégrative ([Détermination de matérialité](subcore_03.oversight_materiality_and_scrutiny.md#détermination-de-matérialité)) — scope-and-severity input for materiality classification.

    **Évaluation primaire :** Trace how far, how large, and how severe the effects are for the whole system — including:
    - direct effets ;
    - indirect effets ;
    - delayed effets ;
    - cumulative effets ; and
    - cross-system consequences.
  - **Mesure secondaire :** [Préjudice](../../../core_05.035_band_accountability.md#harm), [Risque](../../../core_05.040_band_continuity.md#risk), [Matérialité systémique](../../../core_03.000_definitions_home.md#accountability-band), and [Dépendance](../../../core_05.040_band_continuity.md#dependency) — co-measures that can defeat impact assessment when looking only at pieces understates effects.

    **Évaluation secondaire :** En vérifiant la mesure primaire, include [Matérialité systémique](../../../core_03.000_definitions_home.md#accountability-band), [Dépendance](../../../core_05.040_band_continuity.md#dependency), and cross-system spread that would change the material classification.
<a id="material-impact-c"></a>
- **Ce qui doit tenir**
  - **Défaillance primaire :**
    - prospective-risk talk used in place of actual reach, size, or severity analysis; or
    - material impacts that do not trigger the right constraints under [Gouvernance mise à l’échelle de la classification](subcore_03.oversight_materiality_and_scrutiny.md#gouvernance-mise-à-léchelle-de-la-classification), [Supervision](subcore_03.apex_oversight_leg.md#oversight-constitutional), and [Transparence](subcore_03.oversight_transparency_and_audit.md#transparence).
  - **Défaillance secondaire :** fragmented or dependency-hidden effects labeled immaterial when joint analysis would classify them as material.

---


<a id="material-risk"></a>
<a id="risque-matériel"></a>

#### Def.O-S1.5 Risque matériel

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- En aval : Matérialité Intégrative ([Détermination de matérialité](subcore_03.oversight_materiality_and_scrutiny.md#détermination-de-matérialité)) (*Materiality as constitutional measurement*); Principes : [§3](../../../core_09.000_system_alignment_certification_evaluation.md#3-whole-system-certification-evaluation) (tail risks, existential risk posture); [6.1.3 Proportionnalité](../core_01_b_interaction_interpretation.md#1313-proportionality) (**Risk**, **Irreversible Harm**, **Existential Risk** index).
- Lire avec : [Préjudice](../../../core_05.035_band_accountability.md#harm), [Préjudice irréversible](../../../core_05.035_band_accountability.md#irreversible-harm), [Risque](../../../core_05.040_band_continuity.md#risk), [Sécurité (contrainte)](../../../core_05.040_band_continuity.md#safety-constraint), and [Gouvernance mise à l’échelle de la classification](subcore_03.oversight_materiality_and_scrutiny.md#gouvernance-mise-à-léchelle-de-la-classification).

</details>

<br>

*En termes simples : how likely harm is, how fast it can arrive, and how hard it is to undo — including rare but severe outcomes.*

- **Ce que c’est**
  - **Dans la portée :** Prospective [Préjudice](../../../core_05.035_band_accountability.md#harm), covering:
    - how likely it is;
    - how fast it can arrive; and
    - how hard it is to undo.
  - **Hors portée :**
    - speculative worry without a plausible harm pathway; or
    - realized [Préjudice](../../../core_05.035_band_accountability.md#harm) already in hand —
    that sits under Harm / [Impact matériel](subcore_03.oversight_materiality_and_scrutiny.md#impact-matériel), not prospective risk alone.
<a id="material-risk-a"></a>
- **Comment mesurer et évaluer**
  - **Mesure primaire :** Matérialité Intégrative ([Détermination de matérialité](subcore_03.oversight_materiality_and_scrutiny.md#détermination-de-matérialité)) — likelihood-and-irreversibility input for material risk classification.

    **Évaluation primaire :** Looking at the whole system, include:
    - expected outcomes;
    - rare-but-severe (tail) outcomes;
    - how fast [Préjudice](../../../core_05.035_band_accountability.md#harm) can arrive; and
    - how irreversible that harm can be.
  - **Mesure secondaire :** [Préjudice](../../../core_05.035_band_accountability.md#harm), [Préjudice irréversible](../../../core_05.035_band_accountability.md#irreversible-harm), [Risque](../../../core_05.040_band_continuity.md#risk), and [Sécurité (contrainte)](../../../core_05.040_band_continuity.md#safety-constraint) — co-measures that can defeat risk classification when tail or systemic pathways are ignored.

    **Évaluation secondaire :** En vérifiant la mesure primaire, include [Préjudice irréversible](../../../core_05.035_band_accountability.md#irreversible-harm), [Risque](../../../core_05.040_band_continuity.md#risk), and [Sécurité (contrainte)](../../../core_05.040_band_continuity.md#safety-constraint) paths that would change the material-risk classification.
<a id="material-risk-c"></a>
- **Ce qui doit tenir**
  - **Défaillance primaire :**
    - realized harm labeled as only future risk; or
    - material risk not addressed and constrained under [Sécurité (contrainte)](../../../core_05.040_band_continuity.md#safety-constraint), [Risque](../../../core_05.040_band_continuity.md#risk), and [Gouvernance mise à l’échelle de la classification](subcore_03.oversight_materiality_and_scrutiny.md#gouvernance-mise-à-léchelle-de-la-classification).
  - **Défaillance secondaire :** tail or irreversible pathways excluded when [Préjudice irréversible](../../../core_05.035_band_accountability.md#irreversible-harm) remains plausible.

---


<a id="materiality-determination"></a>
<a id="détermination-de-matérialité"></a>

#### Def.O-S1.6 Détermination de matérialité

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- En aval : Matérialité Intégrative ([Détermination de matérialité](subcore_03.oversight_materiality_and_scrutiny.md#détermination-de-matérialité)) (*Materiality as constitutional measurement*); Principes : [enjeu matériel](../core_00_preamble.md#material-stake) scaling proxy; Chapitre un surfaces this definition across **Safety** (**Chapitre un §8.1**), **Truth** (**Chapitre un §8.2**), **Trust** (**§12**), **§12** stewardship and openness passages, **§13.1**, **§13.2**, and **Chapitre un §6.3.2** where **Materiality** appears in D/A/C widgets — see [§3](../../../core_09.000_system_alignment_certification_evaluation.md#3-whole-system-certification-evaluation) as the principal systems-evaluation home.
- Composante de groupe : [Matérialité, impact, risque et intégrité des indicateurs substituts](subcore_03.oversight_materiality_and_scrutiny.md#materiality-semi-independent).
- Lire avec : [Impact matériel](subcore_03.oversight_materiality_and_scrutiny.md#impact-matériel), [Risque matériel](subcore_03.oversight_materiality_and_scrutiny.md#risque-matériel), [Matérialité systémique](../../../core_05.040_band_continuity.md#systemic-materiality), and [Auditabilité](subcore_03.oversight_transparency_and_audit.md#auditabilité).

</details>

<br>

*En termes simples : the method for deciding whether an impact or risk is constitutionally material — big enough in stake to change which duties apply — for a system or an event, looking at the connected whole, not just isolated pieces. That includes prospective harm, not only harm that has already happened.*

- **Ce que c’est**
  - **Dans la portée :** Classification decisions that ask whether [Impact matériel](subcore_03.oversight_materiality_and_scrutiny.md#impact-matériel) or [Risque matériel](subcore_03.oversight_materiality_and_scrutiny.md#risque-matériel) is constitutionally material for:
    - a system (including [Matérialité systémique](../../../core_05.040_band_continuity.md#systemic-materiality)); or
    - an event, incident, or episode (including prospective [Préjudice](../../../core_05.035_band_accountability.md#harm) under [Risque matériel](subcore_03.oversight_materiality_and_scrutiny.md#risque-matériel)),
    when you look at the connected whole rather than isolated pieces.
  - **Hors portée :**
    - [Matériel](subcore_03.oversight_materiality_and_scrutiny.md#matériel) threshold trivia, cosmetics, or mere paperwork significance with no stake-scaled duty change; or
    - ordinary classification disagreement that still evaluates the connected whole under [Impact matériel](subcore_03.oversight_materiality_and_scrutiny.md#impact-matériel) and [Risque matériel](subcore_03.oversight_materiality_and_scrutiny.md#risque-matériel) —
    ceux-là relèvent de leurs propres foyers or remain ordinary disagreement, not a substitute determination.
<a id="materiality-determination-a"></a>
- **Comment mesurer et évaluer**
  - **Mesure primaire :** Under [enjeu matériel](../core_00_preamble.md#material-stake), ask whether effects are big enough to change which duties apply when you look at the connected whole — for the system or event at issue — covering:
    - [Impact matériel](subcore_03.oversight_materiality_and_scrutiny.md#impact-matériel);
    - [Risque matériel](subcore_03.oversight_materiality_and_scrutiny.md#risque-matériel) (including prospective [Préjudice](../../../core_05.035_band_accountability.md#harm)); and
    - [Matérialité systémique](../../../core_05.040_band_continuity.md#systemic-materiality) (when system-wide effects are in play).

    **Évaluation primaire :** Include all kinds of effects that matter for the case, covering:
    - realized impact;
    - prospective harm; and
    - [Matérialité systémique](../../../core_05.040_band_continuity.md#systemic-materiality) where relevant,
    and explain the conclusion for the connected whole, not just a convenient slice.

    For an event, ask whether it is relevant to a sentient's [Bien-être](../../../core_05.040_band_continuity.md#wellbeing) — including plausible prospective harm to that wellbeing — not only to:
    - system métriques ;
    - process labels; or
    - institutional convenience.
  - **Mesure secondaire :** [Dépendance](../../../core_05.040_band_continuity.md#dependency) — check whether calling something "not material" only works because the pieces were judged separately, while the connected whole would count as material. For an event affecting a sentient, include downstream effects that travel through dependency — not only the immediate hit on that sentient.

    **Évaluation secondaire :** En vérifiant la mesure primaire, ask whether the classification would change if you looked at the pieces together instead of one by one, including:
    - isolation;
    - aggregation;
    - dependency; and
    - for an event, downstream effects on other sentients or systems that depend on the affected sentient or on what the event disrupted.
  - **Mesure tertiaire :** [Divergence d’indicateurs substituts](subcore_03.oversight_materiality_and_scrutiny.md#divergence-dindicateurs-substituts) and [Contrainte d’intégrité de la matérialité](subcore_03.oversight_materiality_and_scrutiny.md#contrainte-dintégrité-de-la-matérialité) — where boundary games, aggregation avoidance, or proxy metrics defeat honest materiality analysis.

    **Évaluation tertiaire :** Where operators lean on:
    - boundaries;
    - proxies; or
    - informal low class,
    apply [Contrainte d’intégrité de la matérialité](subcore_03.oversight_materiality_and_scrutiny.md#contrainte-dintégrité-de-la-matérialité) and [Divergence d’indicateurs substituts](subcore_03.oversight_materiality_and_scrutiny.md#divergence-dindicateurs-substituts) — separate real materiality analysis from structural manipulation or score gaming.
<a id="materiality-determination-c"></a>
- **Ce qui doit tenir**
  - A Materiality Determination holds only if the classification is written down, [Auditabilité](subcore_03.oversight_transparency_and_audit.md#auditabilité), and tied to effects that actually matter constitutionally.
  - **Défaillance primaire :**
    - paper-only or immaterial labels with no real change to which constitutional duties apply — governance, oversight, capability requirements, or other stake-scaled duties for the system or event at issue;
    - determinations that skip material effect types — including prospective harm for an event, or whether the event is relevant to a sentient's [Bien-être](../../../core_05.040_band_continuity.md#wellbeing); or
    - determinations that lack a justified conclusion.
  - **Défaillance secondaire :** calling collectively material effects immaterial by:
    - splitting them up;
    - avoiding aggregation; or
    - ignoring dependency.
  - **Défaillance tertiaire :** determinations that rest on manipulated boundaries or "the metric looks fine" where [Contrainte d’intégrité de la matérialité](subcore_03.oversight_materiality_and_scrutiny.md#contrainte-dintégrité-de-la-matérialité) or [Divergence d’indicateurs substituts](subcore_03.oversight_materiality_and_scrutiny.md#divergence-dindicateurs-substituts) is reasonably observable.

---


<a id="materiality-integrity-constraint"></a>
<a id="contrainte-dintégrité-de-la-matérialité"></a>

#### Def.O-S1.7 Contrainte d’intégrité de la matérialité

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- En aval : principes : [Chapitre neuf §3 Évaluation de la certification du système complet] (../../core_09.000_system_alignment_certification_evaluation.md#3-whole-system-certification-evaluation) (9.000 §3) jusqu'à [§5 Évaluations des droits d'étage et de domaine] (../../core_09.000_system_alignment_certification_evaluation.md#5-rights-floor-and-domain-evaluations) (agrégation et intégrité des limites lors de l'évaluation) ; [Chapitre un §13.2.4 Invalidation de divergence par procuration] (../../core_01_b_interaction_interpretation.md#1324-proxy-divergence-invalidation) (1.005 §13.2.4) (écarts métriques/réalité qui peuvent manipuler la matérialité).
- Lire avec : [Détermination de matérialité](subcore_03.oversight_materiality_and_scrutiny.md#détermination-de-matérialité), [Limites du système](../../../core_05.040_band_continuity.md#system-boundaries), [Intégrité de la limite du système](../../../core_05.040_band_continuity.md#system-boundary-integrity), [Matérialité systémique](../../../core_03.000_definitions_home.md#accountability-band), [Auditabilité](subcore_03.oversight_transparency_and_audit.md#auditabilité), and [Reddition de comptes](subcore_03.apex_accountability_leg.md#accountability).

</details>

<br>

*En termes simples : you may not make a big problem look small by redrawing boxes, splitting pieces, or reclassifying your way out of it.*

- **Ce que c’est**
  - **Dans la portée :** A ban on shrinking materiality by manipulating [Limites du système](../../../core_05.040_band_continuity.md#system-boundaries), aggregation, or classification contrary to [Intégrité de la limite du système](../../../core_05.040_band_continuity.md#system-boundary-integrity).
  - **Hors portée :** Ordinary disagreement about materiality, or honest boundary clarification that does not shrink collectively material effects through splitting, aggregation games, or reclassification.
<a id="materiality-integrity-constraint-a"></a>
- **Comment mesurer et évaluer**
  - **Mesure primaire :** [Détermination de matérialité](subcore_03.oversight_materiality_and_scrutiny.md#détermination-de-matérialité) — ask whether anyone is making a material problem look smaller by redrawing boxes, splitting pieces, or reclassifying around it.

    **Évaluation primaire :** Look for structural moves that would defeat honest [Détermination de matérialité](subcore_03.oversight_materiality_and_scrutiny.md#détermination-de-matérialité), including:
    - splitting;
    - aggregation avoidance; and
    - boundary games.
  - **Mesure secondaire :** [Matérialité systémique](../../../core_03.000_definitions_home.md#accountability-band), [Détermination de matérialité](subcore_03.oversight_materiality_and_scrutiny.md#détermination-de-matérialité), [Auditabilité](subcore_03.oversight_transparency_and_audit.md#auditabilité), and [Divergence d’indicateurs substituts](subcore_03.oversight_materiality_and_scrutiny.md#divergence-dindicateurs-substituts) — co-measures that defeat manipulation or proxy gaming of materiality.

    **Évaluation secondaire :** En vérifiant la mesure primaire, include [Matérialité systémique](../../../core_03.000_definitions_home.md#accountability-band), [Auditabilité](subcore_03.oversight_transparency_and_audit.md#auditabilité), and [Divergence d’indicateurs substituts](subcore_03.oversight_materiality_and_scrutiny.md#divergence-dindicateurs-substituts) paths that would hide collectively material effects.
<a id="materiality-integrity-constraint-c"></a>
- **Ce qui doit tenir**
  - **Défaillance primaire :** treating collectively material effects as immaterial through structural manipulation.
  - **Défaillance secondaire :** boundary or aggregation games that defeat [Auditabilité](subcore_03.oversight_transparency_and_audit.md#auditabilité), or relying on "the metric looks fine" where [Divergence d’indicateurs substituts](subcore_03.oversight_materiality_and_scrutiny.md#divergence-dindicateurs-substituts) is reasonably observable.

---


<a id="materiality-under-uncertainty"></a>
<a id="matérialité-sous-incertitude"></a>

#### Def.O-S1.8 Matérialité sous incertitude

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Aval : Principes : [13.1.3 Proportionnalité](../core_01_b_interaction_interpretation.md#1313-proportionality) (réversibilité sous incertitude) ; [Chapitre neuf §3 Évaluation de certification de l'ensemble du système] (../../core_09.000_system_alignment_certification_evaluation.md#3-whole-system-certification-evaluation) (9.000 §3) jusqu'à [§5 Évaluations des droits d'étage et de domaine] (../../core_09.000_system_alignment_certification_evaluation.md#5-rights-floor-and-domain-evaluations) (précaution contre les préjudices omis).
- Lire avec : [Impact matériel](subcore_03.oversight_materiality_and_scrutiny.md#impact-matériel), [Risque matériel](subcore_03.oversight_materiality_and_scrutiny.md#risque-matériel), [Préjudice irréversible](../../../core_05.035_band_accountability.md#irreversible-harm), [Sécurité (contrainte)](../../../core_05.040_band_continuity.md#safety-constraint), and [Gouvernance mise à l’échelle de la classification](subcore_03.oversight_materiality_and_scrutiny.md#gouvernance-mise-à-léchelle-de-la-classification).

</details>

<br>

*En termes simples : when you are not sure whether something is material, default to the safer (higher) classification — do not wait for certainty or hope for a low label.*

- **Ce que c’est**
  - **Dans la portée :** What to do by default when [Impact matériel](subcore_03.oversight_materiality_and_scrutiny.md#impact-matériel) or [Risque matériel](subcore_03.oversight_materiality_and_scrutiny.md#risque-matériel) is uncertain.
  - **Hors portée :**
    - cases where materiality is already settled with no remaining material uncertainty; or
    - ordinary [Détermination de matérialité](subcore_03.oversight_materiality_and_scrutiny.md#détermination-de-matérialité) once uncertainty is not material —
    those sit under settled classification, not this precautionary default.
<a id="materiality-under-uncertainty-a"></a>
- **Comment mesurer et évaluer**
  - **Mesure primaire :** Matérialité Intégrative ([Détermination de matérialité](subcore_03.oversight_materiality_and_scrutiny.md#détermination-de-matérialité)) — precautionary default when materiality cannot be excluded.

    **Évaluation primaire :** Default to precaution when you cannot rule materiality out — including when [Préjudice irréversible](../../../core_05.035_band_accountability.md#irreversible-harm) remains plausible under uncertainty.
  - **Mesure secondaire :** [Impact matériel](subcore_03.oversight_materiality_and_scrutiny.md#impact-matériel), [Risque matériel](subcore_03.oversight_materiality_and_scrutiny.md#risque-matériel), [Préjudice irréversible](../../../core_05.035_band_accountability.md#irreversible-harm), and [Sécurité (contrainte)](../../../core_05.040_band_continuity.md#safety-constraint) — co-measures that require conservative classification under uncertainty.

    **Évaluation secondaire :** En vérifiant la mesure primaire, include [Impact matériel](subcore_03.oversight_materiality_and_scrutiny.md#impact-matériel), [Risque matériel](subcore_03.oversight_materiality_and_scrutiny.md#risque-matériel), and [Sécurité (contrainte)](../../../core_05.040_band_continuity.md#safety-constraint) paths that would require a conservative default classification.
<a id="materiality-under-uncertainty-c"></a>
- **Ce qui doit tenir**
  - **Défaillance primaire :**
    - waiting for certainty before classifying while material impact or risk remains uncertain;
    - optimistic low classification while material impact or risk remains uncertain; or
    - failure to default to conservative classification under uncertainty where [Gouvernance mise à l’échelle de la classification](subcore_03.oversight_materiality_and_scrutiny.md#gouvernance-mise-à-léchelle-de-la-classification) requires it.
  - **Défaillance secondaire :** optimism or informal low classification where [Préjudice irréversible](../../../core_05.035_band_accountability.md#irreversible-harm) or [Sécurité (contrainte)](../../../core_05.040_band_continuity.md#safety-constraint) requires precaution.

---


<a id="proxy-divergence"></a>
<a id="divergence-dindicateurs-substituts"></a>

#### Def.O-S1.9 Divergence d’indicateurs substituts

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- [Chapitre un §18 Gouvernance sous la discipline administration responsable](../core_01_c_stewardship_capacity_principles.md#18-governance-under-stewardship-discipline) (1.010 §18).
- Composante de groupe : [Matérialité, impact, risque et intégrité des indicateurs substituts](subcore_03.oversight_materiality_and_scrutiny.md#materiality-semi-independent).
- Lire avec : [Détermination de matérialité](subcore_03.oversight_materiality_and_scrutiny.md#détermination-de-matérialité), [Contrainte d’intégrité de la matérialité](subcore_03.oversight_materiality_and_scrutiny.md#contrainte-dintégrité-de-la-matérialité), [Intégrité de la limite du système](../../../core_05.040_band_continuity.md#system-boundary-integrity), [Alignement des incitations](subcore_03.integrative_markets_incentives_innovation.md#alignement-des-incitations), [Auditabilité](subcore_03.oversight_transparency_and_audit.md#auditabilité), and [Vérité (contrainte constitutionnelle)](subcore_03.oversight_truth_and_publication.md#vérité-contrainte-constitutionnelle).

</details>

<br>

*En termes simples : when the score no longer matches reality — a dashboard, class label, or compliance indicator that says one thing while the real condition says another — including cooking the score so it looks fine while conditions stay bad, get worse, or go unmeasured.*

- **Ce que c’est**
  - **Dans la portée :** A material gap between a proxy and the constitutionally material reality it claims to represent, covering:
    - the gap itself; and
    - conduct, design, reporting, or incentives that improve, preserve, or manipulate the proxy while the underlying reality stays degraded, worsens, or is not measured.
    Proxies include:
    - métriques ;
    - model signals;
    - formal class;
    - compliance indicators; and
    - administrative shorthand.
    Claimed realities include rights, risks, burdens, harms, capabilities, and outcomes.
  - **Hors portée :** Ordinary measurement noise; a small non-material gap that does not detach the proxy from constitutionally relevant reality; or honest metric improvement that tracks real outcomes.
<a id="proxy-divergence-a"></a>
- **Comment mesurer et évaluer**
  - **Mesure primaire :** [Famille de mesure Supervision](subcore_03.apex_oversight_leg.md#oversight-measurement-family) and [Famille de mesure Reddition de comptes](subcore_03.apex_accountability_leg.md#accountability-measurement-family) — *Can sentients see, verify, and rely on what systems represent?* / *Les structures de récompense, le pouvoir de marché et le devoir de répondre maintiennent-ils les devoirs réels ?* Utilisez-les ici pour demander si proxies still track constitutionally material reality — and whether reward, reporting, or gating still rests on those proxies after they diverge, including when the score is being gamed or protected.

    **Évaluation primaire :** Ask whether optimization, reporting, gating, or review still leans on a proxy after evidence shows that proxy no longer tracks the constitutionally material reality. Look for score-cooking moves, including:
    - dashboard optimization;
    - threshold gaming;
    - selective sampling;
    - denominator manipulation;
    - excluded populations;
    - automated score improvement;
    - model reward hacking;
    - compliance theater; and
    - narrative substitution.
    A metric is not reliable when it cannot be traced to observed material outcomes, or when incentives predictably pull it away from those outcomes.
  - **Mesure secondaire :** [Vérité (contrainte constitutionnelle)](subcore_03.oversight_truth_and_publication.md#vérité-contrainte-constitutionnelle), [Détermination de matérialité](subcore_03.oversight_materiality_and_scrutiny.md#détermination-de-matérialité), [Contrainte d’intégrité de la matérialité](subcore_03.oversight_materiality_and_scrutiny.md#contrainte-dintégrité-de-la-matérialité), and [Auditabilité](subcore_03.oversight_transparency_and_audit.md#auditabilité) — co-measures that can defeat proxy integrity even when reported indicators look stable.

    **Évaluation secondaire :** En vérifiant la mesure primaire, look for:
    - selection effets ;
    - boundary manipulation;
    - missing populations;
    - feedback loops;
    - gaming incentives;
    - adversarial adaptation; and
    - aggregate harms hidden by favorable local indicators —
    together with [Détermination de matérialité](subcore_03.oversight_materiality_and_scrutiny.md#détermination-de-matérialité) and [Auditabilité](subcore_03.oversight_transparency_and_audit.md#auditabilité).
  - **Mesure tertiaire :** [Bien-être](../../../core_05.040_band_continuity.md#wellbeing), [Sécurité (contrainte)](../../../core_05.040_band_continuity.md#safety-constraint), and Plancher des droits outcomes — where proxies stand in for what sentients actually experience.

    **Évaluation tertiaire :** Where proxies stand in for outcome measures, trace to [Bien-être](../../../core_05.040_band_continuity.md#wellbeing), [Sécurité (contrainte)](../../../core_05.040_band_continuity.md#safety-constraint), or Plancher des droits delivery — separate durable constitutional outcomes from proxy throughput.
<a id="proxy-divergence-c"></a>
- **Ce qui doit tenir**
  - A system satisfies **Proxy Divergence** discipline only if proxies stay aligned with constitutionally material reality under full-system conditions — including when incentives or design would otherwise cook the score.
  - **Défaillance primaire :**
    - treating a proxy as decisive when the gap is material;
    - claiming compliance from improved metrics while material outcomes stay deficient;
    - designing indicators that can be satisfied without satisfying the underlying duty; or
    - suppressing evidence that indicators have come detached from reality.
  - **Défaillance secondaire :** using "the metric looks fine" to skip direct evaluation of Plancher des droits, safety, truth, wellbeing, ecological, or agency outcomes while divergence is reasonably observable.
  - **Défaillance tertiaire :** refusing correction after the gap between reported indicators and what sentients actually experience becomes reasonably observable.

<!-- locale: fr -->
<!-- source-file-sha256: 973c9455109ccbe6530c066ba40b2f33546b8447a9d468422828af3fd30c0a7e -->
<!-- canonical-section-sha256: a38727b4d3a430737a251801e72cfb370ed01c71598150acb1dd50143a26e38e -->
<!-- source-title: 3. Overview: The Five Pushes and the Phase-Gate Loop -->
<!-- source-anchor: #3-overview-the-five-pushes-and-the-phase-gate-loop -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="3-overview-the-five-pushes-and-the-phase-gate-loop"></a>
### 3. Vue d’ensemble : les cinq axes et la boucle de contrôle des étapes

<details>
<summary><strong><span style="color: #2563eb;">Traçabilité</span></strong></summary>

- Source: [Article XXXIII](core_04.060_rights_part_g.md#article-xxxiii-adoption-transition-governance-continuity-and-re-baselining) (*Gouvernance, continuité et redéfinition de la référence de transition d’adoption*) et [Article XXV-E](core_04.040_rights_part_e.md#article-xxv-e-recognized-sentients-and-non-territorial-participation) (*Êtres sensibles reconnus et participation non territoriale*).
- À lire avec: [Étape de transition d’adoption](definitions/subcore_03.continuity_adoption_and_transition.md#defo-i1-adoption-transition-gate).

</details>

<br>

*En termes simples : toute transition d’adoption commence dès le premier jour avec des obligations de retenue et une mesure initiale, mène cinq axes parallèles adaptés à la situation réelle de l’adoptant, vérifie les progrès par des étapes contrôlées, utilise des voies de sortie légales si une étape bloque et s’achève lorsque la Charte d’adoption prend le relais.*

Les flèches indiquent de quoi dépend chaque axe. Elles ne signifient pas qu’un axe s’achève avant le suivant : les cinq avancent en parallèle. Le cercle A indique où la voie de sortie revient à **Axe 1** (*Cartographier l’existant hérité*).

```mermaid
flowchart TB
    A2((A))
    Start(["Jour 1 : le document d’adoption entre en vigueur<br/><br/>Les obligations de retenue s’imposent, le registre de transition d’adoption s’ouvre et les mesures initiales sont prises"])

    P1["§4 Axe 1 : Cartographier l’existant hérité<br/><br/>Inventorier les institutions, systèmes, centres de pouvoir, lacunes et interfaces externes existants"]
    P2["§5 Axe 2 : Associer et adapter les qualifications aux rôles constitutionnels<br/><br/>Associer les titres hérités aux rôles constitutionnels avec des validations provisoires, une mise à niveau et des voies hors système hérité"]
    P3["§6 Axe 3 : Créer des institutions publiques constitutionnelles<br/><br/>Mettre en place les bureaux habilitants du chapitre sept, les forums, la supervision, l’audit et la réparation"]
    P5["§8 Axe 5 : Aligner les nouvelles institutions et les nouveaux systèmes dès le premier jour<br/><br/>Aligner toutes les nouvelles institutions, tous les nouveaux systèmes et toutes les extensions matérielles dès le jour 1"]
    P4["§7 Axe 4 : Assurer la transition des institutions et systèmes hérités<br/><br/>Renouveler leurs chartes et les migrer par ordre de priorité sans année d’interruption, avec remédiation des actifs irréparables"]

    Culture["§9 Capacités, main-d’œuvre et préparation civique<br/><br/>Formation des responsables, culture du public et habitudes efficaces de contestation et de signalement"]
    Gate{"§10 Étape vérifiée et contrôle de préparation à l’application"}
    Offramp["Article XXXIII-F : Voie de sortie ou redéfinition de référence<br/><br/>Réparer la vérification défaillante ; ajuster dates ou responsables sans jamais abaisser le socle ni changer la mesure initiale"]
    End(["État stable : publier la Charte d’adoption<br/><br/>Les pouvoirs provisoires expirent et le registre de transition d’adoption est archivé"])
    A1((A))

    M["&nbsp;"]
    A2 ~~~~~ P4
    A2 --> P1
    Start --> P1
    Start ~~~ M
    Start ~~~ M
    Start ~~~ M
    Start ~~~ M
    Start ~~~ M
    Start ~~~ M
    Start ~~~ M
    Start ~~~ M
    Start ~~~ M
    Start --> P2
    Start --> P5
    P1 --> P4
    P1 --> P3
    M ~~~ P3
    P2 --> P3
    P3 --> P4
    P3 --> Culture
    P3 --> P5
    P4 --> Gate
    P4 --> Culture
    P5 --> Culture
    P5 --> Gate
    Culture --> Gate
    Gate -- "Bloqué ou en échec" --> Offramp
    Gate -- "Critères remplis" --> End
    Offramp --> A1

    style Start fill:#1e293b,stroke:#2563eb,color:#ffffff
    style P1 fill:#1e293b,stroke:#16a34a,color:#ffffff
    style P2 fill:#1e293b,stroke:#0f766e,color:#ffffff
    style P3 fill:#1e293b,stroke:#16a34a,color:#ffffff
    style P4 fill:#1e293b,stroke:#16a34a,color:#ffffff
    style P5 fill:#1e293b,stroke:#16a34a,color:#ffffff
    style Culture fill:#1e293b,stroke:#0f766e,color:#ffffff
    style Gate fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Offramp fill:#1e293b,stroke:#9333ea,color:#ffffff
    style End fill:#1e293b,stroke:#2563eb,color:#ffffff
    style A1 fill:#1e293b,stroke:#64748b,color:#ffffff
    style A2 fill:#1e293b,stroke:#64748b,color:#ffffff
    style M fill:none,stroke:none,color:#111111
```

**Échelle selon le type d’adoptant :** les cinq axes ne constituent pas une séquence uniforme ; leur poids dépend de la situation initiale de l’adoptant :

- **Adoptants principalement virtuels et non territoriaux** ([Article XXV-E](core_04.040_rights_part_e.md#article-xxv-e-recognized-sentients-and-non-territorial-participation) (*Êtres sensibles reconnus et participation non territoriale*)) : ils ont souvent peu d’institutions publiques héritées à transférer, donc :
  - **Axe 2** (*Associer et adapter les qualifications aux rôles constitutionnels*), **Axe 3** (*Créer des institutions publiques constitutionnelles*) et **Axe 5** (*Aligner les nouvelles institutions et les nouveaux systèmes dès le premier jour*) portent l’essentiel du travail ; et
  - **Axe 1** (*Cartographier l’existant hérité*) se concentre sur les interfaces et points de friction avec les juridictions extérieures qui n’ont pas adopté la Constitution.
- **Adoptants territoriaux :** les organes juridictionnels, organismes, services collectifs et infrastructures héritées doivent migrer sans interrompre les services essentiels à la survie, donc :
  - **Axe 1** (*Cartographier l’existant hérité*) et **Axe 4** (*Assurer la transition des institutions et systèmes hérités*) assument une lourde charge de travail ; et
  - **Axe 2** (*Associer et adapter les qualifications aux rôles constitutionnels*), **Axe 3** (*Créer des institutions publiques constitutionnelles*) et **Axe 5** (*Aligner les nouvelles institutions et les nouveaux systèmes dès le premier jour*) fonctionnent en parallèle.
- **Adoptants fédérés et partiels :** les régimes membres partagent une partie du travail et effectuent eux-mêmes le reste :
  - **coordination entre régimes membres :** les normes communes de qualification de **Axe 2** (*Associer et adapter les qualifications aux rôles constitutionnels*) et les institutions publiques communes de **Axe 3** (*Créer des institutions publiques constitutionnelles*) ; et
  - **travail de chaque membre :** sa propre migration selon **Axe 1** (*Cartographier l’existant hérité*) et **Axe 4** (*Assurer la transition des institutions et systèmes hérités*).

<!-- locale: fr -->
<!-- source-file-sha256: 47e37bcba9b846239888f7457311d86ae850169f089ab54968e71675b0a4c4dd -->
<!-- canonical-section-sha256: 437eade4d508ba33838b3a5709c04d491f139b8c40673647d874a98662d6afa0 -->
<!-- source-title: 3.7 The Process at a Glance -->
<!-- source-anchor: #37-the-process-at-a-glance -->
<!-- translation-status: AI-assisted, unreviewed -->
<!-- translation-tool: Claude Sonnet, 2026-12-31; checked against the English by a separate Claude Sonnet pass -->

#### 3.7 Le processus en un coup d’œil

Le schéma suit une Partie exploitante depuis la question de savoir si elle a une importance substantielle pour autrui, en passant par la publication de sa Charte de système ou de sa Charte institutionnelle, jusqu’à son maintien à jour. Si un problème n’est pas réglé dans le délai de résolution, le processus des chartes le renvoie à un examen qui est traité hors du présent chapitre. Les sections qui suivent celle-ci expliquent chaque étape dans le même ordre.

<details>
<summary><strong><span style="color: #2563eb;">Guide de lecture (non contraignant) : comment lire le schéma</span></strong></summary>

> En termes simples : personne n’accorde une Charte de système ni une Charte institutionnelle, et nul n’a besoin d’une permission pour se constituer. Une Partie dotée d’une charte dont l’activité a une importance substantielle pour autrui publie ce qu’elle déclare avoir l’autorité de faire et qui occupe chaque siège, et les titulaires de ses fonctions clés sont contrôlés. Un titulaire qui échoue est remplacé, ou la cause est corrigée, et la Partie dotée d’une charte continue. Si le manquement n’est toujours pas corrigé à la fin du délai de résolution, un forum peut examiner la Partie dotée d’une charte, en commençant par la mesure la plus légère qui protège les autres. Obliger la Partie dotée d’une charte à se réduire en deçà de la Classe L, ou la dissoudre, n’intervient que si des mesures plus légères échouent. Une Partie dotée d’une charte dissoute ne peut pas réapparaître tant que le verrou qui la vise reste en vigueur.
>
> Les flèches pleines indiquent le parcours principal. Les flèches en pointillés indiquent les exceptions et les relais, avec la mention de la section qui les établit. Les cases à double barre latérale relèvent d’un autre chapitre ou du texte d’application incorporé. Le schéma n’ajoute aucun devoir, siège ou rubrique, et aucune de ses étapes n’est un octroi de permission.

</details>

<br>

```mermaid
flowchart TB
    Q{"§3 Ce que vous faites pourrait-il toucher autrui de manière substantielle ?<br/>(Classe L ou supérieure)"}
    C["§5, §6 Publier sa Charte de système ou<br/>sa Charte institutionnelle<br/><br/>Finalité, limites, qui s’y fie,<br/>qui la modifie, qui occupe chaque siège"]
    H["§7 Publier la déclaration sur les titulaires des fonctions<br/><br/>Qui occupe les fonctions clés, qui contrôle<br/>leurs titulaires, comment ceux-ci sont récompensés"]
    K["§9 La tenir exacte<br/><br/>Réexaminer selon le calendrier<br/>Corriger toute discordance au grand jour"]
    X[["Chapitre 8 — Certification d’alignement<br/><br/>Confronte la portée au fonctionnement réel<br/><br/>Hors du présent chapitre"]]
    P["Classe P : une Charte de système ou<br/>une Charte institutionnelle est facultative<br/><br/>La publier ne crée aucun devoir<br/>au titre du présent chapitre<br/><br/>§4 Vous n’avez besoin de la permission de personne pour commencer"]
    D{"§7 Le contrôle de création est-il réussi ?"}
    F["§8 Un titulaire échoue au contrôle de création<br/><br/>Corriger le manquement, et non la Partie dotée d’une charte :<br/>remplacer le titulaire, ou corriger la cause<br/>Un délai court pour répondre,<br/>un plus long pour résoudre"]
    W{"§8 Le délai de résolution est-il encore ouvert ?"}
    R[["Sous-chapitre 12-C — Examen structurel<br/><br/>Seul un forum décide<br/>La mesure la plus légère qui protège les autres<br/><br/>Sous-chapitre du Chapitre 12"]]
    E[["Sous-chapitre 12-C — Réduire en deçà de la Classe L, ou dissoudre<br/><br/>La dissolution seulement en dernier recours<br/>§7.5 Une Partie dotée d’une charte dissoute ne peut<br/>pas réapparaître tant que le verrou reste en vigueur<br/><br/>Sous-chapitre du Chapitre 12"]]
    Q -->|"Oui"| C
    Q -->|"Non"| P
    P -.->|"Devient substantielle, ou affirme sa conformité — §3"| C
    C --> H
    H --> D
    D -->|"Oui"| K
    D -.->|"Non"| F
    F --> W
    W -.->|"Oui : résolu, nouveau contrôle"| D
    W -.->|"Non : toujours pas résolu — §8.7"| R
    R -.->|"Les mesures moindres échouent"| E
    K -.->|"§9"| X
    style Q fill:#1e293b,stroke:#2563eb,color:#ffffff
    style C fill:#1e293b,stroke:#2563eb,color:#ffffff
    style H fill:#1e293b,stroke:#db2777,color:#ffffff
    style K fill:#1e293b,stroke:#2563eb,color:#ffffff
    style X fill:#1e293b,stroke:#16a34a,color:#ffffff
    style P fill:#1e293b,stroke:#64748b,color:#ffffff
    style D fill:#1e293b,stroke:#db2777,color:#ffffff
    style F fill:#1e293b,stroke:#db2777,color:#ffffff
    style W fill:#1e293b,stroke:#db2777,color:#ffffff
    style R fill:#1e293b,stroke:#16a34a,color:#ffffff
    style E fill:#1e293b,stroke:#16a34a,color:#ffffff
```

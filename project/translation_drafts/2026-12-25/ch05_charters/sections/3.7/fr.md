<!-- locale: fr -->
<!-- source-file-sha256: 12b5f535466e3c1c5e2ebf2af9154889d3d47c89cfde218fdb504301e8c1000c -->
<!-- canonical-section-sha256: 437eade4d508ba33838b3a5709c04d491f139b8c40673647d874a98662d6afa0 -->
<!-- source-title: 3.7 The Process at a Glance -->
<!-- source-anchor: #37-the-process-at-a-glance -->
<!-- translation-status: AI-assisted, unreviewed -->

#### 3.7 Vue d’ensemble du processus

Le diagramme suit une Partie exploitante : il commence par déterminer si son activité a un effet matériel sur autrui, puis montre la publication de sa Charte de système ou de sa Charte institutionnelle et la manière de la maintenir à jour. Si un problème n’est pas réglé dans le délai de résolution, le processus de charte renvoie à un examen régi en dehors du présent chapitre. Les sections qui suivent expliquent chaque étape dans le même ordre.

<details>
<summary><strong><span style="color: #2563eb;">Guide de lecture (non normatif) : lire le diagramme</span></strong></summary>

> En termes simples : personne n’accorde une Charte de système ou une Charte institutionnelle, et personne n’a besoin d’autorisation pour se constituer. Une Partie titulaire d’une charte dont l’activité a un effet matériel sur autrui publie ce qu’elle affirme être autorisée à faire et indique qui occupe chaque siège ; les titulaires des charges principales font l’objet d’un contrôle. Si un titulaire échoue, il est remplacé ou la cause de l’échec est corrigée, et la Partie poursuit ses activités. Si l’échec n’est toujours pas corrigé à la fin du délai de résolution, un forum peut examiner la Partie titulaire d’une charte en commençant par la mesure la moins contraignante qui protège autrui. La réduire au-dessous de la classe L ou la dissoudre n’intervient que si les mesures moins contraignantes échouent. Une Partie titulaire d’une charte dissoute ne peut pas revenir tant que le verrou qui la vise reste en vigueur.
>
> Les flèches pleines indiquent le parcours principal. Les flèches pointillées indiquent les exceptions et renvois, avec la section correspondante. Les cases à double bordure relèvent d’un autre chapitre ou du texte de mise en œuvre incorporé. Le diagramme n’ajoute aucune obligation, aucun siège ni aucun champ, et aucune étape ne constitue une autorisation.

</details>

<br>

```mermaid
flowchart TB
    Q{"§3 Votre activité pourrait-elle avoir un effet matériel sur autrui?<br/>(classe L ou supérieure)"}
    C["§5, §6 Publier la Charte de système ou<br/>la Charte institutionnelle<br/><br/>Objet, limites, personnes qui s’y fient,<br/>qui la modifie, qui occupe chaque siège"]
    H["§7 Publier la déclaration sur les titulaires de charge<br/><br/>Qui occupe les charges principales, qui les contrôle,<br/>comment ces personnes sont rémunérées"]
    K["§9 La maintenir exacte<br/><br/>Révision selon le calendrier<br/>Corriger ouvertement toute discordance"]
    X[["Chapitre Huit — Certification d’alignement<br/><br/>Compare la portée à l’opération réelle<br/><br/>Hors de ce chapitre"]]
    P["Classe P : Charte de système ou<br/>Charte institutionnelle facultative<br/><br/>La publication ne crée aucune obligation<br/>au titre du présent chapitre<br/><br/>§4 Le droit de se constituer sans autorisation"]
    D{"§7 Le contrôle de formation est-il concluant?"}
    F["§8 Échec d’un titulaire au contrôle de formation<br/><br/>Corriger l’échec, pas la Partie titulaire d’une charte :<br/>remplacer le titulaire ou corriger la cause<br/>Un délai bref pour répondre,<br/>un délai plus long pour résoudre"]
    W{"§8 Le délai de résolution court-il encore?"}
    R[["Sous-noyau 12-C — Examen structurel<br/><br/>Seul un forum décide<br/>Mesure la plus légère protégeant autrui<br/><br/>Sous-noyau du chapitre douze"]]
    E[["Sous-noyau 12-C — Réduire sous la classe L ou dissoudre<br/><br/>Dissolution en dernier recours<br/>§8.5 Une partie dissoute ne revient pas tant que le verrou demeure<br/><br/>Sous-noyau du chapitre douze"]]
    Q -->|"Oui"| C
    Q -->|"Non"| P
    P -.->|"Devient matériel ou affirme sa conformité — §3"| C
    C --> H
    H --> D
    D -->|"Oui"| K
    D -.->|"Non"| F
    F --> W
    W -.->|"Oui : corrigé, nouveau contrôle"| D
    W -.->|"Non : toujours non résolu — §8.7"| R
    R -.->|"Échec des mesures moins contraignantes"| E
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

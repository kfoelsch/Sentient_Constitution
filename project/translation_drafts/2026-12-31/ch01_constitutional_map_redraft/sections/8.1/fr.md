<!-- locale: fr -->
<!-- source-file-sha256: 9b20f6ff0b63a0c5a7948d5ac2f5c2eabdf9ba553d1d91dcb2619d9d538be604 -->
<!-- canonical-section-sha256: 95cd0cf785e74fbfefe99ddcef9fe66a284980ed9810d707c23c44f03c43ee84 -->
<!-- source-title: 8.1 Process Map -->
<!-- source-anchor: #81-process-map -->
<!-- translation-status: AI-assisted, unreviewed -->
<!-- translation-tool: Claude Sonnet, 2027-01-01; checked against the English by a separate Claude Sonnet pass -->

#### 8.1 Carte des processus

```mermaid
flowchart TB
    D["Chapitre 6<br/><br/>Indépendance fonctionnelle<br/>et séparation des tâches"]
    H["Chapitre 5<br/><br/>Chartes de système et<br/>chartes institutionnelles"]
    S["Chapitre 8<br/><br/>Certification d’alignement de système"]
    I["Chapitre 9<br/><br/>Certification d’alignement institutionnel"]
    subgraph Q["Chapitre 10 · Dossiers de statut et mesure"]
        direction LR
        E["Preuves sur la conduite ou les résultats<br/><br/>Vérifiées selon les Sous-chapitres 3-A à 3-C"]
        C["Dossier de contribution<br/><br/>et mesure"]
        V["Dossier de violation<br/><br/>et mesure"]
    end
    subgraph N["Chapitres 10 à 13 · effets du statut"]
        direction LR
        U["Reconnaissance, récompenses,<br/><br/>habilitations de compétence"]
        R["Verrous de statut,<br/><br/>correction et réparation"]
    end
    M["Chapitre 14<br/><br/>Examen des inconduites anticonstitutionnelles"]
    L["Chapitre 12<br/><br/>Verrou de confiance pour inconduite anticonstitutionnelle"]
    F["Forums des Chapitres 15 et 16<br/><br/>Supervision, contestation et examen en temps utile"]
    X["Chapitres 18 et 19<br/><br/>Exécution : mise en œuvre des ordonnances contraignantes,<br/>exécution spéciale dans certaines limites"]
    D -.->|sépare l’autorité dans la carte des sièges publiée| H
    H -->|publie la portée et les sièges de l’institution| I
    H -->|publie la portée et les sièges pour la certification| S
    D -.->|sépare l’autorité à chaque étape| I
    D -.->|sépare l’autorité à chaque étape| E
    D -.->|sépare l’autorité à chaque étape| F
    C --> U
    V --> R
    M -->|désignation définitive seulement| L
    V -->|constat admissible<br/>et allégation| M
    S -->|preuves substantielles de certification| E
    I -->|preuves substantielles de certification| E
    E -->|contribution vérifiée| C
    E -->|violation vérifiée| V
    F -.->|supervise toutes les étapes| E
    F -.->|supervise la certification institutionnelle| I
    R -->|effets définitifs exécutés| X
    L -->|verrou exécuté| X
    F -->|ordonnances et résultats| X
    F -.->|examine l’exécution| X
    style H fill:#1e293b,stroke:#2563eb,color:#ffffff
    style D fill:#1e293b,stroke:#2563eb,color:#ffffff
    style S fill:#1e293b,stroke:#16a34a,color:#ffffff
    style I fill:#1e293b,stroke:#16a34a,color:#ffffff
    style E fill:#1e293b,stroke:#64748b,color:#ffffff
    style C fill:#1e293b,stroke:#db2777,color:#ffffff
    style V fill:#1e293b,stroke:#db2777,color:#ffffff
    style U fill:#1e293b,stroke:#9333ea,color:#ffffff
    style R fill:#1e293b,stroke:#9333ea,color:#ffffff
    style M fill:#1e293b,stroke:#db2777,color:#ffffff
    style L fill:#1e293b,stroke:#9333ea,color:#ffffff
    style F fill:#1e293b,stroke:#ea580c,color:#ffffff
    style X fill:#1e293b,stroke:#ea580c,color:#ffffff
```

La chaîne reste un seul processus constitutionnel parce que chaque étape transmet à la suivante un résultat défini et susceptible d’examen. Elle reste constitutionnellement encadrée parce que :

- la [**Tétrade constitutionnelle**](core_00.000_preamble.md#constitutional-tetrad) exige que chaque étape reste participative, supervisée, soumise à la reddition de comptes et accomplie en temps utile ;
- les [**Deux objectifs constitutionnels**](core_00.000_preamble.md#two-constitutional-aims) exigent que le processus serve à la fois l’**Épanouissement** et la **Continuité** ; et
- les Socles des droits interdisent à toute étape de restreindre, de contourner ou de vider de leur substance les protections non négociables.

Ensemble, ces règles transforment les devoirs constitutionnels en dossiers et en décisions que les êtres sentients peuvent vérifier, contester, corriger et sur lesquels ils peuvent compter dans la pratique, et pas seulement sur le papier.

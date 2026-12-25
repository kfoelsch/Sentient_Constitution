<!-- locale: fr -->
<!-- source-file-sha256: 9afd6b9242c04da1b47bbc495a89a8182bc279127cc66e6f36f213d09c10ed8d -->
<!-- canonical-section-sha256: 956091932ba81e6dd83089699f2b7e6f1da9dedcc5a4c74e5fb77276db16738f -->
<!-- source-title: 7.1 How the Bodies Connect -->
<!-- source-anchor: #71-how-the-bodies-connect -->
<!-- translation-status: AI-assisted, unreviewed -->

#### 7.1 Relations entre organismes

Le tableau présente les bureaux en six groupes. Une ligne entre deux groupes indique que leurs bureaux collaborent étroitement selon leurs sous-noyaux et son libellé indique ce qui circule principalement entre eux. Les liens plus faibles, tels que ceux des finances vers les bureaux d'information et techniques, sont omis. Les liens propres à chaque bureau figurent sous *Travaille avec* dans [§7.3 Les bureaux](#73-the-offices). Le tableau aide à lire, les sous-noyaux et les entrées du §7.2 (*Les familles de forums*) et du §7.3 (*Les bureaux*) font foi.

```mermaid
flowchart TB
    subgraph SV["Services aux êtres sensibles"]
        A["Bureau électoral"]
        K["Bureau public de la création et de l’invention"]
        V["Bureau public de l’éducation"]
        O["Bureau public consulaire et des traités"]
        L["Bureau public des recours et de la restauration"]
    end
    subgraph IS["Services d’information"]
        D["Bureau de l’information publique"]
        I["Bureau de la divulgation publique"]
        F["Bureau de la sécurité publique"]
        X["Bureau public du renseignement"]
    end
    subgraph GO["Gouvernance et surveillance"]
        C["Bureau de la tutelle publique"]
        B["Bureau des politiques publiques"]
        G["Bureau de l’audit public"]
        M["Bureau public de soutien"]
        W["Bureau de révision des pouvoirs exceptionnels"]
    end
    subgraph FI["Finances"]
        H["Bureau des impôts publics"]
        N["Bureau de la compensation publique"]
        R["Bureau des marchés publics"]
        U["Bureau public des réserves"]
    end
    subgraph TE["Technique"]
        E["Bureau des risques publics"]
        J["Bureau d’évaluation de la recherche publique"]
        T["Bureau public d’évaluation des causes profondes"]
        S["Bureau des normes publiques"]
        Y["Bureau de la santé publique"]
    end
    subgraph IE["Infrastructures et écologie"]
        P["Bureau public des infrastructures"]
        Q["Bureau public de l’écologie"]
    end
    GO ---|"priorités et évaluations"| SV
    GO ---|"mesures pour les décisions"| IS
    GO ---|"preuves pour les décisions"| TE
    GO ---|"plans et priorités"| IE
    FI ---|"rémunération, personnel et prévisions"| GO
    FI ---|"financement et contrats"| IE
    IS ---|"listes, registres et données de résultats"| SV
    IS ---|"données et preuves"| TE
    SV ---|"preuves et normes"| TE
    IE ---|"normes et preuves"| TE
```

Trois bureaux servent tous les organismes, aussi le tableau ne trace pas leurs liens avec chacun.

- **Audit :** le Bureau public d'audit vérifie les chiffres de chaque organisme selon le §4 (*Financement protégé*) et le §5 (*Capacité d'urgence et surcroît de charge*).
- **Réserve :** le Bureau public de réserve détient la réserve de chaque organisme selon le §4.2 (*La réserve*).
- **Appui :** le Bureau public d'appui suit les effectifs de chaque organisme et lui prête du personnel formé selon le §5.4 (*Personnel en cas de surcroît*).

Le Bureau public des impôts paie le plancher de financement de chaque organisme, et le Bureau public d'évaluation des causes profondes peut diriger l'analyse de toute défaillance d'un organisme.

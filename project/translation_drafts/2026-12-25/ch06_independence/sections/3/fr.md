<!-- locale: fr -->
<!-- source-file-sha256: 98d8ee26b96fa0925607c6109c8a1fd87e67d37e6685cd93db6e244364c81778 -->
<!-- canonical-section-sha256: 5c5bdf482880c3642b97f0cb7c99fb45a906f093f4f52214fec573c182b82634 -->
<!-- source-title: 3. Four-Seat Constitutional Requirement -->
<!-- source-anchor: #3-four-seat-constitutional-requirement -->
<!-- translation-status: AI-assisted, unreviewed -->

### 3. Exigence constitutionnelle de quatre sièges

<details>
<summary><strong><span style="color: #2563eb;">Tracer</span></strong></summary>

- En amont: [§1](#1-purpose-role-and-scope); [2.050 §17.3](core_02.050_governance_incentive_application.md#173-separation-of-duties); [2.040 §16.1](core_02.040_stewardship_capacity_principles.md#161-shared-stewardship-standard).
- En aval: [§4](#4-independence-conflict-and-control-lines) à travers [§10](#10-relationship-to-later-processes); [S6-A §6](subcore_06.010_constitutional_lanes.md#6-seat-catalog--process-role-archetypes-and-operational-boundaries) (*Catalogue de sièges — archétypes de processus-rôle et limites opérationnelles*).
- Lire avec : [§7](#7-proportional-scaling-and-merged-hosting) pour le seul chemin d’hébergement fusionné autorisé.

</details>

<br>

*En termes simples : tout acte matériellement contraignant a quatre tâches : demander ou agir, vérifier, tenir le procès-verbal officiel et entendre la contestation. Les emplois restent distincts même lorsqu'une petite organisation est autorisée à en placer une paire autorisée dans un même bureau.*

<details>
<summary><strong><span style="color: #2563eb;">Guidage du lecteur (non opérationnel) : carte à quatre places</span></strong></summary>

> Le contenu suivant est **conseils au lecteur uniquement**. Il n’ajoute, ne supprime ou ne restreint aucune obligation contraignante ailleurs dans ce chapitre ou dans d’autres chapitres.
>
> **Lecteur de carte (non opérationnel).** Ce diagramme montre les quatre sièges et un cycle de vie typique d'un enregistrement. Il n'ajoute pas un cinquième siège de mise en œuvre, n'exige pas qu'un examen soit terminé avant chaque action, ni ne modifie les règles opérationnelles de cette section et des §§3 à 6.

</details>

<br>

```mermaid
flowchart TB
    subgraph Scope["Portée et matérialité"]
        direction LR
        A["Décision importante<br/><br/>ou acte officiel"]
        H["Mêmes règles de séparation<br/><br/>pour les intendants sensibles et IA"]
        M["Plus de préjudice potentiel, de dépendance<br/><br/>ou de portée nécessite une séparation plus forte"]
        A --> M
        H --> M
    end
    X["Le siège initiateur ne peut pas vérifier son propre acte ;<br/><br/>le vérificateur ne peut pas non plus garder le dossier<br/>ou entendre la contestation"]
    Map["Carte des rôles de la Charte<br/><br/>attribue les sièges pour cet acte"]
    subgraph Seats["Quatre sièges principaux"]
        direction TB
        I["Siège initiateur<br/><br/>Demander, proposer, exploiter,<br/>réclamer ou commencer l'acte"]
        V["Siège de vérification ou d’autorisation<br/><br/>Vérifier les preuves et l'autorité ;<br/>autoriser, conditionner ou refuser"]
        E["Siège de consignation<br/><br/>Inscrire, gérer les versions, conserver<br/>et publier le dossier officiel"]
        C["Siège de contestation<br/><br/>Recevoir et examiner une contestation ;<br/>corriger, limiter ou acheminer"]
        I -.->|cycle de vie typique d’un dossier| V
        V -.->|autorisation| E
        E -.-> C
        Z["                                  "]
    end
    Act["Mettre en œuvre ou appliquer<br/><br/>la décision autorisée"]
    M --> X
    X --> Map
    Map --> I
    Map --> V
    Map --> E
    Map --> C
    E -.->|portée enregistrée| Act
    C -.->|résultat confirmé ou corrigé| Act
    style A fill:#1e293b,stroke:#64748b,color:#ffffff
    style H fill:#1e293b,stroke:#0f766e,color:#ffffff
    style M fill:#1e293b,stroke:#64748b,color:#ffffff
    style X fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Map fill:#1e293b,stroke:#2563eb,color:#ffffff
    style I fill:#1e293b,stroke:#64748b,color:#ffffff
    style V fill:#1e293b,stroke:#ea580c,color:#ffffff
    style E fill:#1e293b,stroke:#2563eb,color:#ffffff
    style C fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Act fill:#1e293b,stroke:#9333ea,color:#ffffff
    style Z fill:none,stroke:none
```

Les flèches en pointillés à l'intérieur du groupe de sièges montrent un cycle de vie typique d’un enregistrement. Les flèches vers la mise en œuvre sont des liens de traçabilité, et non une séquence d'attente de révision obligatoire.

Chaque acte matériellement contraignant comporte quatre sièges fonctionnellement distincts. Le chapitre cinq fournit leurs significations canoniques ; cette section indique les règles de placement et d'incompatibilité entre processus :

1. **[Siège initial](definitions/subcore_03.accountability_governance_architecture.md#defa-s32-initiating-seat)** — demande, propose, opère, revendique ou commence de toute autre manière l'acte.
2. **[Siège de vérification ou d’autorisation](definitions/subcore_03.accountability_governance_architecture.md#defa-s39-verify-or-authorize-seat)** — vérifie les preuves et l'autorité par rapport à la norme en vigueur et vérifie, autorise, refuse ou conditionne l'acte.
3. **[Siège de consignation](definitions/subcore_03.accountability_governance_architecture.md#defa-s37-record-seat)** — saisit, versions, conserve, conserve et publie le [Dossier d'acte](definitions/subcore_03.accountability_governance_architecture.md#defa-s34-materially-binding-act-record) de ce que le siège de vérification ou d'autorisation a déterminé.
4. **[Siège de contestation](definitions/subcore_03.accountability_governance_architecture.md#defa-s31-contest-seat)** — reçoit et examine une contestation, ordonne des corrections ou des limites lorsque cela est autorisé, et achemine tout problème hors de son autorité.

Ces sièges s’appliquent aussi bien aux intendants humains qu’aux intendants de l’IA. Si un système exécute un acte, le signe, puis utilise son propre journal comme preuve, il occupe simultanément les postes d'initiation, de vérification et d'enregistrement. L'automatisation du processus ne rend pas le contrôle indépendant.

Les combinaisons suivantes sont interdites sur un même acte :

- le siège initiateur ne doit pas vérifier ou autoriser son propre acte ;
- le siège de vérification ou d'autorisation ne doit pas détenir le siège d'enregistrement ;
- le siège de vérification ou d'autorisation ne doit pas détenir le siège de concours ; et
- L’exploitant d’un système ne doit pas vérifier ni autoriser un acte concernant ce système, ni l’autorité de gouvernance d’une institution un acte concernant cette institution.

Les chapitres ultérieurs ou le texte de mise en œuvre incorporé peuvent interdire des appariements supplémentaires pour un processus particulier. Ils ne peuvent pas autoriser un appariement interdit ici.

L’exigence de séparation des fonctions s’applique à toutes les classes et se satisfait au moyen des quatre sièges. La question qui varie selon la classe est de savoir si ces sièges peuvent être fusionnés ou confiés à un même titulaire. Pour une institution ou un système opérant dans le périmètre de :

<!-- locale: fr -->
<!-- source-file-sha256: 9b20f6ff0b63a0c5a7948d5ac2f5c2eabdf9ba553d1d91dcb2619d9d538be604 -->
<!-- canonical-section-sha256: 90b409206c7ecbd02e51d16c0b9e078f9cbf124fc92429573d98835f771618b5 -->
<!-- source-title: 7.1 Four-Seat Separation Map -->
<!-- source-anchor: #71-four-seat-separation-map -->
<!-- translation-status: AI-assisted, unreviewed -->
<!-- translation-tool: Claude Sonnet, 2027-01-01; checked against the English by a separate Claude Sonnet pass -->

#### 7.1 Carte de la séparation entre les quatre sièges

Chaque **acte substantiellement contraignant** doit respecter les garanties suivantes, applicables au même acte :

- Le siège d’initiative ne doit ni vérifier ni autoriser son propre acte.
- Le siège de vérification ou d’autorisation ne doit pas assurer la conservation officielle des dossiers de l’acte.
- Le siège de vérification ou d’autorisation ne doit pas examiner une contestation de l’acte.
- Les sièges de vérification ou d’autorisation et d’examen des contestations doivent être en dehors de la [Ligne de contrôle substantiel](z_subcore_definitions/subcore_03.accountability_governance_architecture.md#defa-s48-material-control-line) du siège d’initiative.

<details>
<summary><strong><span style="color: #2563eb;">Guide de lecture (non contraignant) : carte de la séparation entre les quatre sièges</span></strong></summary>

> Cette carte montre les quatre fonctions et le parcours type d’un acte et de son Dossier d’acte. Elle n’ajoute pas de cinquième siège, ne prescrit pas de séquence universelle et ne modifie pas les règles du Chapitre 6 sur l’indépendance, le regroupement proportionné des sièges, l’action d’urgence ou l’acheminement des contestations.

</details>

<br>

```mermaid
flowchart TB
    I["Siège d’initiative<br/><br/>Demande, propose, exploite,<br/>revendique ou engage l’acte"]
    V["Siège de vérification ou d’autorisation<br/><br/>Contrôle les preuves et l’autorité ;<br/>vérifie, autorise, refuse ou pose des conditions"]
    R["Siège de conservation officielle des dossiers<br/><br/>Inscrit, modifie, préserve<br/>et publie le Dossier d’acte"]
    C["Siège d’examen des contestations<br/><br/>Reçoit et examine les contestations ;<br/>corrige, limite ou achemine"]
    I -->|acte ou demande| V
    V -->|décision| R
    R -->|le dossier officiel appuie| C
    C -->|résultat de l’examen| R
    style I fill:#1e293b,stroke:#64748b,color:#ffffff
    style V fill:#1e293b,stroke:#ea580c,color:#ffffff
    style R fill:#1e293b,stroke:#2563eb,color:#ffffff
    style C fill:#1e293b,stroke:#9333ea,color:#ffffff
```

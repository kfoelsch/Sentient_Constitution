<!-- locale: fr -->
<!-- source-file-sha256: 98d8ee26b96fa0925607c6109c8a1fd87e67d37e6685cd93db6e244364c81778 -->
<!-- canonical-section-sha256: b527f769d2dd92470028e69b4febce9dbc6a6e5e63adc6953a281ae7e81157e9 -->
<!-- source-title: 9. Act Records and Attributable Handoffs -->
<!-- source-anchor: #9-act-records-and-attributable-handoffs -->
<!-- translation-status: AI-assisted, unreviewed -->

### 9. Enregistrements d'actes et transferts attribuables

<a id="9-act-records-and-attributable-handoffs"></a>

<details>
<summary><strong><span style="color: #2563eb;">Tracer</span></strong></summary>

- Amont:
  - [§3](#3-four-seat-constitutional-requirement) – [§8](#8-emergency-and-urgent-action);
  - [Acte matériellement contraignant](definitions/subcore_03.accountability_governance_architecture.md#defa-s34-materially-binding-act-record);
  - [Action attribuable](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s12-attributable-action);
  - [Intégrité de l'attribution](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s13-attribution-integrity);
  - [Intégrité du registre](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s118-record-integrity).
- Aval: [CS-19.305 §10 action attribuable inspectable](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-103-inspectable-attributable-action); [S6-A §6 — règles communes des sièges](subcore_06.010_constitutional_lanes.md#ci-46-shared-seat-rules); §9; [`materially_binding_act_record.schema.json`](implementation/schemas/materially_binding_act_record.schema.json) (*forme de base vérifiable par machine, soutien du processus sans seconde définition*).
- À lire avec: [§5 Acheminement au mauvais siège](#5-wrong-seat-routing); [S3-C §7](subcore_03.030_burden_traceability_verification.md#7-compliance-evidence-standard).
</details>

*En termes simples : chaque acte matériellement contraignant comporte un compte rendu d'acte indiquant ce qui s'est passé, qui a occupé chaque siège, ce qui a été décidé et où se déroule la contestation.*

Chaque acte matériellement contraignant doit disposer d’un [Registre de l’acte matériellement contraignant](definitions/subcore_03.accountability_governance_architecture.md#defa-s34-materially-binding-act-record) (**Registre de l’acte**) identifiable. L’Registre de l’acte peut figurer dans un seul dossier officiel propre au processus applicable ou dans un ensemble lié de dossiers officiels attribuables et préservant l’intégrité. Aucun document en double distinct n’est requis si le dossier officiel existant ou l’ensemble lié identifie clairement tous les éléments exigés, en conserve les liens et l’historique des versions, et demeure accessible par la voie officielle autorisée.

Le dossier d’acte doit identifier, au minimum :

- une identité stable du dossier, sa version actuelle et les horodatages substantiels de création et de modification ;
- l’acte, son périmètre matériel, son statut et l’autorité qui le régit ;
- le siège initiateur, son titulaire et son autorité ;
- le siège de vérification ou d’autorisation, son titulaire, la norme applicable, la décision, les conditions ou motifs substantiels et l’heure de la décision ;
- le siège de tenue des dossiers, son titulaire, l’autorité de conservation et la version enregistrée ;
- le siège de contestation ou la voie publiée de contestation, ainsi que l’état actuel de la contestation ou de la correction ;
- chaque délégation, récusation, substitution, fusion autorisée ou dérogation d’urgence ; et
- les preuves et liens de dossier substantiels, transmissions, refus, conditions, objections non résolues, échéances, versions remplacées et corrections nécessaires pour reconstituer l’acte.

Un processus peut exiger davantage que ce minimum, par exemple des champs supplémentaires ou plus stricts adaptés à son type de travail. Il ne peut omettre ni contredire aucun des éléments ci-dessus, ni conserver le dossier sous une forme qui ne permettrait plus de reconstituer l’acte.

Les règles légitimes de protection de la vie privée, de confidentialité et de sécurité déterminent qui peut consulter les éléments protégés et comment ils sont partagés. Elles ne justifient jamais l’effacement de la trace officielle ni sa mise hors d’usage lorsqu’une personne chargée d’un examen et dûment autorisée en a besoin pour vérifier l’acte, le contester, le corriger ou demander réparation.

Les journaux indiquent qui a fait quoi, mais ne prouvent pas à eux seuls que l’action était valide. Un journal, une signature, une trace de modèle, une liste de contrôle ou une attestation créée par l’être sentient ou le système qui a effectué l’action n’a qu’un rôle limité :

- Ces éléments peuvent constituer des preuves ou être liés à l’Registre de l’acte.
- Ils ne peuvent remplacer ni un examen et une décision indépendants, ni l’Registre de l’acte officiel lui-même.

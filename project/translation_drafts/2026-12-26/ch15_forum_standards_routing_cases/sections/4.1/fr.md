<!-- locale: fr -->
<!-- source-file-sha256: 3ca93385c98973ad0937b9f3687c546ba3b1fc7f99528dd5be9e2054ba65b239 -->
<!-- canonical-section-sha256: 3d9323847c78b6c8bcccffded4d11b5b4930408983dd7d2f0c859621f415249a -->
<!-- source-title: 4.1 Dispute Sequencing -->
<!-- source-anchor: #41-dispute-sequencing -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="41-dispute-sequencing"></a>

#### 4.1 Séquençage des litiges

<a id="dispute-sequencing"></a>
Au sein d’un système, d’une institution ou d’un domaine décisionnel déjà autorisé, un litige ordinaire suit deux étapes :

- Il suit d’abord la voie publiée de [Participation des parties prenantes au système](definitions/subcore_03.participation_collective_choice_and_association.md#defp-s6-stakeholder-status-and-weight) pour les contestations et la procédure régulière.
- Ce chapitre oriente l’affaire vers le forum correspondant à son enjeu principal, selon la **section 4**, lorsque cette voie :
  - laisse le résultat contesté ;
  - n’existe pas ;
  - est capturée ; ou
  - ne peut légalement accorder la réparation nécessaire.

Trois règles empêchent cette séquence de devenir un moyen de retard :

- Les forums d’**Intégrité**, des **Domaines de forums techniques**, d’**Environnement** et **constitutionnels** dirigent par défaut lorsque leur domaine est l’enjeu principal. C’est l’ordre normal de la séquence.
- Une procédure interne inachevée, l’étiquette d’« épuisement » ou l’affirmation qu’un examen interne manque ne doivent pas retarder ces orientations, évincer leur décision au fond ni épuiser les délais de l’**article XXX-C** (*Résolution en temps utile et socle anti-retard*).
- L’accès direct reste ouvert si l’attente menace substantiellement les droits, les preuves, l’indépendance ou une voie pratique de restauration de ce qui a été perdu.

```mermaid
flowchart TB
  dispute[Différend ordinaire dans un système déjà autorisé]
  challengePath[["Voie publiée de contestation de la participation au système des parties prenantes<br/><br/>Hors de ce chapitre"]]
  stillOpen["Toujours contestée, absente, captée ou incapable d’accorder réparation"]
  route[Le Chapitre Quinze oriente selon l’enjeu principal]
  lead["Famille chef de file : Sentiente, Technique, Institutionnelle, Environnementale, Intégrité ou Constitutionnelle"]
  direct["Accès direct si le retard compromet les droits, les preuves, l’indépendance ou la restauration"]
  dispute -.-> challengePath
  challengePath -.-> stillOpen
  stillOpen --> route
  route --> lead
  dispute --> direct
  direct --> route
  style dispute fill:#1e293b,stroke:#64748b,color:#ffffff
  style challengePath fill:#1e293b,stroke:#0f766e,color:#ffffff
  style stillOpen fill:#1e293b,stroke:#ea580c,color:#ffffff
  style route fill:#1e293b,stroke:#ea580c,color:#ffffff
  style lead fill:#1e293b,stroke:#ea580c,color:#ffffff
  style direct fill:#1e293b,stroke:#ea580c,color:#ffffff
```

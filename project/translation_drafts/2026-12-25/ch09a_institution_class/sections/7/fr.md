<!-- locale: fr -->
<!-- source-file-sha256: 0001dd51af3c357b0519d7ab8810c05abf9dd7ea2016bd9f60feb22237e1f736 -->
<!-- canonical-section-sha256: a686d21444e1130e07582b33ecc13d581031abe1cb4b0ac01f8ffcd8685f7af0 -->
<!-- source-title: 7. Stewardship Criticality Levels -->
<!-- source-anchor: #7-stewardship-criticality-levels -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="7-stewardship-criticality-levels"></a>
### 7. Niveaux de criticité de gestion responsable

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- En amont: [§6 Classification comme responsable de la gestion](#6-classification-as-steward).
- À lire avec: [CS-20.305](corpus_systems/cs_20.305_critical_system_stewardship.md#cs-20305-critical-system-stewardship) (*Gestion responsable des systèmes critiques*).

</details>

<br>

*En termes simples : trois niveaux, CSS-A à CSS-C, sont déterminés par la dépendance envers le responsable et la gravité de sa défaillance. Le niveau fixe l’exigence des obligations de CS-20.305 (*Gestion responsable des systèmes critiques*).*

La gestion doit refléter le risque, l’impact du système et la dépendance. Son niveau fixe l’ampleur et l’intensité des obligations de [CS-20.305 — Gestion responsable des systèmes critiques](corpus_systems/cs_20.305_critical_system_stewardship.md#cs-20305-critical-system-stewardship).

- **CSS-A (Critique pour le système) :** le responsable satisfait l’une de ces conditions :
  - Il est une dépendance irremplaçable ou presque pour l’exploitation, la restauration ou la gouvernance de classe A.
  - Sa défaillance produirait dans le délai requis des conditions affectant la survie ou entraînant l’effondrement du système.
- **CSS-B (Criticité élevée) :** le responsable satisfait l’une de ces conditions :
  - Il est un composant matériel à forte dépendance pour l’exploitation, la restauration ou la gouvernance de classe B.
  - Sa défaillance provoquerait une perturbation étendue, systémique ou interdomaines sans perte immédiate des conditions de survie.
- **CSS-C (Criticité modérée) :** le responsable exploite un système ou une dépendance de classe C admis selon [§6 Classification comme responsable de la gestion](#6-classification-as-steward) (classe C conditionnelle), avec des effets significatifs de coordination ou de dépendance.
  - **Délai de restauration :** à ce niveau, la substitution ou la restauration reste réalisable sous **14 jours**, limite externe du niveau B dans [Chapitre dix-sept §5 Résolution en temps utile, niveaux de matérialité et discipline anti-retard](core_17.000_forum_families_escalation_timeliness_support.md#urgency-classification-and-time-scale) (*Classification de l’urgence et échelle temporelle*).

Si la même organisation affecte aussi la classe A ou B, la classe affectée la plus élevée prévaut selon [CS-20.305 §13 Modulation des obligations](corpus_systems/cs_20.305_critical_system_stewardship.md#cs-20305-4-scaling-obligations). Une organisation ne peut être maintenue à CSS-C pour éviter un niveau supérieur.

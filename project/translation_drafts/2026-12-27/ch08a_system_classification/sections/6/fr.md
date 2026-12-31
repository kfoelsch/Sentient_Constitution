<!-- locale: fr -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: cd5004d6eeced6eb0529e0d9eab0dc032b31411090b71645e3626f161081f0e9 -->
<!-- source-title: 6. Dependency Types (Dep-A–P) -->
<!-- source-anchor: #6-dependency-types-dep-ap -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="6-dependency-types-dep-ap"></a>
### 6. Types de dépendance (Dep-A–P)

<details>
<summary><strong><span style="color: #2563eb;">Références</span></strong></summary>

- En amont : [Évaluation de certification de l’alignement du système du Sous-noyau 8-B](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation).
- À lire avec : [Dossier de classification du système](definitions/subcore_03.continuity_system_certification.md#defc-s83-system-classification-record).

</details>

<br>

*En termes simples : la classe indique l’importance des enjeux du système. Le type de dépendance indique à quel point les autres en dépendent et combien il est difficile de le remplacer. Consignez les deux.*

Chaque système reçoit un ou plusieurs de ces types de dépendance :

| Type de dépendance | Comment les autres en dépendent | Peuvent-ils le remplacer ? |
|-----------------|-----------------------|----------------------|
| <a id="dep-a-absolute-dependency"></a>**Dep-A — Dépendance absolue** | Sa perte supprime les conditions de survie immédiatement ou presque | Non : aucun repli, aucune redondance ni substitution viable dans des délais **pertinents pour la survie** |
| <a id="dep-b-operational-dependency"></a>**Dep-B — Dépendance opérationnelle** | Ils en ont besoin pour fonctionner **normalement** | Oui, dans les délais pertinents pour la survie |
| <a id="dep-c-broad-dependency"></a>**Dep-C — Dépendance étendue** | Il façonne substantiellement la coordination, les interactions ou les résultats entre participants ou systèmes, ou des populations, organisations ou systèmes plus vastes en dépendent de façon **étendue et durable** de cette manière | Il façonne substantiellement la coordination, les interactions ou les résultats entre participants ou systèmes, ou des populations, organisations ou systèmes plus vastes en dépendent de façon **étendue et durable**
| <a id="dep-l-limited-dependency"></a>**Dep-L — Dépendance limitée** | Ils n’en dépendent que dans des contextes **délimités** contextes | Ils n’en dépendent que dans des contextes **délimités**
| <a id="dep-p-no-meaningful-external-dependency"></a>**Dep-P — Aucune dépendance externe significative** | Personne n’en dépend au-delà d’une unité privée ou de participants volontaires | Aucun remplacement n’est nécessaire |

Déterminez et consignez le type de dépendance ainsi :

- **Retenez la dépendance la plus forte constatée :** examinez les conditions normales, dégradées et adversariales. Incluez la dépendance passant par des chaînes, issue de systèmes agissant ensemble ou cumulée entre de nombreux systèmes.
- **Consignez-le avec la classe du système :** le [Dossier de classification du système](definitions/subcore_03.continuity_system_certification.md#defc-s83-system-classification-record) doit indiquer les deux. Les lettres coïncident souvent, mais un résultat ne remplace jamais l’autre. Par exemple, un très grand fabricant peut être de Classe A par son seul risque, tandis que ses acheteurs ne dépendent de lui qu’au niveau Dep-L.
- **Où il intervient :** le type de dépendance aide à déterminer qui est responsable d’un système critique ([Sous-noyau 9-A §6 Classification comme responsable](subcore_09.010_institution_class_evaluation_items.md#6-classification-as-steward)) et si un composant peut être soumis à des devoirs plus légers ([CS-8.305 §7 Gouvernance, divulgation et contestation de la classification](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-7-classification-governance-disclosure-and-challenge)).

<!-- locale: fr -->
<!-- source-file-sha256: 793dfaff056a615cfa29887cc99f091b61a61d9cceb31a209616769c519a5359 -->
<!-- canonical-section-sha256: 6a4328fcc3cf4480f6006d74a796281ddd7c9678a7fb0d3cd8a72152541692af -->
<!-- source-title: 5.2 Class B: Critical, High-Dependency, Systemically Significant Systems -->
<!-- source-anchor: #52-class-b-critical-high-dependency-systemically-significant-systems -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="52-class-b-critical-high-dependency-systemically-significant-systems"></a>
#### 5.2 Classe B : systèmes critiques à forte dépendance et importance systémique

*En termes simples : les dépendants ne peuvent conserver leur fonction essentielle sans ce système, mais sa défaillance ne fait pas perdre immédiatement les conditions de survie et son remplacement reste possible dans un délai pertinent. Les devoirs restent stricts et sont validés en continu. Un système contribuant à un danger existentiel relève aussi de cette classe si le désastre exige une autre défaillance distincte et qu’une garantie indépendante peut l’arrêter à temps.*

Les systèmes de Classe B sont généralement des infrastructures, couches de contrôle ou de routage, ou points d’accès dont d’autres dépendent à l’échelle d’une société, d’une nation ou de plusieurs domaines. Ils peuvent régir l’accès aux infrastructures critiques ou services essentiels sans déterminer seuls la disponibilité des ressources vitales. Leurs défaillances peuvent se propager tout en restant maîtrisables ou récupérables dans les délais pertinents pour la survie, mais des défaillances combinées ou non atténuées peuvent devenir critiques. Le seul risque peut aussi placer un système en Classe B, même sans dépendants.

**Classe B — seuil** (au moins Classe B par une seule voie)
- **Voie du risque :** le LEQU annuel à risque atteint la bande de Classe B de [§4.1 Ligne de risque](#41-risk-line)
- **Voie du risque existentiel :** le système contribue substantiellement à un [Risque existentiel](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk) **crédible**, même si le résultat est improbable (pour le stress environnemental, voir [§4.1 Ligne de risque](#41-risk-line)). Il reste en Classe B, hors de la Classe A, uniquement si toutes ces conditions tiennent pour chaque voie causale :
  - **Une autre défaillance est nécessaire :** le résultat exige aussi au moins une défaillance indépendante du système qui ne découlerait pas de sa propre défaillance
  - **Une garantie indépendante peut l’arrêter :** une garantie hors du contrôle de la Partie opératrice a démontré sa capacité à arrêter le résultat avant que le dommage soit irréversible. Si elle est perdue ou si son efficacité ne peut plus être démontrée, le système relève de la Classe A
  - **Évaluation conjointe :** les deux points restent vrais lorsque les systèmes sous contrôle commun, ou susceptibles de tomber en panne pour la même cause, sont évalués comme un seul
  - **Preuve par la Partie opératrice :** il lui incombe de démontrer tout cela et, en cas de doute, le système relève de la Classe A
- **Voie de dépendance** (toutes les conditions sont requises) :
  - Il est requis pour le fonctionnement **normal** des dépendants
  - La défaillance ne cause **pas** à elle seule la perte **immédiate** des conditions de survie
  - Peut être atténué, contourné, rétabli ou remplacé dans les délais pertinents pour la survie en cas d’incident, même avec perturbation, dégradation ou coût importants
  - Les dépendants **ne peuvent pas** maintenir leur **fonction essentielle** (même dégradée) sans lui

Configurations typiques des systèmes de Classe B :

- **Son rôle :**
  - ils permettent, facilitent ou soutiennent les systèmes essentiels à la survie ou d’autres infrastructures sans constituer un chemin temporel critique dont la défaillance causerait seule la perte immédiate de vies sensibles
  - ils sont **nécessaires sur le plan opérationnel** en conditions normales pour le fonctionnement, la coordination ou l’accessibilité efficaces des systèmes critiques
- **Sa défaillance :**
  - les défaillances **se propagent indirectement** par les chaînes de dépendance
  - les dépendants **ne peuvent pas** maintenir leur fonction essentielle, même en mode dégradé ou moins efficace ; cela inclut la dégradation opérationnelle générale qui perturbe la coordination, la fonctionnalité ou la fiabilité de plusieurs systèmes ou domaines

**Pas Classe B si :**

- le risque est inférieur à la Classe B, les dépendants peuvent continuer en configuration dégradée ou alternative et le système ne contribue pas substantiellement à un [Risque existentiel](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk) crédible → **C**
- chemin essentiel à la survie sans substitut, ou [Risque existentiel](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk) crédible satisfaisant la voie du risque existentiel de [§5.1 Classe A](#51-class-a-survival-critical-foundational-and-irreplaceable-systems) → **A**

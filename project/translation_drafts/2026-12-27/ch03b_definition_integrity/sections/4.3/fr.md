<!-- locale: fr -->
<!-- source-file-sha256: 15a7e92382b88b6159715d30894d454a258aa980001d7db48cad7407bbd0a5e0 -->
<!-- canonical-section-sha256: 7eb9960c01c63723d0ae3d87f9ca6f3207a986b2f485b1651cfdd238d65a3cb6 -->
<!-- source-title: 4.3 Cross-System Interaction Integrity Constraint -->
<!-- source-anchor: #43-cross-system-interaction-integrity-constraint -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="43-cross-system-interaction-integrity-constraint"></a>
#### 4.3 Contrainte d’intégrité des interactions entre systèmes

*En termes simples : un système est jugé avec ceux dont il dépend et qu’il affecte. Reporter un préjudice sur un autre système ne le fait pas disparaître.*

Les systèmes sont évalués comme parties du système fonctionnel plus large où ils opèrent. L’évaluation inclut les dépendances en amont, les effets en aval et les voies d’interaction lorsqu’ils sont matériellement pertinents. Les définitions s’appliquent aux systèmes en interaction lorsque celle-ci affecte matériellement les résultats régis.

Un système est non conforme lorsque
- son comportement combiné à celui d’autres systèmes produit des résultats violant une définition applicable ;
- il externalise des effets vers d’autres systèmes, populations ou environnements pour préserver sa conformité locale ;
- ses limites servent à exclure des effets d’interaction matériellement pertinents.

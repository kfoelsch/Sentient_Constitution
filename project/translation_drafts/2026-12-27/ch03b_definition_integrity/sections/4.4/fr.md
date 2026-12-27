<!-- locale: fr -->
<!-- source-file-sha256: 15a7e92382b88b6159715d30894d454a258aa980001d7db48cad7407bbd0a5e0 -->
<!-- canonical-section-sha256: f47733d72db11017543471df41b00a02ff7531e2811640daa0d5b9e9b2a39e63 -->
<!-- source-title: 4.4 Temporal Integrity and Continuity Constraint -->
<!-- source-anchor: #44-temporal-integrity-and-continuity-constraint -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="44-temporal-integrity-and-continuity-constraint"></a>
#### 4.4 Contrainte d’intégrité temporelle et de continuité

*En termes simples : la conformité doit durer. Réussir une fois ou à une étape de la vie du système ne suffit pas.*

Tous les composants doivent être satisfaits en continu dans les conditions fonctionnelles complètes tout au long du cycle de vie du système.

La conformité doit durer, y compris lors des mises à jour, changements de version, réentraînements, reconfigurations et changements de contexte de déploiement.

Un système est non conforme lorsque
- il ne démontre la conformité qu’à un instant ou sous observation limitée ;
- ses changements dégradent ou invalident des composants auparavant satisfaits ;
- la conformité se fragmente entre étapes de sorte qu’aucune ne satisfait tous les composants en conditions complètes.

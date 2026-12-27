<!-- locale: fr -->
<!-- source-file-sha256: a166ae6e7dc53ff1dc159432f5a65da9ffcf1532b9b29862f5c47e1f49f6811f -->
<!-- canonical-section-sha256: 04d338aee393204ba1d843c74aab944e4821bc6879f6d7dd653411596bc2eec0 -->
<!-- source-title: 4.2 Weakening Defeats a Definition -->
<!-- source-anchor: #42-weakening-defeats-a-definition -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="42-weakening-defeats-a-definition"></a>
#### 4.2 Affaiblir fait échouer une définition

Cette section règle la construction et la lecture des définitions. Le [sous-noyau 3-B §3 Intégrité des définitions et contraintes contre l’évasion](subcore_03.020_definition_integrity.md#3-definition-integrity-and-anti-evasion-constraints) et le [§4 Non-conformité selon le comportement observable du système](subcore_03.020_definition_integrity.md#4-non-compliance-from-observable-system-behavior) déterminent si un système a manqué à une définition en pratique et quels schémas d’évasion comptent.

Une définition n’est pas satisfaite si sa construction, sa lecture ou son application permet de satisfaire une partie tout en
- sapant, contournant ou contredisant une autre ;
- produisant des résultats qui ne satisferaient pas son sens complet, son évaluation et ses exigences réelles lorsque le système fonctionne en entier ;
- ne permettant de réussir qu’en partie, pour certains cas ou bajo ciertas condiciones qui ne résistent pas aux conditions effectivement exigées.

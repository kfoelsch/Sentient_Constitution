<!-- locale: fr -->
<!-- source-file-sha256: dfa46f4b26fe27ebe63d0d38e6cc56560a0ed7f7d8c49cdafa02d1c212c4f11b -->
<!-- canonical-section-sha256: 1707defbfaeff64b36dcb78cbb241bc4c38aa52b37083742eab61a898766ebb5 -->
<!-- source-title: Article XIX-B: Progressive Deployment and Reversibility -->
<!-- source-anchor: #article-xix-b-progressive-deployment-and-reversibility -->
<!-- translation-status: AI-assisted, unreviewed -->

#### Article XIX-B : Déploiement progressif et réversibilité
<details><summary><strong><span style="color: #2563eb;">Traçabilité</span></strong></summary>

- En amont : Principes : Chapitre Deux
  - [§4 Sécurité](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [§12.1 Principes fondamentaux d’arbitrage](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles), et
  - [Sous-core 8-B §4 Évaluation de certification du système entier](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4) par
  - [Sous-core 8-B §6 Évaluations du socle des droits et des domaines](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations).
</details>
<details><summary><strong><span style="color: #2563eb;">Définitions (O · M · A · C)</span></strong></summary>
- [Réversibilité](definitions/safety_resilience_emergency.md#defc-s64-reversibility) · [O](definitions/safety_resilience_emergency.md#defc-s64-reversibility) · [M](definitions/safety_resilience_emergency.md#reversibility-constitutional-a) · [A](definitions/safety_resilience_emergency.md#reversibility-constitutional-a) · [C](definitions/safety_resilience_emergency.md#reversibility-constitutional-c)
- [Risque](definitions/safety_resilience_emergency.md#defc-s65-risk) · [O](definitions/safety_resilience_emergency.md#defc-s65-risk) · [M](definitions/safety_resilience_emergency.md#risk-a) · [A](definitions/safety_resilience_emergency.md#risk-a) · [C](definitions/safety_resilience_emergency.md#risk-c)
- [Proportionnalité](definitions/harm_and_proportionality.md#defa-i7-proportionality) · [O](definitions/harm_and_proportionality.md#defa-i7-proportionality) · [M](definitions/harm_and_proportionality.md#proportionality-a) · [A](definitions/harm_and_proportionality.md#proportionality-a) · [C](definitions/harm_and_proportionality.md#proportionality-c)
</details>
<br>
*En termes simples : les systèmes importants doivent déployer les changements par étapes, consigner chaque étape et garder un moyen de revenir en arrière. Les petits systèmes locaux peuvent changer souvent et d’un seul coup, à condition d’en informer les participants, de pouvoir annuler rapidement les mauvais changements et de ne pas leur faire perdre sans avertissement ce qu’ils ont acquis. Si un retour complet est impossible, il faut prévoir de contenir le préjudice ou de compenser la perte.*

Pour les systèmes de **classe A, classe B et classe C**, tout changement qui élargit l’impact du système ou accroît la dépendance à son égard doit avancer par étapes consignées. Chaque étape doit être justifiée et documentée, respecter **[CS-4.345 — Cycle de vie du système](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle)**, et inclure, dans la mesure du possible, un moyen de revenir en arrière et de contenir le changement.

- **Changements fréquents (classe L) :** Un système de classe L peut publier souvent des changements — même quotidiennement — sans déploiement par étapes, à condition que :
  - les participants soient informés des changements qui les touchent matériellement — dans leurs possibilités, leurs biens ou les règles qui régissent leur activité — au plus tard à leur entrée en vigueur (un journal public des changements suffit généralement) ;
  - un changement défectueux puisse être annulé ou corrigé rapidement ;
  - un changement ne retire pas sans préavis ni possibilité de contestation ce que les participants ont gagné ou constitué — progrès, statut, objets de valeur ou réputation ; et
  - tout changement qui ferait dépasser au système son périmètre limité ou rendrait les participants dépendants d’une manière difficile à quitter entraîne une réévaluation de sa classe selon **CS-8.305** (*Mécanismes de classification des systèmes*) et **Sous-core 8-A** (*Classification des systèmes*). Jusqu’à la fin de cet examen, le changement suit les règles de la classe supérieure.
- **Moyens de revenir en arrière (toutes les classes) :** Les systèmes doivent pouvoir remédier au préjudice, proportionnellement au dommage qu’ils pourraient causer. Ces moyens comprennent :
  - l’annulation du déploiement ;
  - le confinement ; et
  - le rétablissement ou l’indemnisation des pertes, si un retour complet est impossible.
  Pour un système de classe L, conserver la version précédente ou une sauvegarde restaurable suffit souvent.
- **Quand une publication peut rendre la réparation impossible (toutes les classes) :** Si une publication risque de causer un [préjudice irréversible](definitions/harm_and_proportionality.md#defa16-irreversible-harm) ou d’empêcher définitivement le rétablissement du Socle des droits ou d’une autre exigence constitutionnelle, elle ne peut avoir lieu sans précautions renforcées avant publication — démontrer la nécessité, expliquer pourquoi aucune option réversible ne fonctionne et indiquer les garanties qui contiennent le risque — et sans communiquer les motifs écrits aux parties prenantes concernées avant la publication, conformément à [Chapitre Deux §12.1](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles) (*Principes fondamentaux d’arbitrage*) et à la [Réversibilité](definitions/safety_resilience_emergency.md#defc-s64-reversibility) du Chapitre Trois.

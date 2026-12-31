<!-- locale: fr -->
<!-- source-file-sha256: 2e1deda505202884eea0ad25d47223b2cbb1ce8dcb3d3b5e52d5fc9025b50335 -->
<!-- canonical-section-sha256: cc1984599987e19a85a16dcb3c3c6e78b2eea8999086e0e1e3747c3879268692 -->
<!-- source-title: Article XVII-F: Resilience and Self-Healing Baseline -->
<!-- source-anchor: #article-xvii-f-resilience-and-self-healing-baseline -->
<!-- translation-status: AI-assisted, unreviewed -->

#### Article XVII-F : Socle de résilience et d’autoréparation

<details>
<summary><strong><span style="color: #2563eb;">Traçabilité</span></strong></summary>

- [§4 Sécurité](core_02.000_values_principles.md#4-safety-harm-constraint)
- [§5 Vérité](core_02.000_values_principles.md#5-truth-epistemic-integrity-constraint)
- [§6](core_02.000_values_principles.md#6-trust-and-trustworthiness-coordination-integrity)
- [§10](core_02.010_values_principles_continuity_aim.md#10-resilience-and-self-healing-design)
- [Chapter Two §12.3](core_02.020_interaction_interpretation.md#123-minimization-of-avoidable-burden)
- [Subcore 8-B](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation)
- [Subcore 8-B](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations)

</details>

<details>
<summary><strong><span style="color: #2563eb;">Définitions (O · M · A · C)</span></strong></summary>

- [Auto-réparation](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s68-self-healing) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s68-self-healing) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#self-healing-constitutional-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#self-healing-constitutional-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#self-healing-constitutional-c)
- [Réversibilité](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-c)
- [Cascading Failure](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#cascading-failure-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#cascading-failure-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#cascading-failure-c)
- [Auditabilité](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [O](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [M](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [A](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [C](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-c)
- [contestabilité](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [O](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [M](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [A](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [C](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-c)
- [Avoidable Burden](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s21-avoidable-burden) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s21-avoidable-burden) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#avoidable-burden-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#avoidable-burden-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#avoidable-burden-c)

</details>

<details>
<summary><strong><span style="color: #2563eb;">Mise en œuvre non normative</span></strong></summary>

- [System Lifecycle](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle)
- [Adaptive Sustainability and Ecosystem Resilience](corpus_systems/cs_04.325_adaptive_sustainability_ecosystem_resilience.md#cs-4325-adaptive-sustainability-and-ecosystem-resilience)
- [Decentralized Continuity and Partition Resilience](corpus_systems/cs_04.330_decentralized_continuity_partition_resilience.md#cs-4330-decentralized-continuity-and-partition-resilience)

</details>

<br>

<br>

*En termes simples : lorsqu’un incident survient, un système doit le détecter, empêcher la propagation des dommages et se rétablir. Mais l’« autoréparation » ne peut jamais servir à dissimuler la défaillance, à retirer discrètement des droits ou à éviter de rechercher la cause de la panne. Si le système ne sait pas si une réparation fonctionnera, il devrait s’arrêter en sécurité plutôt que de faire une supposition.*

Le présent Article établit le socle de rétablissement, de la détection à la résolution de la cause profonde :

- **Exigence :** tout système visé par le présent Article doit pouvoir se rétablir après une défaillance. Plus son impact, la dépendance d’autrui et son niveau de risque sont élevés, plus sa capacité de rétablissement doit être forte. Cela découle du [**§10 Conception résiliente et autoréparatrice**](core_02.010_values_principles_continuity_aim.md#10-resilience-and-self-healing-design) du **II** et de l’[**Autoréparation**](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s68-self-healing) du **III**.
- **Détecter les problèmes à temps :** le système doit détecter les défauts, ralentissements, pannes partielles et violations des limites constitutionnelles assez tôt et de façon assez visible pour respecter la norme de tenue de dossier de l’**Article XVIII-A** (*Auditabilité et éléments de preuve observables*) ([Auditabilité](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability)). Cela s’applique au processus de rétablissement lui-même, et non uniquement au fonctionnement normal.
- **Contenir les dommages :** le rétablissement doit limiter la propagation d’une défaillance. Pendant le rétablissement, le système ne doit pas :
  - propager la défaillance à d’autres composants ou systèmes (voir [Défaillance en cascade](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure)) ;
  - modifier les données stockées, identifiants, obligations ou paramètres appartenant aux sentients, aux exploitants ou à d’autres systèmes **hors** de la zone qu’il a déclarée défaillante et en réparation ;
    - la seule exception est une modification consignée et traçable jusqu’à son auteur au titre de l’**Article XVIII-A** (*Auditabilité et éléments de preuve observables*) ([Auditabilité](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) et qui, si d’autres sont concrètement affectés, s’accompagne d’un avis, d’une autorisation ou d’un transfert proportionné qu’ils peuvent contester, conformément au **IV** ;
  - étendre ses propres pouvoirs — autorisations, accès ou éventail d’actions possibles — au-delà de ce dont il disposait avant la défaillance.
- **En cas d’incertitude, échouer en sécurité :** s’il n’est pas clair qu’une réparation automatique fonctionnera, le système doit s’arrêter en sécurité, isoler le problème (le mettre en quarantaine) ou transférer le contrôle de manière ordonnée, plutôt que de tenter une réparation fondée sur une simple supposition. Si les autres options se valent, la plus facile à annuler l’emporte selon la préférence de [Réversibilité](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) de l’**Article XXI-B** (*Auditabilité, contestation et préférence pour la réversibilité*).
- **Aucune dissimulation :** le rétablissement automatique ne doit ni masquer, ni effacer, ni retarder les éléments nécessaires pour déterminer les causes de la défaillance au titre de l’**Article XXI** (*Analyse des causes profondes et réponse adaptative*).
  - Chaque action, tentative de rétablissement et tentative interrompue ou bloquée doit être consignée au titre de l’**Article XVIII-A** (*Auditabilité et éléments de preuve observables*) et peut être contestée (voir [Possibilité de contestation](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability)).
- **Droits préservés en mode dégradé :** lorsqu’un système fonctionne en mode dégradé ou de secours, il doit toujours protéger le Seuil de droits du **IV**. S’il ne le peut pas, il doit signaler ouvertement le problème au niveau supérieur plutôt que de réduire discrètement ces protections.
  - Affaiblir discrètement les protections du Seuil de droits au nom de l’« autoréparation » viole la présente Constitution. Ces cas relèvent de l’**Article XVII-C** (*Interdiction de la confiance illusoire et de la dépendance trompeuse*) et de l’**Article XXXIII** (*Gouvernance de transition, continuité et rétablissement des bases*) (gouvernance de transition).
- **Limites applicables aux systèmes qui agissent seuls :** lorsqu’un système à forte autonomie se répare, l’**Article XVII-E** (*Systèmes à forte autonomie et intégrité des processus médiés par des outils*) s’applique.
  - Le pouvoir de rétablissement ne peut jamais servir à contourner le droit de quiconque de contester (voir [Possibilité de contestation](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability)), les contestations prévues à l’**Article XVII-A** (*Socle de fiabilité et de confiance*) ou les contrôles indépendants prévus à l’**Article XVIII** (*Audit, transparence et vérification indépendante*).
- **Un contournement n’est pas une réparation :** si le rétablissement automatique remet le système en marche alors qu’un défaut connu subsiste, le statut du système est provisoire et non définitif. Il doit conserver :
  - une obligation ouverte de rechercher la cause profonde au titre de l’**Article XXI** (*Analyse des causes profondes et réponse adaptative*) ;
  - un calendrier divulgué de correction prévue du défaut au titre de l’**Article XVIII-A** (*Auditabilité et éléments de preuve observables*).
- **Aucun retard sans fin :** réduire la charge de travail des exploitants (voir [Charge évitable](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s21-avoidable-burden) et [II §12.3](core_02.020_interaction_interpretation.md#123-minimization-of-avoidable-burden)) ne peut justifier de reporter indéfiniment la correction de défauts ayant un effet concret sur la sécurité ou le Seuil de droits.

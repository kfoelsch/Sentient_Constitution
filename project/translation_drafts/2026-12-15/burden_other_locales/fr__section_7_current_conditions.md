<!-- Current §7 source-backed condition updates. Combine with the historical evidence fields and existing prose; Trace and complete integration remain open. AI-assisted, unreviewed. -->

- Montrer la conformité en fonctionnement réel
  - démontrer la conformité à 3-A et 3-B dans la portée et les conditions d’évaluation requises, avec les artefacts de traçabilité conformes selon §4 et l’observabilité selon §5
  - être produites et évaluées dans des conditions représentatives du comportement, du fonctionnement et de l’impact réels du système
- Être assez solide pour être utilisée
  - observable et vérifiable
  - complète par rapport au périmètre requis
  - maintenue dans le temps
  - assez rigoureuse selon l’impact, la dépendance et le risque pour résister à l’audit indépendant et aux tests contradictoires
  - validation indépendante lorsqu’elle est raisonnablement réalisable, absence justifiée selon la proportionnalité
- Suivre les règles connexes
  - respecter les contraintes de §6 sur la production, la divulgation et la vérification des preuves, y compris le traitement cryptographique et par type d’information lorsque pertinent
  - si des valeurs ou contraintes constitutionnelles sont en conflit dans la même évaluation, rester cohérent avec [Chapitre Deux §12](../../../../core_02.020_interaction_interpretation.md#12-constitutional-collision-resolution-process)
  - Pour les affirmations empiriques, prédictives ou causales importantes pour la conformité, la classification ou la gouvernance, refléter l’intégrité scientifique de façon proportionnée:
    - méthodes testables ou examinables
    - hypothèses et limites documentées
    - ne pas supprimer les résultats nuls ou réplications échouées pertinents pour les décisions
    - conclusions révisables à la lumière de nouvelles preuves

si le système ne satisfait pas une définition requise ou une de ses parties selon [3-A §4.1](../../../../subcore_03.010_definition_structure.md#41-core-integrity-conditions), ou est non conforme selon [3-B §4](../../../../subcore_03.020_definition_integrity.md#4-non-compliance-from-observable-system-behavior), toute prétention de conformité qui en dépend dans ce sous-noyau échoue aussi

Si l’incertitude empêche de démontrer définitivement la conformité de composants de définition matériellement pertinents, appliquer [3-B §4.5](../../../../subcore_03.020_definition_integrity.md#45-uncertainty-integrity-and-non-exploitation-constraint). Si la charge de la preuve n’est pas satisfaite, le statut par défaut est **non conforme**.

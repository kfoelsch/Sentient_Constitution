<!-- locale: fr -->
<!-- source-file-sha256: ea3ce70528b6d8db718f2ce4c6bca991fdab472eb8a8f2fb1c765ff72c228267 -->
<!-- canonical-section-sha256: ecdc83e2485612641a66dfe42562ec91496ad617813b8b6a1ac918ac34bc0ec1 -->
<!-- source-title: 4.1.4 Scope of Restoration and Recurrence-Persistence Locks -->
<!-- source-anchor: #414-scope-of-restoration-and-recurrence-persistence-locks -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="414-scope-of-restoration-and-recurrence-persistence-locks"></a>

##### 4.1.4 Portée de la restauration et restrictions pour récurrence persistante

La restauration ne signifie ni pardon automatique, ni effacement des dossiers, ni compensation par les contributions. Une réalisation partielle ne peut justifier un verrou plus étroit que si la protection restante suffit. Une réparation achevée ne supprime pas le besoin de prévention. Si le même préjudice ou schéma se répète de façon vérifiée après réparation, ou si un risque vérifié de répétition demeure, un verrou général peut être établi ou maintenu selon [§3.2 Prévention — Verrous généraux de statut](core_12.000_violation_consequences.md#32-prevention--general-standing-locks) (verrou de persistance de la récurrence). Ce n’est pas un type distinct et il doit satisfaire à [§4 Conception et mise en œuvre des verrous](core_12.000_violation_consequences.md#4-lock-design-and-enforcement). Les règles spéciales de restauration des verrous de Service des forums, de Participation des parties prenantes, d’Autorité institutionnelle et de Confiance anticonstitutionnelle prévalent sur cette règle générale. Le verrou de Réformation par dissolution suit la règle de permanence de [§4.2 Verrous permanents](#42-permanent-locks).

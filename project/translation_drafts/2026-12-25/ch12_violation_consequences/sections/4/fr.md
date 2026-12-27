<!-- locale: fr -->
<!-- source-file-sha256: b5166b1289bd69d91101d500cb22be6ee31cdc7f3e65b222304233414d40f4a1 -->
<!-- canonical-section-sha256: e2334b840932aaa43af226a0f3f4faf8268ffd67d138c8bb678a2e6f8200e52e -->
<!-- source-title: 4. Lock Design and Enforcement -->
<!-- source-anchor: #4-lock-design-and-enforcement -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="4-lock-design-and-enforcement"></a>
### 4. Conception et application des verrous

*En termes simples : lorsqu’un verrou est nécessaire selon [§3.2 Prévention — Verrous généraux de statut](#32-prevention--general-standing-locks), cette section explique sa conception et son application : comment le spécifier, le calibrer, le rendre visible et réexaminable, quels verrous spéciaux sont obligatoires et quelles règles spéciales modifient la portée ou la procédure. Elle ne rouvre pas la mesure du chapitre Dix (Évaluation du statut) et ne permet pas à la contribution de compenser un verrou.*

Concevoir un verrou dans cet ordre :

- **Spécifier le verrou :**
  - Indiquer à quoi il se rattache ([§4.1 Définition et rattachement](#41-definition-and-attachment)).
  - Ne pas lui donner plus de portée que le risque ne l’exige ([§4.2 Proportionnalité et calibrage](#42-proportionality-and-calibration)).
  - Rendre les termes visibles et maintenir une voie de réexamen ([§4.3 Visibilité du registre et escalade](#43-record-visibility-and-escalation)).
- **Appliquer les règles spéciales :**
  - Appliquer les règles spéciales de violation qui déterminent ce rattachement ([§4.4 Règles spéciales relatives aux violations](#44-special-violation-rules)).
  - Appliquer les verrous spéciaux obligatoires avec les mêmes champs de rattachement ([§4.5 Verrous spéciaux](#45-special-locks)).
- **Traiter séparément une suspension provisoire :**
  - Une suspension provisoire n’est pas un verrou et doit rester séparée de tout cela ([§4.6 Suspensions provisoires et verrous](#46-interim-holds-and-locks)).

**La contribution ne compense pas un verrou :**

- **Aide antérieure :**
  - L’aide passée n’annule pas un préjudice vérifié, ne dispense pas de réparation et n’ouvre pas une voie contrôlée verrouillée.
  - Cette règle de non-compensation figure dans [Sous-noyau 10-B §4.4 Registres de statut liés et lien sans compensation](subcore_10.020_standing_assessment.md#44-linked-standing-records-and-no-offset-bridge) et s’applique ici.
  - L’aide après la violation peut valoir restitution selon [§3.1.2 Réparation](#312-remedy), et seulement là.
- **Où la contribution est traitée :**
  - [§3 Violation, correction et prévention](#3-violation-correction-and-prevention) indique déjà que la contribution ne décide pas des verrous.
  - Ce que la contribution peut faire est traité dans [§3 Conséquences de la contribution](core_11.000_contribution_consequences.md#3-contribution-consequences) et [§4 Restauration et réévaluation](core_13.000_final_effect_restoration_enforcement.md#4-restoration-and-reassessment).

<!-- Unreviewed §8 implementation interop note. Source SHA-256 45c4c1db697f17a9772f6de875d31e09db26627b07d47e7778709a526a9aa1c8. -->

**Implementation interop note**

Ce composant soutient l’interopérabilité et les catégories opérantes de ce fichier sans créer de système parallèle.

Les champs lisibles par machine (sub_tier, sub_tier_display et associés) figurent dans CH06_NINE_SLOT_STANDING_SCALE.md et ch06_nine_slot_constants.json. La carte des quatre bandes aide l’interopérabilité et n’ajoute pas de colonne de bande principale au tableau 2.

LEQU_CALIBRATION_REFERENCE.md contient une méthode et des exemples d’attribution, y compris pour les êtres sensibles pondérés, les points d’état sauvegardé et l’absence de mortalité fixe. Ils ne remplacent pas les seuils et la règle proportionnelle du §8, n’attribuent pas de registre réel et ne décident pas qui compte.

La mise en œuvre adoptée peut publier des estimations LEQU et des libellés de présentation à clés. Ils ne doivent pas remplacer les seuils et la règle du §8 ou les garanties de désignation du chapitre Quatorze sauf modification documentaire conforme.

[CH06_NINE_SLOT_STANDING_SCALE.md](../../../../implementation/CH06_NINE_SLOT_STANDING_SCALE.md) · [ch06_nine_slot_constants.json](../../../../implementation/ch06_nine_slot_constants.json) · [LEQU_CALIBRATION_REFERENCE.md](../../../../implementation/LEQU_CALIBRATION_REFERENCE.md)

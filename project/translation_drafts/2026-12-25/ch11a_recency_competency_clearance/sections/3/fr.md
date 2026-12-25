<!-- locale: fr -->
<!-- source-file-sha256: a65cee7fa5f3886c663598e35f2f2561e5b6ab90cadc4ed5ee58dd8c35b1412f -->
<!-- canonical-section-sha256: 21430df235f14377e105dfac7d5fe3414b3a68a07d208e7a622a2bdf4b3e67fd -->
<!-- source-title: 3. Currentness Calculation -->
<!-- source-anchor: #3-currentness-calculation -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="3-currentness-calculation"></a>
### 3. Calcul de l’actualité

<details>
<summary><strong><span style="color: #2563eb;">Traçabilité</span></strong></summary>

- En amont : [Chapitre Onze §3.1 Récence et actualité](core_11.000_contribution_consequences.md#31-recency-and-currentness).
- À lire avec : [Sous-noyau 10-E §3 Contenu des registres de statut utilisés](subcore_10.050_integration_record_processing_order.md#3-contents-of-the-standing-records-used).

</details>

<br>

*En termes simples : une contribution ancienne compte moins, son poids est divisé par deux tous les dix ans et cesse de compter pour l’habilitation après cinquante ans. Le registre d’intégration montre comment chaque poids est obtenu.*

Sauf règle publiée plus spécifique au rôle, plus stricte et constitutionnellement valide, le poids actuel du statut utilise une demi-vie de 10 ans, calculée en jours entiers :

`currentness weight = 2^(-days / 3652.5)`

Poids illustratifs en années entières (le nombre exact de jours peut varier légèrement) :

| Âge (années) | Poids d’actualité |
|---:|---:|
| 0 | 1.000 |
| 5 | 0.707 |
| 10 | 0.500 |
| 15 | 0.354 |
| 20 | 0.250 |
| 25 | 0.177 |
| 30 | 0.125 |
| 35 | 0.088 |
| 40 | 0.063 |
| 45 | 0.044 |
| 50+ | aucun (historique seulement) |

Le système applique le poids à chaque contribution séparément. Après 50 ans, une contribution reste au registre historique sans fournir de poids actuel d’habilitation. Des registres de statut actuels peuvent attester une contribution continue ou maintenue, au lieu de la traiter comme un seul fait ancien. Aucune règle de récence ne s’applique à une violation non résolue : le temps seul ne la corrige, ne la répare, ne la remplace ni ne la résout.

Lorsqu’une contribution ou ses données d’actualité sont contestées, le système doit néanmoins établir et conserver le calcul automatique, transmettre la contestation à un examen autorisé et garder le résultat consultable. La contestation n’efface pas le registre historique de contribution.

Le registre d’intégration calculé automatiquement affiche, pour chaque contribution utilisée comme donnée d’actualité :

- **Source et ancienneté :**
  - le registre de contribution et sa version ;
  - la base d’ancienneté ou de continuité utilisée ;
  - le poids d’actualité résultant ;
- **Mode de production :**
  - si le poids a été produit automatiquement ou après examen de la contestation ;
  - si la contribution est uniquement historique pour l’habilitation ; et
  - si une règle publiée plus stricte propre au rôle a remplacé la demi-vie par défaut de 10 ans pour cette contribution et, si oui, laquelle et sa version.

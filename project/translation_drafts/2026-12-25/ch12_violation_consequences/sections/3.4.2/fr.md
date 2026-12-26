<!-- locale: fr -->
<!-- source-file-sha256: ac0333416e0971a8d6812d5ba9ec9299d4040b00f428aa20630649970c246b95 -->
<!-- canonical-section-sha256: 3f36ade372c3a775f22b368984c28038c7ecc3d52816cd80ffa34ead8ee67ef5 -->
<!-- source-title: 3.4.2 Remedy-Parity Tripwire -->
<!-- source-anchor: #342-remedy-parity-tripwire -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="342-remedy-parity-tripwire"></a>
##### 3.4.2 Seuil d’alerte de parité du remède

*En termes simples : lorsque le remède ou la restauration prend du retard pour une classe de verrous, les nouveaux prennent par défaut la forme la plus légère et les anciens sont réexaminés.*

Les adoptants doivent publier, pour chaque période et chaque classe de verrous qu’ils administrent, le nombre de :

- verrous généraux émis ;
- remèdes engagés ;
- remèdes achevés ;
- restaurations décidées ; et
- réévaluations en attente.

Lorsque le début du remède ou le réexamen de la restauration pour une classe de verrous dépasse la limite externe du niveau de [Chapitre Seize §5 Résolution rapide, niveaux de matérialité et discipline anti-retard](core_15.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline) :

- les nouveaux verrous généraux de cette classe prennent par défaut la forme **ouvert avec garanties** selon [§3 Effet final sur le statut](core_13.000_final_effect_restoration_enforcement.md#3-final-standing-effect), sauf si le registre d’intégration documente un risque précis de préjudice irréversible ou de sécurité exigeant **bloqué** ;
- les verrous généraux existants de cette classe entrent en réévaluation obligatoire selon [§4 Restauration et réévaluation](core_13.000_final_effect_restoration_enforcement.md#4-restoration-and-reassessment) dans le même délai de niveau ; et
- la défaillance de capacité est consignée comme une défaillance de durabilité selon [§5.2 Durabilité du système de réparation](core_13.000_final_effect_restoration_enforcement.md#52-remedy-system-durability) et orientée selon la règle de défaillance de capacité de [Chapitre Quinze §6 Transfert, consolidation et interdiction de se juger soi-même — continuité et prévention de la captation](core_15.000_forum.md#6-transfer-consolidation-and-anti-self-judging--continuity-and-anti-capture), hors de la famille ou du système dont la capacité est en question.

<!-- locale: fr -->
<!-- source-file-sha256: ac0333416e0971a8d6812d5ba9ec9299d4040b00f428aa20630649970c246b95 -->
<!-- canonical-section-sha256: 74a80791545a0d4dd39f8c1314fb2b2c2fa97f9106b5a631571ddc287069c63d -->
<!-- source-title: 3.4 Remedy Parity and Lock Preconditions -->
<!-- source-anchor: #34-remedy-parity-and-lock-preconditions -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="34-remedy-parity-and-lock-preconditions"></a>
#### 3.4 Parité du remède et conditions préalables aux verrous

*En termes simples : émettre des verrous coûte peu, alors que réparer, restaurer et réexaminer coûte cher. Sans intervention, la moitié peu coûteuse de ce chapitre continue de fonctionner tandis que l’autre manque de moyens. Cette sous-section les lie : un verrou ordinaire ne peut s’appliquer avant l’ouverture du dossier de réparation de la même violation constatée, et lorsque le travail de réparation ou de restauration d’un adoptant pour une classe de verrous dépasse son délai, les nouveaux verrous ordinaires de cette classe prennent par défaut la forme la plus légère et les anciens sont réexaminés. Les verrous les plus graves sont exemptés pour qu’un afflux dans la file de réparation ne puisse les lever.*

Cette sous-section comporte quatre parties :

- [§3.4.1 Condition préalable d’ouverture du dossier de réparation](#341-opened-remedy-precondition) ;
- [§3.4.2 Seuil d’alerte de parité du remède](#342-remedy-parity-tripwire) ;
- [§3.4.3 Exemptions du seuil d’alerte](#343-exemptions-from-the-tripwire) ; et
- [§3.4.4 Mesure de la parité du remède](#344-measuring-remedy-parity).

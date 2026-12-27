<!-- locale: fr -->
<!-- source-file-sha256: 4e4f44bb10867d2365be39eac00bac5f999bd6797cc44a0121fd038e829fd7f3 -->
<!-- canonical-section-sha256: a7d3b602291f580c68f450d8723b86fd5eeaff83d81933201d283b0e3f4e56ab -->
<!-- source-title: 5.3 Checking the Result -->
<!-- source-anchor: #53-checking-the-result -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="53-checking-the-result"></a>
#### 5.3 Vérification du résultat

Avant de certifier un résultat, le bureau vérifie le décompte par des audits statistiques manuels, des données de dépouillement ouvertes et du matériel de vote renforcé :

- **Audit après chaque vote :** avant certification, le bureau compare un échantillon aléatoire de bulletins au décompte selon une méthode publiée de limitation des risques et élargit l’échantillon jusqu’à atteindre le niveau de confiance requis. Il publie l’échantillon, la méthode et les constatations.
- **Données vérifiables par tous :** le bureau publie les données des bulletins et du décompte sous une forme permettant à chacun de refaire le calcul sans révéler le vote d’un être sensible, conformément au Chapitre Dix-Neuf §6.2 *Registres, conditions et neutralité des méthodes*, sous *Résultats vérifiables*.
- **Machines :** tout logiciel ou appareil d’enregistrement ou de comptage des votes doit respecter des garanties strictes de matériel et de vérification :
  - **Ouvert, durable et testé indépendamment :** sa conception et son code sont publiés pour inspection, il laisse une trace papier ou autrement durable que tout être sensible peut examiner, et un examinateur externe le teste avant chaque usage ;
  - **Sans réseau et vérifié avant et après chaque vote :** les machines doivent être isolées physiquement, sans matériel sans fil ni réseau externe, et exécuter des installations vérifiées dont les empreintes cryptographiques sont contrôlées avant l’ouverture et après la fermeture du scrutin, et
  - **Architecture à long terme en ROM seule :** les adoptants doivent évoluer vers du matériel de marquage et de comptage en lecture seule, dont l’image ROM, le code source et la conception sont publics et entièrement auditables comme **Type O** (*Données de divulgation ouverte de référence pour la supervision publique*) selon [le Sous-noyau 4-A §7 Classifications des données](subcore_04.010_data_types.md#7-data-classifications). Il ne conserve en mémoire volatile que ce qui suffit pour un seul bulletin jusqu’à son impression, sans stockage persistant modifiable.

<!-- locale: fr -->
<!-- source-file-sha256: 1a9d5309109de53295d682ad01188bca3edfd43fe4479a32021605f689f0066f -->
<!-- canonical-section-sha256: 4bc16aac5810869ea96b5121958120257b41f790a476d7e9f06ae9b4c271f7a1 -->
<!-- source-title: 7.7 When a System Charter or Institutional Charter Leaves a Seat Unnamed -->
<!-- source-anchor: #77-when-a-system-charter-or-institutional-charter-leaves-a-seat-unnamed -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="77-when-a-system-charter-or-institutional-charter-leaves-a-seat-unnamed"></a>

#### 7.7 Quand une Charte du système ou institutionnelle ne nomme pas un siège

Le destin du Registre sans voie nommée dépend de trois questions suivies dans l’ordre. Cette section couvre une Charte omettant un siège ; [§7.8 Solution sans Charte applicable au Registre](#78-fallback-when-no-system-charter-or-institutional-charter-reaches-the-standing-record) couvre l’absence de Charte applicable.

<details>
<summary><strong><span style="color: #2563eb;">Guide de lecture (non opératoire) : lire le schéma</span></strong></summary>

> En termes simples : les bureaux nommés par la Charte gèrent le Registre. Si elle omet un siège, elle est invalide jusqu’à correction et le Registre va à l’Autorité et au Gardien de secours, ou au forum. Sans Charte applicable, le placement publié décide ; sans lui, vérification indépendante ou, pour les petits travaux informels, organisme utilisateur.
>
> Toute voie aboutit au même bloc : un bureau vérifie, un autre inscrit et garde ; [§8 Traitement d’un Registre](#8-handling-a-standing-record) régit la suite. Les flèches pleines indiquent la voie, les pointillées les transferts avec leur section. Les doubles barres indiquent un autre chapitre, le dernier en tirant les effets sans réécriture. Le schéma n’ajoute ni devoir, ni siège, ni champ.

</details>

<br>

```mermaid
flowchart TB
    S(["§7.2, §7.3 Un Registre exige<br/>une autorité d’ouverture<br/>et un gardien"])
    Q1{"§7.7, §7.8<br/>Une Charte du système ou<br/>institutionnelle couvre-t-elle le Registre ?"}
    Q2{"§7.7<br/>Chaque siège requis est-il<br/>nommé et occupé ?"}
    Q3{"§7.8<br/>Existe-t-il un placement<br/>publié des sièges ?"}
    G["§7.7 Siège non nommé ou vacant<br/><br/>Charte invalide jusqu’à correction.<br/>L’Autorité de secours vérifie et le<br/>Gardien de secours garde, ou un forum<br/>selon §4.7 le prend, le Registre restant<br/>entier chez un gardien"]
    N["§7.2, §7.3 Les titulaires nommés agissent<br/><br/>La carte des rôles les nomme.<br/>Exceptions §7.4 à §7.6 applicables"]
    L["§7.8 Le placement publié décide<br/><br/>Vérification ou Autorisation : vérifie<br/>Siège de registre : garde<br/>Initiative ne fait ni l’un ni l’autre"]
    I["§7.8 Aucun placement publié non plus<br/><br/>Vérification indépendante selon §7.4<br/>ou organisme utilisateur selon §7.9<br/>pour les petits registres informels"]
    X[["Chapitre Cinq §6.7<br/><br/>Hors de ce fichier<br/><br/>Journal des lacunes, délais de réponse<br/>et retour de la garde"]]
    E["§8 Registre inscrit et gardé<br/><br/>Un bureau vérifie, un autre inscrit et garde.<br/>Chaque entrée nomme auteur et autorité.<br/>§8 régit la suite :<br/>inscriptions, contestations et corrections"]
    T[["Sous-noyau 10-F — Question 3<br/><br/>Hors de ce fichier<br/><br/>Les effets découlent du Registre<br/>sans jamais le réécrire"]]
    S --> Q1
    Q1 -->|"Oui"| Q2
    Q1 -->|"Non"| Q3
    Q2 -->|"Non"| G
    Q2 -->|"Oui"| N
    Q3 -->|"Oui"| L
    Q3 -->|"Non"| I
    G -.->|"§7.7 procédure de lacune"| X
    G --> E
    N --> E
    L --> E
    I --> E
    E -.->|"§8 Tout effet doit renvoyer<br/>à une inscription attribuée"| T
    style S fill:#1e293b,stroke:#64748b,color:#ffffff
    style Q1 fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Q2 fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Q3 fill:#1e293b,stroke:#ea580c,color:#ffffff
    style G fill:#1e293b,stroke:#db2777,color:#ffffff
    style N fill:#1e293b,stroke:#2563eb,color:#ffffff
    style L fill:#1e293b,stroke:#2563eb,color:#ffffff
    style I fill:#1e293b,stroke:#ea580c,color:#ffffff
    style X fill:#1e293b,stroke:#9333ea,color:#ffffff
    style E fill:#1e293b,stroke:#db2777,color:#ffffff
    style T fill:#1e293b,stroke:#9333ea,color:#ffffff
```

Les règles complètes de ces Registres sous Charte figurent dans [Sous-noyau 10-A §5 Sièges non nommés dans une Charte](subcore_10.010_standing_record_event_types_fields_custody.md#5-unnamed-seats-in-a-system-charter-or-institutional-charter). Leurs garanties :

- **Invalide jusqu’à correction :** Une Charte omettant un siège ou la voie indépendante est invalide, ce changement interdit ; [Chapitre Cinq §6.7 Lacunes de la carte des Registres d’opérateur](core_05.000_charters.md#67-gaps-in-the-map-for-operator-standing-records) régit la lacune.
- **Aucun siège rempli à côté :** Sans remplaçant valide, nul n’exerce la fonction. Le Registre va à l’Autorité et au Gardien de secours ou au forum selon [§4.7 Limite du forum](#47-forum-boundary), restant entier avec un gardien.
- **Gardé dans la ligne, il en sort :** Dès avis au forum, registraire ou Autorité de secours, le Registre gardé dans la ligne de contrôle passe au Gardien de secours avec toute sa piste.
- **Accès n’est pas autorité :** L’intendant sollicité pour un siège non attribué le refuse, consigne demande et lacune, transmet le Registre et garde ses devoirs d’arrêt, journalisation, préservation, notification et transmission.


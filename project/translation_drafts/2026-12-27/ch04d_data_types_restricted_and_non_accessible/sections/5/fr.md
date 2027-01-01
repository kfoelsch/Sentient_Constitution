<!-- locale: fr -->
<!-- source-file-sha256: 8a9072b4a60a89a97fbfbb08a97025a600be51c9273e86d13aacab56d6529d08 -->
<!-- canonical-section-sha256: 3060b5215212e52ef17bbdc612c1f8552e8a2e97c88561c8d26efe67a91d9dba -->
<!-- source-title: 5. Type I: Personal Data -->
<!-- source-anchor: #5-type-i-personal-data -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="5-type-i-personal-data"></a>
### 5. Type I Données personnelles

*En termes simples : le type I désigne les informations sur vous, notamment votre santé, votre identité, votre activité et votre histoire personnelle. Elles restent protégées même si votre nom est retiré lorsqu’il reste raisonnablement possible de vous identifier.*

**Accès :** restreint par défaut ([sous-noyau 4-A §4 Niveaux d’accès](subcore_04.010_data_types.md#4-access-posture-bands) ; [sous-noyau 4-A §7 Classifications des données](subcore_04.010_data_types.md#7-data-classifications)).

**Fondements de confidentialité :**
- [Vie privée (informationnelle)](definitions/subcore_03.continuity_privacy_and_information.md#defc22-privacy-informational) — informations personnelles et d’image
- [Protection des données d’identité](definitions/subcore_03.continuity_privacy_and_information.md#defc21-identity-data-protection) — déductions liées à l’identité
- [Interface de l’image et de la représentation documentaire](definitions/subcore_03.continuity_labor_and_economic_floor.md#defc15-likeness-and-documentary-depiction-interface) et [article IX-A](core_04.010_rights_part_b.md#article-ix-a-self-ownership-of-likeness-and-reputation) (*Maîtrise de son image et de sa réputation*) — image et voix
- [Article VII-A](core_04.010_rights_part_b.md#article-vii-a-self-ownership-of-body) (*Maîtrise de son corps*) — dossiers de santé, biométriques et liés au substrat
- [Article IX-B](core_04.010_rights_part_b.md#article-ix-b-experiential-and-derived-data-rights) (*Droits sur les données expérientielles et dérivées*) — données propres issues des interactions
- [Limite de surveillance](definitions/subcore_03.continuity_privacy_and_information.md#defc24-surveillance-boundary) — journalisation, suivi et traçage des activités des êtres sensibles

**Définition :** informations sur un être sensible identifié ou raisonnablement identifiable, y compris décédé, et informations raisonnablement rattachables à cet être seules ou avec d’autres informations raisonnablement disponibles. Elles comprennent les informations personnelles, relationnelles, comportementales, sanitaires, financières, d’identité, d’attribution et de participation, ainsi que les déductions sur un être sensible. Un pseudonyme, le retrait du nom, une publication antérieure ou un changement de détenteur ne mettent pas fin au traitement de type I tant que la réidentification reste raisonnablement possible. Les éléments d’identité et de vérification, comme les justificatifs, clés, signatures et identifiants, sont **aussi de type K** lorsqu’ils servent à identifier ou authentifier ([§6 Type K](#6-type-k-key--identity-and-verification-data)). Ils comprennent

- **Justificatifs et identifiants**
  - **justificatifs d’identité, clés, signatures** ou mécanismes équivalents de vérification
  - **identifiants** persistants ou contextuels, dont les **identifiants persistants d’appareil et de publicité** qui distinguent un être sensible entre contextes
- **Contact et identité de système**
  - **coordonnées et localisation :** résidence et autres adresses physiques, téléphones, courriels personnels et, pour un être sans adresse physique, les pseudonymes et adresses réseau permettant de le joindre
  - **identifiants de système** reliant des actions à un être identifié ou raisonnablement identifiable
  - **pseudonymes persistants** lorsqu’ils servent d’identité dans un contexte de santé ou de bien-être
- **Paternité et participation**
  - dossiers de **paternité, propriété et attribution d’actions**, dont la paternité et la chaîne de titres des dossiers de concession d’œuvres de **type U** et **T** ([sous-noyau 4-E §8.4 Le dossier de concession](subcore_04.050_data_types_creative_works_and_grants.md#84-the-grant-record))
  - dossiers de **participation et consentement sensibles à l’identité**, lorsque le dossier officiel établit, vérifie ou lie lui-même l’identité d’un être
- **Santé et finances**
  - dossiers **personnels de santé, cliniques, de bien-être et génomiques** lorsqu’ils identifient un être, dont les profils d’allergies, de régime et de médicaments
  - **mesures biométriques ou de santé liées au substrat** selon le même test d’identification
  - mêmes catégories **liées à la santé** lorsque les données sont attribuables à une identité vérifiable
  - dossiers **financiers sensibles ou privés similaires** lorsqu’ils identifient un être

**Les histoires personnelles comprennent les événements et histoires individuels d’un être identifié ou raisonnablement identifiable, notamment**

- transactions et transferts, achats et paiements, navigation, recherche, lecture, visionnage et écoute
- localisation, déplacements, contacts, graphes sociaux, métadonnées de communication et d’interaction, accès aux systèmes et usage des appareils et applications
- participation et consentement, dont reçus et révocations, ainsi que déductions, scores, classifications et segments d’audience

**Un seuil commun de données personnelles.** Toute donnée de type I suit la règle de transfert ultérieur du [sous-noyau 4-A §4.6 Transfert ultérieur des données personnelles de type I](subcore_04.010_data_types.md#46-onward-transfer-of-type-i-personal-data). Son seuil contre la vente et le courtage vaut pour l’identité, la santé, les finances, la participation, l’activité ou tout autre sujet personnel. La disponibilité publique n’efface pas la confidentialité et n’autorise pas le courtage. L’attribution requise, la surveillance publique, la divulgation de coordination de survie, l’audit et les substituts licites restent régis par leurs propres règles constitutionnelles et la procédure de conflit applicable.

**Garanties des histoires personnelles.** Les systèmes qui les détiennent doivent
- **Finalité et accès**
  - les collecter et utiliser au minimum nécessaire à une finalité précise, définie et légitime, sans dépasser la finalité initiale. Étendre l’usage exige une reclassification et le consentement requis ou une dérogation justifiée, sauf autorisation du [sous-noyau 4-A §4.6.4 Biographie et usage historique](subcore_04.010_data_types.md#464-biography-and-historical-use)
  - exiger le consentement selon la [norme commune d’intégrité du consentement](subcore_04.010_data_types.md#44-shared-consent-integrity), ou une dérogation justifiée selon **CJS-3.125 §12** (*charge de justification et contraintes*), pour les usages au-delà de la nécessité opérationnelle essentielle, sauf les voies biographiques et historiques du [sous-noyau 4-A §4.6.4 Biographie et usage historique](subcore_04.010_data_types.md#464-biography-and-historical-use)
  - donner aux êtres, lorsque possible, accès à leurs informations de participation, d’échange et d’activité, à leurs finalités et aux déductions ou classifications importantes affectant leurs droits, statut ou possibilités
- **Conservation et protection**
  - conserver les informations seulement le temps nécessaire à la finalité justifiée. Ne pas conserver d’histoires comportementales détaillées au-delà de ce que justifient finalité, sécurité, audit ou besoin des parties concernées. Les revoir périodiquement pour suppression, agrégation ou désidentification et adapter la durée à l’impact, aux litiges, à l’audit, à la réversibilité et au risque de surveillance
  - ne pas créer de profilage comportemental caché ou coercitif, dont les scores sociaux opaques, la manipulation prédictive ou le traitement différentiel non transparent, contestable et conforme à la Constitution. Ne pas créer d’avantages informationnels importants empêchant de comprendre, contester ou répondre, ni déduire, approximer ou reconstruire des données de type N sans en respecter les exigences
  - ne pas exposer, combiner ou conserver les histoires de façon à permettre une reconstruction latente de données de type N ou de données supplémentaires de type I. Appliquer les obligations les plus protectrices lorsque l’agrégation, l’analyse ou le rapprochement permet de reconstruire ou d’approximer au-delà de la portée initiale
  - ne pas utiliser de flux externes, de prestataires, de partenaires étrangers ou parallèles pour contourner les limites applicables à la collecte, au rapprochement ou à l’analyse directe

**Chevauchement avec le type N :** lorsque des données liées à la santé permettent matériellement de reconstruire ou déduire des états cognitifs ou émotionnels internes, elles doivent aussi satisfaire aux exigences du **type N**, selon les obligations les plus protectrices.

**Pseudonymat et identité contextuelle :** la participation sous pseudonyme, les identités propres au contexte et la séparation des identités entre systèmes ou contextes sont toujours permises lorsqu’elles sont compatibles avec la responsabilité et la prévention d’un préjudice important.

**Contacts publics et privés :** un être peut conserver un ou plusieurs contacts publics et d’autres privés séparés. Le système doit le permettre. Il ne peut exiger de révéler un contact privé ou de le lier à un contact public au-delà du strict besoin du service. Il ne peut utiliser un contact donné pour une finalité afin de joindre, associer ou identifier l’être dans un autre contexte. Un contact public n’autorise pas à le compiler avec d’autres données sur cet être. Cette pratique protège l’être contre les acteurs que la règle de transfert ultérieur ne peut atteindre (voir les limites au [sous-noyau 4-A §4.6 Transfert ultérieur des données personnelles de type I](subcore_04.010_data_types.md#46-onward-transfer-of-type-i-personal-data)).

**Divulgation :** **restriction élevée** dans la bande **restreint par défaut** ([sous-noyau 4-A §4 Niveaux d’accès](subcore_04.010_data_types.md#4-access-posture-bands)).
- Aucun système ne peut exiger une identité **globale, persistante ou unifiée** dans tous les contextes sans **nécessité justifiée** selon **CJS-3.125 §12** (*charge de justification et contraintes*).

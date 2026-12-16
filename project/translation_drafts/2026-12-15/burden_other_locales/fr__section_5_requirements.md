<!-- Current §5 requirements. Historical formal conditions adapted to current structure; compare evaluation terminology with this Subcore. Charter scope is in the separate §5 charter draft. AI-assisted, unreviewed. -->

**Les systèmes doivent :**
- Donner un accès suffisant pour vérifier la carte
  - fournir une **observabilité, une instrumentation et un accès** suffisants aux composantes, aux données et aux interactions pour satisfaire pleinement la **section 4** — pour les parties dûment autorisées ou affectées, avec des méthodes, ressources et conditions d’accès proportionnées
  - fournir l’accès dans des délais qui préservent la capacité à détecter, contester et répondre à la non-conformité
  - structurer l’information pour qu’elle soit complète et utilisable pour la vérification — non obscurcie par fragmentation, agrégation ou bruit
- Traiter les lacunes d’accès comme des échecs
  - traiter comme non conforme l’impossibilité d’observer, mesurer ou vérifier toute partie O/M/A/C matériellement pertinente dans les conditions d’évaluation de ce sous-noyau
  - traiter les limitations provenant de la conception du système, de l’opacité architecturale, des dépendances externes ou des composantes de tierce partie comme des **défaillances de conception** à traiter par modification, contrainte ou exclusion; sans exemption de cette exigence
  - traiter les parties de définition affectées et toute revendication de conformité dépendante comme **non conformes** lorsque le traçage complet ne peut pas être atteint

**Les systèmes ne doivent pas :**
- Créer ou excuser des obstacles à la vérification
- Entraver la vérification indépendante en pratique
  - s’appuyer sur des composantes ou des dépendances qui empêchent de satisfaire cette exigence sous conditions **raisonnablement prévisibles**
  - imposer un coût, une complexité, un retard, des restrictions d’accès ou des conditions informationnelles qui altèrent matériellement la vérification indépendante
  - s’appuyer sur une vérifiabilité **théorique** lorsque la vérification **pratique** n’est pas réalisable sous conditions raisonnablement prévisibles; si la vérification est techniquement possible mais impraticable, les prétentions de conformité sont non conformes
  - exiger une dépendance au système ou à l’acteur qui affirme la conformité au-delà de ce qui est strictement nécessaire

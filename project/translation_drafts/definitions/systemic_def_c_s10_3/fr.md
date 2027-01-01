# Def.C-S10.3 - fr

<!-- AI-assisted draft, unreviewed. Source: definitions/capture_and_resistance.md, definition SHA-256 80f984458253bf2b8d675c5d4bf30a284cc9890c713698979591e837e7ed8826. -->

<a id="systemic"></a>

#### Def.C-S10.3 Systémique

<details>
<summary><strong><span style="color: #2563eb;">Traçabilité</span></strong></summary>

- Composante du groupe: [Effets systémiques et capture](../../../../z_subcore_definitions/subcore_03.continuity_capture_and_resistance.md#defc-s10-systemic-effects-and-capture).
- À lire avec:
  - [Matérialité systémique](../../../../z_subcore_definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality),
  - [Dépendance](../../../../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency),
  - [Risque](../../../../z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk),
  - [Défaillance en cascade](../../../../z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure), [Matérialité](../../../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality).

</details>

<br>

*En termes simples, effets issus de la manière dont les systèmes interagissent et dépendent les uns des autres, et non d’une partie isolée.*

- **Ce que c’est**
  - **Dans la portée:**
    - **Couvre les effets issus des interactions systémiques et des relations de Dépendance, notamment de [Dépendance](../../../../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency):**
      - l’interaction entre au moins deux composantes;
      - la propagation entre systèmes liée aux dépendances;
      - la rétroaction entre composantes et dépendances;
      - l’accumulation d’effets individuels sous le seuil.
    - Règle : évaluer les effets des interactions et relations de dépendance des systèmes.
    - Pas une défense : un effet isolé ne prouve pas une interaction systémique.
  - **Hors portée:**
    - effets d’une seule composante sans interaction;
    - effets sans propagation entre systèmes liée aux dépendances.
<a id="systemic-a"></a>
- **Mesure et évaluation**
  - **Mesure primaire :** [Famille de mesure de la Continuité](../../../../z_subcore_definitions/subcore_03.apex_continuity_aim.md#measuring-continuity-preamble-measurement-family) — *Les êtres sentients et les systèmes peuvent-ils durer, écologiquement, de manière fiable et au travers des défaillances ?*

    **Évaluation primaire : suivre les effets d’interaction entre**
    - composantes;
    - relations de Dépendance [Dépendance](../../../../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency);
    - boucles de rétroaction entre elles.

    Appliquer ce suivi lorsque l’analyse isolée sous-estime les voies d’interaction matérielles pour:
    - [Matérialité](../../../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality);
    - [Risque](../../../../z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk);
    - [Matérialité systémique](../../../../z_subcore_definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality).
  - Mesure secondaire : mesures conjointes révélant les interactions manquées par l’analyse d’une seule composante:
    - [Matérialité systémique](../../../../z_subcore_definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality);
    - [Dépendance](../../../../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency);
    - [Défaillance en cascade](../../../../z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure);
    - [Matérialité](../../../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality).

    Évaluation secondaire : lors du contrôle des constats primaires, employer chaque mesure pertinente et intégrer les constats d’interaction et de propagation à l’examen de la matérialité et du risque. Ne pas s’arrêter si chaque partie semble saine isolément.
<a id="systemic-c"></a>
- **Ce qui doit tenir**
  - Défaillance primaire : exclure les schémas systémiques au seul motif qu’aucun élément ne franchit un seuil, notamment:
    - évaluer chaque composante sans jamais évaluer l’interaction;
    - laisser la propagation liée aux dépendances sans évaluation;
    - évaluer isolément les effets sous le seuil quand leur accumulation est matérielle.
  - Défaillance secondaire : clore l’évaluation sur les éléments isolés lorsque [Matérialité systémique](../../../../z_subcore_definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality) ou la discipline du groupe conjoint exige d’évaluer interaction et propagation.

---

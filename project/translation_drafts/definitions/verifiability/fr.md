# Def.O1.8 - fr

<!-- AI-assisted draft, unreviewed. Source: definitions/transparency_and_audit.md, definition SHA-256 90169dfea7000601239cc84c5875e5182b09df08ad64a569b6ca3e5fc0ba6c82. -->

<a id="observability"></a>
<a id="verification"></a>
<a id="verification-accessibility"></a>
<a id="verification-feasibility"></a>
<a id="verification-independence"></a>
<a id="verification-proportionality"></a>
<a id="verification-robustness"></a>
<a id="verifiability"></a>

#### Def.O1.8 Vérifiabilité

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Composante de groupe : [Def.O1 Transparence, auditabilité et vérification](../../../../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo1-transparency-auditability-and-verification).
- Étage propriétaire : [Article XVIII-C](../../../../core_04.030_rights_part_d.md#article-xviii-c-verification-accessibility) (*Vérification Accessibilité*) pour un accès pratique à la vérification.
- Lire avec : [Auditabilité](../../../../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability), [Transparence](../../../../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo17-transparency), [Contestabilité](../../../../z_subcore_definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability), [Proportionnalité](../../../../z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality), [Faisabilité](../../../../z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i3-feasibility), [Vérité (contrainte constitutionnelle)](../../../../z_subcore_definitions/subcore_03.oversight_truth_and_publication.md#defo28-truth-constitutional-constraint), and [Conditions adversaires, mises à l’échelle et exploitées](../../../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i3-adversarial-scaled-and-exploited-conditions).

</details>

<br>

*En termes simples : outsiders can detect and measure what the system does, and someone independent can actually check those observations in practice — not only what operators see inside, take the operator's word for it, or hold a verification right on paper.*

- **Ce que c’est**
  - **Dans la portée :** Whether system behavior, outputs, and effects can be externally detected, measured, and independently validated for [Auditabilité](../../../../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability). Constitutive conditions:
    - La validation indépendante ne compte que si le comportement peut être détecté et mesuré de l’extérieur. En particulier pour les systèmes et institutions des classes A, B et C, il faut suffisamment d’observations externes reproductibles dans le temps pour appliquer la maîtrise statistique des procédés (SPC) par rapport aux valeurs de référence.
    - external detectability before independent validation counts;
    - practical access ([Article XVIII-C](../../../../core_04.030_rights_part_d.md#article-xviii-c-verification-accessibility); [Faisabilité](../../../../z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i3-feasibility));
    - Les méthodes doivent reposer sur des éléments probants décelables de l’extérieur, sans se fonder sur des affirmations internes ou des intentions supposées. En particulier pour les systèmes et institutions des classes A, B et C, elles doivent s’appuyer sur suffisamment d’observations répétées et comparables pour appliquer la maîtrise statistique des procédés (SPC) par rapport aux valeurs de référence.
    - independence from operator self-assertion;
    - proportionate burden under [Proportionnalité](../../../../z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality) and [Impact matériel](../../../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s14-material-impact); and
    - reliability under ordinary stress, misuse, and [Conditions adversaires, mises à l’échelle et exploitées](../../../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i3-adversarial-scaled-and-exploited-conditions).
  - **Hors portée :**
    - internal telemetry or operator-facing instrumentation alone; or
    - [Auditabilité](../../../../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) reconstruction duties as such —
    ceux-là relèvent de leurs propres foyers; they are not themselves independent external validation.
<a id="observability-a"></a>
<a id="verification-accessibility-a"></a>
<a id="verification-feasibility-a"></a>
<a id="verification-independence-a"></a>
<a id="verification-proportionality-a"></a>
<a id="verification-robustness-a"></a>
<a id="verifiability-a"></a>
- **Comment mesurer et évaluer**
  - **Mesure primaire :** [Famille de mesure Supervision](../../../../z_subcore_definitions/subcore_03.apex_oversight_leg.md#measuring-oversight-preamble-measurement-family) — *Les êtres sentients peuvent-ils voir, vérifier et s’appuyer sur ce que les systèmes représentent ?* Utilisez-la ici pour demander si behavior is externally detectable and measurable for [Auditabilité](../../../../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability).

    **Évaluation primaire :** Confirm external detectability under [Auditabilité](../../../../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) and [Raisonnablement prévisible](../../../../z_subcore_definitions/subcore_03.oversight_truth_and_publication.md#defo26-reasonably-foreseeable) operating contexts:
    - normal ;
    - degraded; and
    - adversarial.
  - **Mesure secondaire :** [Famille de mesure Supervision](../../../../z_subcore_definitions/subcore_03.apex_oversight_leg.md#measuring-oversight-preamble-measurement-family) — *Les êtres sentients peuvent-ils voir, vérifier et s’appuyer sur ce que les systèmes représentent ?* Utilisez-la ici pour demander si observed behavior can be independently validated by reproducible methods in practice.

    **Évaluation secondaire :** Confirm independent validation by methods that:
    - affected and appropriately authorized parties can actually perform ([Article XVIII-C](../../../../core_04.030_rights_part_d.md#article-xviii-c-verification-accessibility); [Faisabilité](../../../../z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i3-feasibility));
    - rest on externally detectable evidence — not internal claims or inferred intent;
    - are sized to system impact under [Proportionnalité](../../../../z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality) and [Impact matériel](../../../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s14-material-impact); and
    - remain reliable under ordinary stress, misuse, and [Conditions adversaires, mises à l’échelle et exploitées](../../../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i3-adversarial-scaled-and-exploited-conditions).
  - **Mesure tertiaire :** [Auditabilité](../../../../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability), [Impact matériel](../../../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s14-material-impact), [Contestabilité](../../../../z_subcore_definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability), and [Vérité (contrainte constitutionnelle)](../../../../z_subcore_definitions/subcore_03.oversight_truth_and_publication.md#defo28-truth-constitutional-constraint) — co-measures that can defeat verification even when methods are nominally documented.

    **Évaluation tertiaire :** When checking the primary and secondary answers, spot verification that fails any constitutive condition above even when a channel exists on paper.
<a id="observability-c"></a>
<a id="verification-accessibility-c"></a>
<a id="verification-feasibility-c"></a>
<a id="verification-independence-c"></a>
<a id="verification-proportionality-c"></a>
<a id="verification-robustness-c"></a>
<a id="verifiability-c"></a>
- **Ce qui doit tenir**
  - **Défaillance primaire :**
    - insufficient external detectability that defeats [Auditabilité](../../../../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability), [Contestabilité](../../../../z_subcore_definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability), or independent validation;
    - unverifiable claims under [Auditabilité](../../../../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability), [Transparence](../../../../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo17-transparency), or [Vérité (contrainte constitutionnelle)](../../../../z_subcore_definitions/subcore_03.oversight_truth_and_publication.md#defo28-truth-constitutional-constraint); or
    - operator self-assertion used as proof of externally detectable, independently validated behavior.
  - **Défaillance secondaire :**
    - verification that exists only in theory or only under ideal conditions;
    - verification that affected parties or authorized reviewers cannot practically access or complete;
    - verification that depends on internal assertion;
    - verification whose burden is excessive for low impact, or token for high impact;
    - verification that an independent qualified reviewer cannot reproduce with the required evidence and access; or
    - verification that becomes unreliable under [Raisonnablement prévisible](../../../../z_subcore_definitions/subcore_03.oversight_truth_and_publication.md#defo26-reasonably-foreseeable) operating, degraded, scaled, or adversarial conditions.
  - **Défaillance tertiaire :** a verification channel that exists on paper while [Contestabilité](../../../../z_subcore_definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) or another constitutive condition is missing in practice.

---

[Fichier précédent](../../../../z_subcore_definitions/subcore_03.oversight_truth_and_publication.md) · [Fichier suivant](../../../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md)

<!-- locale: fr -->
<!-- source-file-sha256: e80933609301ecaee27f77a05960c547271fe98d7183486931f62397da1267a3 -->
<!-- canonical-section-sha256: f43019ac15498f991dbe981f04a26d5e44188b8830241d777a79c41092dc6c01 -->
<!-- source-title: Article XIX-A: Lifecycle Governance and Environment Separation -->
<!-- source-anchor: #article-xix-a-lifecycle-governance-and-environment-separation -->
<!-- translation-status: AI-assisted, unreviewed -->

#### Article XIX-A : Gouvernance du cycle de vie et séparation des environnements
<details>
<summary><strong><span style="color: #2563eb;">Traçabilité</span></strong></summary>

- En amont : Principes : Chapitre Deux
  - [§4 Sécurité](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [Subcore 8-B §4 Évaluation de la certification du système complet](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4) jusqu’à
  - [Subcore 8-B §6 Évaluations du socle des droits et des domaines](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations), et
  - [Chapitre Deux §20 Application intégrée](core_02.050_governance_incentive_application.md#20-integrated-application) (2.050 §20).
</details>

<details>
<summary><strong><span style="color: #2563eb;">Définitions (O · M · A · C)</span></strong></summary>

- [Gouvernance à l’échelle de la classification](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i5-classification-scaled-governance) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i5-classification-scaled-governance) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-c)
- [Risque](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-c)
- [Responsabilité](definitions/subcore_03.apex_accountability_leg.md#accountability) · [O](definitions/subcore_03.apex_accountability_leg.md#accountability) · [M](definitions/subcore_03.apex_accountability_leg.md#accountability-m) · [A](definitions/subcore_03.apex_accountability_leg.md#accountability-a) · [C](definitions/subcore_03.apex_accountability_leg.md#accountability-c)

</details>

<br>

*En termes simples : plus un système a d’importance, plus les versions en développement, en test et en usage réel doivent être strictement séparées. Pour les systèmes les plus importants, cela exige une chaîne complète d’environnements distincts. Pour les petits systèmes locaux, il faut une séparation suffisante pour qu’un changement défectueux ne puisse pas nuire aux participants. Dans tous les cas, rien qui fonctionne hors de la version en service ne peut servir à contourner ses protections.*

Le présent Article fixe le socle d’intégrité des environnements :

- **Systèmes de classe A, B et C — séparation complète :** Ces systèmes, classés selon **[CS-8.305](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) (*Mécanismes de classification des systèmes*) et [Subcore 8-A — Classification des systèmes](subcore_08.010_system_classification.md#subcore-8-a-system-classification)**, doivent fonctionner dans des environnements distincts, par exemple :
  - développement ;
  - tests ;
  - préproduction ;
  - usage réel (« production ») ; et
  - pilotes, le cas échéant.

  Ces environnements doivent disposer :
  - de règles écrites indiquant comment un changement passe d’un environnement au suivant ;
  - d’une isolation réelle entre les environnements ; et
  - de contrôles empêchant tout élément fonctionnant hors de l’environnement réel de contourner les protections de celui-ci.
- **Systèmes de classe L — séparation proportionnée :** Un système de classe L n’a pas besoin d’une chaîne complète d’environnements distincts. Ses opérateurs peuvent le construire, le tester et le modifier sur place, y compris en changeant fréquemment les règles, le contenu, les paramètres et le code. Ils doivent toutefois :
  - vérifier chaque changement suffisamment avant ou au moment de sa mise en service pour détecter les préjudices raisonnablement prévisibles pour les participants ;
  - protéger contre les dommages causés par un changement défectueux ou expérimental les données, identités et biens des participants détenus dans le système — par exemple au moyen de sauvegardes restaurables ; et
  - ne pas utiliser une version de test ou expérimentale pour contourner les protections applicables au système en service.
- **Systèmes de classe P :** Les systèmes de classe P valides suivent **Article XXIII** (*Innovation, expérimentation et liberté créative*) tant qu’ils restent contenus.

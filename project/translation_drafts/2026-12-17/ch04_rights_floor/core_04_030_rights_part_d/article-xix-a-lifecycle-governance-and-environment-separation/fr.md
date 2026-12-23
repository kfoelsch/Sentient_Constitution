<!-- locale: fr -->
<!-- source-file-sha256: dfa46f4b26fe27ebe63d0d38e6cc56560a0ed7f7d8c49cdafa02d1c212c4f11b -->
<!-- canonical-section-sha256: d9586b80d3a99e83e751f58194ac9aad075c63f315060271ec6c5235009115b2 -->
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

- [Gouvernance à l’échelle de la classification](definitions/materiality_and_scrutiny.md#defo-i5-classification-scaled-governance) · [O](definitions/materiality_and_scrutiny.md#defo-i5-classification-scaled-governance) · [M](definitions/materiality_and_scrutiny.md#classification-scaled-governance-a) · [A](definitions/materiality_and_scrutiny.md#classification-scaled-governance-a) · [C](definitions/materiality_and_scrutiny.md#classification-scaled-governance-c)
- [Risque](definitions/safety_resilience_emergency.md#defc-s65-risk) · [O](definitions/safety_resilience_emergency.md#defc-s65-risk) · [M](definitions/safety_resilience_emergency.md#risk-a) · [A](definitions/safety_resilience_emergency.md#risk-a) · [C](definitions/safety_resilience_emergency.md#risk-c)
- [Responsabilité](definitions/apex_accountability_leg.md#accountability) · [O](definitions/apex_accountability_leg.md#accountability) · [M](definitions/apex_accountability_leg.md#accountability-m) · [A](definitions/apex_accountability_leg.md#accountability-a) · [C](definitions/apex_accountability_leg.md#accountability-c)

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

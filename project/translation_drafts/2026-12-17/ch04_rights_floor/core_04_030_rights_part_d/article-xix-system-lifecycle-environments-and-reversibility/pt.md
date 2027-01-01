<!-- locale: pt -->
<!-- source-file-sha256: 2e1deda505202884eea0ad25d47223b2cbb1ce8dcb3d3b5e52d5fc9025b50335 -->
<!-- canonical-section-sha256: caba3e9fb537b63f3aa1a1515303b2d06277f4eef777a28e48c331bea7070c66 -->
<!-- source-title: Article XIX: System Lifecycle, Environments, and Reversibility -->
<!-- source-anchor: #article-xix-system-lifecycle-environments-and-reversibility -->
<!-- translation-status: AI-assisted, unreviewed -->

### Artigo XIX: Ciclo de vida do sistema, ambientes e reversibilidade

<details>
<summary><strong><span style="color: #2563eb;">Ler com</span></strong></summary>



</details>

<details>
<summary><strong><span style="color: #2563eb;">Rastreio</span></strong></summary>

- [§4](core_02.000_values_principles.md#4-safety-harm-constraint)
- [§7](core_02.000_values_principles.md#7-freedom-bounded-agency)
- [§12](core_02.020_interaction_interpretation.md#12-constitutional-collision-resolution-process)
- [§15](core_02.040_stewardship_capacity_principles.md#15-stewardship-in-depth)
- [§18](core_02.050_governance_incentive_application.md#18-systemic-evaluation-requirement)
- [Article XXIII](#article-xxiii-innovation-experimentation-and-creative-freedom) · [Article XVIII](#article-xviii-audit-transparency-and-independent-verification) · [Article XVII-F](#article-xvii-f-resilience-and-self-healing-baseline) · XVII-F

</details>

<details>
<summary><strong><span style="color: #2563eb;">Definições (O · M · A · C)</span></strong></summary>

- [Risk](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-c)
- [Materiality](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-c)
- [Dependency](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-c)
- [Reversibility](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-c)
- [Segurança (Restrição Constitucional)](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s67-safety-constitutional-constraint) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s67-safety-constitutional-constraint) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#safety-constraint-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#safety-constraint-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#safety-constraint-c)
- [Epistemic Integrity](definitions/subcore_03.oversight_truth_and_publication.md#defo21-epistemic-integrity) · [O](definitions/subcore_03.oversight_truth_and_publication.md#epistemic-integrity-o) · [M](definitions/subcore_03.oversight_truth_and_publication.md#epistemic-integrity-a) · [A](definitions/subcore_03.oversight_truth_and_publication.md#epistemic-integrity-a) · [C](definitions/subcore_03.oversight_truth_and_publication.md#epistemic-integrity-c)
- [Contestability](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [O](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [M](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [A](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [C](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-c)

</details>

<details>
<summary><strong><span style="color: #2563eb;">Implementação não normativa</span></strong></summary>

- [System Lifecycle](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle)
- [System Classification Machinery](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery)

</details>

<br>

*Em termos simples: o **Artigo XIX** (*Ciclo de vida do sistema, ambientes e reversibilidade*) estabelece o Piso de Direitos sobre ciclo de vida e reversibilidade — sistemas que afetam materialmente o mundo externo devem ser projetados, testados e implantados em etapas, com separação real entre experimentos e produção e meios viáveis de desfazer ou conter danos quando algo der errado. Não se pode rotular um sistema como “experimental” ou de “baixo impacto” apenas para contornar salvaguardas quando ele afeta, de fato, o mundo externo.*

Este Artigo estabelece **pisos constitucionais** para ciclo de vida, ambientes e reversibilidade nos termos dos [Dois Objetivos Constitucionais](core_00.000_preamble.md#two-constitutional-aims):

- **Florescimento:** sencientes estão protegidos durante projeto, testes, implantação e alterações, preservando segurança, [Integridade epistêmica](definitions/subcore_03.oversight_truth_and_publication.md#defo21-epistemic-integrity) e direitos de contestação à medida que o impacto e a dependência crescem; quando o dano persistiria de outro modo, deve haver reversão, contenção ou restauração compensatória.
- **Continuidade:** a disciplina do ciclo de vida se mantém ao longo do tempo e da escala; ambientes permanecem separados, escalonamentos são documentados e auditáveis, e a reversibilidade não pode desaparecer silenciosamente à medida que sistemas se tornam mais difíceis de substituir ou mais incorporados à infraestrutura compartilhada.

A busca legítima ocorre por meio da [Tétrade Constitucional](core_00.000_preamble.md#constitutional-tetrad), dimensionada segundo o [interesse material](core_00.000_preamble.md#material-stake):

- **Participação:** justificativas visíveis às partes interessadas para decisões de escalonamento, classificação e implantação que afetem materialmente interesses protegidos — e vias de contestação que permaneçam abertas durante todo o ciclo de vida funcional.
- **Supervisão:** ambientes separáveis, promoção e escalonamento documentados, registros de implantação progressiva e trilhas de auditoria proporcionais ao impacto, à dependência e à irreversibilidade.
- **Responsabilização:** tutores do sistema devem responder por classificar incorretamente riscos, contornar ambientes seguros, ocultar impacto externo ou implantar de forma a impedir restauração sem precauções proporcionais — com auditoria, revisão de legitimidade e resolução de conflitos quando a evasão for comprovada.
- **Tempestividade:** reversão, contenção e escalonamento corretivo antes que a demora torne o dano irreversível ou a contestação e reparação efetivamente inacessíveis.

Sistemas que afetem materialmente sencientes, infraestrutura compartilhada ou o ambiente devem ser projetados, testados e implantados com governança disciplinada do ciclo de vida. O risco deve aumentar proporcionalmente ao impacto, à dependência e à irreversibilidade.

Sencientes têm direito a uma tutela que preserve segurança, integridade epistêmica e direitos de contestação durante todo o ciclo de vida funcional.

[8-G](subcore_08.070_duties_by_system_class.md#subcore-8-g-duties-by-system-class)

- Classes A, B e C: sistemas dos quais dependem sobrevivência, serviços críticos ou coordenação em grande escala, ou cujos riscos ou efeitos são amplos, exigem disciplina completa. Ambientes separados, regras escritas de promoção, lançamentos em etapas e reversão testada. Mudanças são deliberadas.
- Classe L: sistemas locais de impacto limitado que podem ser deixados sem perda grave, como jogos comunitários ou agendas de clubes. Disciplina leve mas real. Regras, conteúdo, configurações e código podem mudar até diariamente sem cadeia completa, com aviso de mudanças importantes, reversão ou correção rápida e proteção do que participantes acumularam.
- Classe P: sistemas privados contidos e atividade comunitária comum abaixo de todos os limiares de materialidade por domínio. A cadeia completa é orientação enquanto P vigorar. O direito deste artigo e todas as restrições constitucionais seguem obrigatórios. XXIII rege a via leve dos sistemas contidos ou experimentais. [P-S11](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s11-domain-specific-materiality)
- Classe incerta: tratar como a superior até resolução, segundo Materialidade sob incerteza e CS-8.305 §1. [P-S1.8](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s18-materiality-under-uncertainty) [CS-8.305 §1](corpus_systems/cs_08.305_system_classification_machinery.md#12-classification-and-existential-risk)

A classe é fixada por CS-8.305 e Subnúcleo 8-A. [CS-8.305](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) [8-A](subcore_08.010_system_classification.md#subcore-8-a-system-classification)

O Subnúcleo 8-A e o texto de implementação aplicam estes pisos sem reduzi-los. [8-A](subcore_08.010_system_classification.md#subcore-8-a-system-classification)

A via P de XXIII vale só sem efeitos externos ou com efeitos demonstravelmente contidos. Atividade comunitária comum abaixo de todos os limiares do domínio é P sem ser sandbox, sem esse teste de contenção e sob todas as restrições constitucionais. L mantém obrigações leves enquanto efeitos forem locais e limitados e a saída não causar perda grave. Se deixar de ser assim, reavaliar e, se necessário, elevar a classe conforme 8-A §8.1. [P-S11](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) [8-A §8.1](subcore_08.010_system_classification.md#81-reclassification-edges) [8-A §8.1](subcore_08.010_system_classification.md#81-moving-to-a-higher-system-class)

CS-4.345 §3 define quando jogos e sistemas criativos ou de entretenimento podem mudar rapidamente e quando devem seguir a via completa. [CS-4.345 §3](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-3-creative-entertainment-and-expressive-systems)

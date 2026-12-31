<!-- locale: pt -->
<!-- source-file-sha256: e80933609301ecaee27f77a05960c547271fe98d7183486931f62397da1267a3 -->
<!-- canonical-section-sha256: f43019ac15498f991dbe981f04a26d5e44188b8830241d777a79c41092dc6c01 -->
<!-- source-title: Article XIX-A: Lifecycle Governance and Environment Separation -->
<!-- source-anchor: #article-xix-a-lifecycle-governance-and-environment-separation -->
<!-- translation-status: AI-assisted, unreviewed -->

#### Artigo XIX-A: Governança do Ciclo de Vida e Separação de Ambientes
<details>
<summary><strong><span style="color: #2563eb;">Rastreabilidade</span></strong></summary>

- Fundamentos superiores: Capítulo Dois
  - [§4 Segurança](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [Subcore 8-B §4 Avaliação de Certificação de Sistema Completo](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4), por meio de
  - [Subcore 8-B §6 Avaliações do Piso de Direitos e de Domínio](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations), e
  - [Capítulo Dois §20 Aplicação Integrada](core_02.050_governance_incentive_application.md#20-integrated-application) (2.050 §20).
</details>

<details>
<summary><strong><span style="color: #2563eb;">Definições (O · M · A · C)</span></strong></summary>

- [Governança Ajustada à Classificação](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i5-classification-scaled-governance) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i5-classification-scaled-governance) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-c)
- [Risco](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-c)
- [Responsabilização](definitions/subcore_03.apex_accountability_leg.md#accountability) · [O](definitions/subcore_03.apex_accountability_leg.md#accountability) · [M](definitions/subcore_03.apex_accountability_leg.md#accountability-m) · [A](definitions/subcore_03.apex_accountability_leg.md#accountability-a) · [C](definitions/subcore_03.apex_accountability_leg.md#accountability-c)
</details>

<br>

*Em termos simples: quanto mais uma sistema importa, mais rigorosamente devem ser mantidas separadas as versões em desenvolvimento, teste e uso real. Para os sistemas mais importantes, isso exige uma cadeia completa de ambientes separados. Para sistemas locais pequenos, exige separação suficiente para impedir que uma alteração ruim prejudique o que os participantes têm no sistema. Em qualquer caso, nada que opere fora da versão ativa pode ser usado para contornar suas salvaguardas.*

Este Artigo estabelece o piso para a integridade dos ambientes:

- **Sistemas das Classes A, B e C — separação completa:** Esses sistemas, classificados conforme **[CS-8.305](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) (*Mecanismo de classificação de sistemas*) e [Subcore 8-A — Classificação de Sistemas](subcore_08.010_system_classification.md#subcore-8-a-system-classification)**, devem operar em ambientes separados — por exemplo:
  - desenvolvimento;
  - teste;
  - preparação;
  - uso ativo («produção»); e
  - projetos-piloto, quando apropriado.

  Esses ambientes devem ter:
  - regras escritas sobre como uma alteração passa de um ambiente ao seguinte;
  - isolamento efetivo entre ambientes; e
  - controles que impeçam qualquer coisa executada fora do ambiente ativo de contornar as salvaguardas desse ambiente.
- **Sistemas da Classe L — separação proporcional:** Um sistema da Classe L não precisa de uma cadeia completa de ambientes separados. Seus operadores podem desenvolvê-lo, testá-lo e alterá-lo no próprio ambiente, inclusive com mudanças frequentes em regras, conteúdo, configurações e código. Porém, devem:
  - verificar cada alteração o suficiente, antes ou durante sua entrada em operação, para identificar danos aos participantes que fossem razoavelmente previsíveis;
  - proteger os dados, as identidades e quaisquer valores dos participantes no sistema contra danos causados por uma alteração ruim ou experimental — por exemplo, mantendo cópias de segurança restauráveis; e
  - não usar uma versão de teste ou experimental para contornar as salvaguardas aplicáveis ao sistema ativo.
- **Sistemas da Classe P:** Sistemas válidos da Classe P seguem o **Artigo XXIII** (*Inovação, Experimentação e Liberdade Criativa*) enquanto permanecerem contidos.

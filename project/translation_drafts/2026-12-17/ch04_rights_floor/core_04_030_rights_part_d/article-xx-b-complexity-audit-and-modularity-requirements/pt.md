<!-- locale: pt -->
<!-- source-file-sha256: e80933609301ecaee27f77a05960c547271fe98d7183486931f62397da1267a3 -->
<!-- canonical-section-sha256: de5c8d6c06d1adf34dd77dc965d87dbcea1750654c94f3b8dbeea098534860fb -->
<!-- source-title: Article XX-B: Complexity Audit and Modularity Requirements -->
<!-- source-anchor: #article-xx-b-complexity-audit-and-modularity-requirements -->
<!-- translation-status: AI-assisted, unreviewed -->

#### Artigo XX-B: Auditoria da Complexidade e Requisitos de Modularidade
<details>
<summary><strong><span style="color: #2563eb;">Rastreio</span></strong></summary>

- Fundamentos: Princípios: Capítulo Dois
  - [§4 Segurança](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [Subcore 8-B §4 Avaliação de Certificação do Sistema Completo](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4) por meio de
  - [Subcore 8-B §6 Avaliações do Piso de Direitos e de Domínio](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations), e
  - [Capítulo Dois §17.5 Arquitetura Modular e Disciplina de Dependências](core_02.050_governance_incentive_application.md#175-modular-architecture-and-dependency-discipline) (2.050 §17.5), e
  - [Capítulo Dois §20 Aplicação Integrada](core_02.050_governance_incentive_application.md#20-integrated-application) (2.050 §20).
</details>

<details>
<summary><strong><span style="color: #2563eb;">Definições (O · M · A · C)</span></strong></summary>

- [Auditabilidade](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [O](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [M](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [A](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [C](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-c)
- [Dependência](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-c)
- [Integridade dos Limites do Sistema](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s910-system-boundary-integrity) · [O](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s910-system-boundary-integrity) · [M](definitions/subcore_03.continuity_systems_institutions_charters.md#system-boundary-integrity-a) · [A](definitions/subcore_03.continuity_systems_institutions_charters.md#system-boundary-integrity-a) · [C](definitions/subcore_03.continuity_systems_institutions_charters.md#system-boundary-integrity-c)

</details>

<strong><span style="color: #2563eb;">Implementação:</span></strong> [Compreensibilidade e Gestão da Complexidade](corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md#cs-4315-comprehensibility-and-complexity-stewardship).

*Em termos simples: a complexidade não pode ser usada — técnica, organizacional, contratual ou processualmente — como barreira à auditoria, contestação ou correção.*

Este Artigo estabelece os pisos para auditorias de complexidade, modularidade, proibição de camadas evasivas e alinhamento de protocolos:

- **Auditorias de complexidade e modularidade:** Sistemas críticos devem permitir avaliação independente de:
  - complexidade;
  - acoplamento de dependências;
  - modos de falha;
  - limites onde a responsabilidade ou a observabilidade são transferidas.
- **Arquitetura modular:** Sistemas críticos **devem** ser estruturados para que seus componentes, as responsabilidades de cada um e as dependências entre componentes possam ser identificados e examinados de forma independente. As dependências devem ser declaradas nas interfaces, não ser mais amplas do que a função exige e corresponder aos mesmos limites auditados. A responsabilidade e a observabilidade devem ser preservadas em cada limite interno. Uma estrutura modular que esconda responsabilidades ou frustre a auditoria do sistema completo constitui camadas evasivas segundo a disposição seguinte e não satisfaz este requisito.
- **Proibição de camadas evasivas:** A complexidade não pode ser usada — por camadas técnicas, organizacionais, contratuais ou processuais — para frustrar auditoria, contestação ou correção. Este é o Piso de Direitos para a disciplina de princípio em [Capítulo Dois §5.2.4 (*Disciplina contra a Complexidade como Derrota*)](core_02.000_values_principles.md#524-complexity-as-defeat-discipline).
- **Alinhamento de protocolos:** A avaliação deve ser consistente com:
  - **[CS-4.315](corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md#cs-4315-comprehensibility-and-complexity-stewardship) (*Compreensibilidade e Gestão da Complexidade*) — *Compreensibilidade e gestão da complexidade***;
  - requisitos de implementação adotados para apresentação e arquitetura.

  Quando CS-4.315 (*Compreensibilidade e Gestão da Complexidade*) e uma implementação incorporada entrarem em conflito, prevalece o requisito com o [Efeito Protetor Mais Amplo](definitions/subcore_03.integrative_interpretation_and_compliance.md#defi-i8-fullest-protective-effect).

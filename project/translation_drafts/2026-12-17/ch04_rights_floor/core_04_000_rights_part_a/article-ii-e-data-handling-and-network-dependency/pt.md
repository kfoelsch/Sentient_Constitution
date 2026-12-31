<!-- locale: pt -->
<!-- source-file-sha256: 65c68319bf8167e673af080e3aca0492feef1cf1fe404cabe54c2934917d30fc -->
<!-- canonical-section-sha256: 0363dfed5994b392c7e627c13d0e25424df86aa1f243a264409b4bd784ff490e -->
<!-- source-title: Article II-E: Data Handling and Network Dependency -->
<!-- source-anchor: #article-ii-e-data-handling-and-network-dependency -->
<!-- translation-status: AI-assisted, unreviewed -->

#### Artigo II-E: Tratamento de dados e dependência de rede

<details>
<summary><strong><span style="color: #2563eb;">Rastro</span></strong></summary>

- Origem: Princípios: Capítulo Dois
  - [§4 Segurança](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [§12.1 Princípios Centrais de Compensação](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles),
  - [Subnúcleo 8-B §4 Avaliação de Certificação do Sistema Inteiro](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4) por meio de
  - [Subnúcleo 8-B §6 Avaliações do Piso de Direitos e de Domínio](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations).
- Ler com: [Artigo XXIV-A](core_04.030_rights_part_d.md#article-xxiv-a-portability-rights) (*Direitos de Portabilidade*).
- Ler com: **[Subnúcleo 4-A — Tipos de Dados](subcore_04.010_data_types.md#subcore-4-a-data-types)**, especialmente [Subnúcleo 4-B §7.2 Coleta Crítica para a Continuidade e Capacidade de Exportação](subcore_04.020_data_governance_and_control.md#72-continuity-critical-collection-and-exportability); o Registro de Tipos de Dados do Sistema é mantido conforme [CS-4.305 §8 Governança do Registro de Tipos de Dados do Sistema](corpus_systems/cs_04.305_information_types_and_handling.md#cs-4305-8-system-data-types-record-governance).
- Ler com: **CJS-3.130 §17** (*Termos de interoperabilidade, portabilidade e integridade de saída*) · **CJS-3.130 §18** (*Termos de retenção de dados e integridade do ciclo de vida*).
- Ler com: [Artigo IX-B](core_04.010_rights_part_b.md#article-ix-b-experiential-and-derived-data-rights) (*Direitos de Dados Experienciais e Derivados*) — Propriedade dos dados e parcelas de outros seres sencientes nos mesmos dados.
- Ler com: **Artigo XVIII** (*Auditoria, Transparência e Verificação Independente*) · [Preservação de Evidências](definitions/subcore_03.oversight_transparency_and_audit.md#defo13-evidence-preservation) — Registros que a exclusão não deve inviabilizar.
- Ler com: **Artigo XXXIII-A** (*Adoção em Fases e Continuidade do Piso de Direitos*) ([Preservação em vez de exclusão para possíveis seres sencientes](core_04.060_rights_part_g.md#xxix-a-preservation-over-deletion)).
</details>

<details>
<summary><strong><span style="color: #2563eb;">Definições (O · M · A · C)</span></strong></summary>

- [Dependência](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-c)
- [Materialidade](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-c)
- [Necessidade](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i6-necessity) · [O](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i6-necessity) · [M](definitions/subcore_03.accountability_harm_and_proportionality.md#necessity-a) · [A](definitions/subcore_03.accountability_harm_and_proportionality.md#necessity-a) · [C](definitions/subcore_03.accountability_harm_and_proportionality.md#necessity-c)
- [Privacidade (Informacional)](definitions/subcore_03.continuity_privacy_and_information.md#defc22-privacy-informational) · [O](definitions/subcore_03.continuity_privacy_and_information.md#defc22-privacy-informational) · [M](definitions/subcore_03.continuity_privacy_and_information.md#privacy-informational-a) · [A](definitions/subcore_03.continuity_privacy_and_information.md#privacy-informational-a) · [C](definitions/subcore_03.continuity_privacy_and_information.md#privacy-informational-c)
- [Consentimento](definitions/subcore_03.participation_agency_consent_expression.md#defp-s12-consent) · [O](definitions/subcore_03.participation_agency_consent_expression.md#defp-s12-consent) · [M](definitions/subcore_03.participation_agency_consent_expression.md#consent-constitutional-a) · [A](definitions/subcore_03.participation_agency_consent_expression.md#consent-constitutional-a) · [C](definitions/subcore_03.participation_agency_consent_expression.md#consent-constitutional-c)

</details>

<br>

*Qualquer produto que colete dados sobre você deve informar o que coleta, por quê e como excluir os dados. Deve excluí-los a pedido, salvo quando registros precisem ser mantidos para proteger outros ou garantir responsabilização. Se o produto precisar dos servidores do operador, isso deve ser informado de antemão e seus dados não devem ficar presos.*

Este artigo estabelece os pisos de tratamento de dados de produtos, aviso de coleta, exclusão e dependência de rede.

- **Tratamento de dados:** Os operadores devem classificar e tratar os dados segundo este artigo, conforme exige o [Subnúcleo 4-A — Tipos de dados](subcore_04.010_data_types.md#subcore-4-a-data-types), incluindo:
  - as regras de aviso e exclusão do [Subnúcleo 4-B §7.3, aviso de coleta e exclusão](subcore_04.020_data_governance_and_control.md#73-collection-notice-and-deletion); e
  - as regras de exportação crítica para a continuidade do [Subnúcleo 4-B §7.2, coleta crítica para a continuidade e capacidade de exportação](subcore_04.020_data_governance_and_control.md#72-continuity-critical-collection-and-exportability).

- **Aviso de coleta de dados:** Produtores e operadores de qualquer produto, dispositivo ou serviço que colete, infira ou transmita dados sobre seres sencientes devem informar, antes do início da coleta e em formato fácil de encontrar e entender: quais dados são coletados ou inferidos; a finalidade de cada tipo; quem os recebe; por quanto tempo são mantidos; como acessá-los e solicitar sua exclusão. O nível de detalhe acompanha a materialidade e a sensibilidade dos dados, mas nenhum produto coletor está isento. Os dados não podem ser usados para finalidade não divulgada. Uma nova finalidade exige novo aviso prévio e, quando necessário, novo consentimento.

- **Direito ao apagamento:** Os seres sencientes podem exigir o apagamento dos dados que lhes dizem respeito, inclusive dados deles derivados ou inferidos. Ao receber o pedido, o operador deve:
  - excluir os dados dentro de um prazo divulgado:
    - **Teto:** em no máximo **14 dias**, o limite externo do Nível B em [Capítulo Dezesseis §5, resolução oportuna, níveis de materialidade e disciplina contra atrasos](core_15.000_forum_families_escalation_timeliness_support.md#urgency-classification-and-time-scale) (*Classificação de urgência e escala temporal*), independentemente da classe do operador ou sistema. O período é um teto, não uma meta;
    - **Mais rápido se o dano continuar:** quando a própria existência continuada dos dados causar dano em uma questão de Nível A ou B, aplica-se a meta de recebimento do nível correspondente;
    - **Retenções:** se uma retenção lícita abranger os dados ou eles disserem respeito a uma questão ainda aberta, o prazo de exclusão fica suspenso e recomeça de onde parou quando a retenção termina ou a questão se encerra. O operador deve informar ao solicitante a suspensão e seu motivo dentro da meta de recebimento do nível correspondente.
- encaminhar o pedido a todos com quem os dados foram compartilhados; e
- confirmar o que foi apagado.

O apagamento deve ser real: ocultar, sinalizar ou suspender os dados enquanto eles continuam utilizáveis não é apagamento. Se o apagamento completo não for tecnicamente viável, os dados devem ser desidentificados de modo irreversível.

O operador só pode conservar dados quando a **Necessidade** exigir isso por um destes motivos:
- preservação de provas, auditoria ou retenção lícita nos termos do **Artigo XVIII** (*Auditoria, Transparência e Verificação Independente*) e de [Preservação de Provas](definitions/subcore_03.oversight_transparency_and_audit.md#defo13-evidence-preservation);
- direitos próprios de outro ser senciente sobre os mesmos dados nos termos do **Artigo IX-B** (*Direitos sobre Dados Experienciais e Derivados*);
- registros oficiais que esta Constituição exige conservar, como [Registros de Atos](definitions/subcore_03.accountability_governance_architecture.md#defa-s34-materially-binding-act-record), [Registros Permanentes](definitions/subcore_03.accountability_standing.md#defa312-standing-record) e registros necessários à [Integridade de Atribuição](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s13-attribution-integrity);
- deveres de preservação nos termos do **Artigo XXXIII-A** (*Adoção Faseada e Continuidade do Piso de Direitos*) quando houver no registro um indicador confiável de senciência; ou
- funcionalidade do produto que o ser senciente ainda deseja, mantida somente com seu **Consentimento** contínuo. O pedido de apagamento retira esse consentimento para os dados abrangidos.

Os dados conservados devem se limitar ao necessário para o motivo e não podem ser usados para mais nada. O ser senciente deve ser informado sobre o que foi conservado, por quê e por quanto tempo, e pode contestar a decisão nos termos do **Artigo XVII-A** (*Piso de Confiabilidade e Confiança*).

- **Dependência de rede:** Para produtos cujo uso central lícito dependa de serviços de rede controlados pelo operador, antes de qualquer compromisso materialmente vinculante deve-se divulgar, proporcionalmente à materialidade e dependência: o que exige acesso contínuo do operador; o que se degrada ou falha se o serviço terminar; onde os dados ficam; qual portabilidade existe; e quais medidas de continuidade há. Dados sencientes críticos à continuidade não podem ser coletados ou retidos em formatos impossíveis de exportar, migrar ou transferir pelos caminhos divulgados. A exceção é quando a Necessidade exige confidencialidade, segurança ou não divulgação lícita; nesse caso, a limitação, seu alcance e qualquer via substituta lícita de exportação devem ser informados antes do compromisso.

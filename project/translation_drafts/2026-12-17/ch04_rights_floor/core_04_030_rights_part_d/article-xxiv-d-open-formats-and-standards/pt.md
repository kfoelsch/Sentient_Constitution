<!-- locale: pt -->
<!-- source-file-sha256: 30aaee79b095b24cbd057860d84040a195bccddc41fef8d7cb3a85d30ee36501 -->
<!-- canonical-section-sha256: 1214656add031928ceb02b4a24561889a28a36feaf97d0ef1d5a22353ed3e632 -->
<!-- source-title: Article XXIV-D: Open Formats and Standards -->
<!-- source-anchor: #article-xxiv-d-open-formats-and-standards -->
<!-- translation-status: AI-assisted, unreviewed -->

#### Artigo XXIV-D: Formatos e Padrões Abertos

<details>
<summary><strong><span style="color: #2563eb;">Rastreabilidade</span></strong></summary>

- Fundamentos: [Capítulo Dois §15.3 Aspiração de Abertura](core_02.040_stewardship_capacity_principles.md#153-openness-aspiration) (2.040 §15.3), [Capítulo Dois §7 Liberdade](core_02.000_values_principles.md#7-freedom-bounded-agency) (2.000 §7) e [§11 Estrutura de Mercado](core_02.010_values_principles_continuity_aim.md#11-market-structure).
- Leia com:
  - [Artigo XX](#article-xx-comprehensibility-and-complexity-stewardship) (*Compreensibilidade e Gestão da Complexidade*);
  - [Artigo XXIV-A](#article-xxiv-a-portability-rights) (*Direitos de Portabilidade*);
  - [Artigo XXIV-B](#article-xxiv-b-reciprocal-interoperability-boundaries) (*Limites Recíprocos de Interoperabilidade*);
  - [Artigo XXIV-C](#article-xxiv-c-anti-lock-in-rule) (*Regra contra Aprisionamento Tecnológico*);
  - **[Subcore 4-A](subcore_04.010_data_types.md#subcore-4-a-data-types) (*Tipos de Dados*) e [CS-4.305](corpus_systems/cs_04.305_information_types_and_handling.md#cs-4305-information-types-and-handling) (*Tipos e Tratamento de Informação*) — Tipos e tratamento de informação**;
  - **CJS-3.130 §17** (*termos de interoperabilidade, portabilidade e integridade da saída*).
</details>

<details>
<summary><strong><span style="color: #2563eb;">Definições (O · M · A · C)</span></strong></summary>

- [Aprisionamento Sistêmico](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s912-systemic-lock-in) · [O](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s912-systemic-lock-in) · [M](definitions/subcore_03.continuity_systems_institutions_charters.md#systemic-lock-in-a) · [A](definitions/subcore_03.continuity_systems_institutions_charters.md#systemic-lock-in-a) · [C](definitions/subcore_03.continuity_systems_institutions_charters.md#systemic-lock-in-c)
- [Dependência](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-c)
- [Proporcionalidade](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality) · [O](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality) · [M](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-a) · [A](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-a) · [C](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-c)
</details>

<br>

*Em termos simples: os sistemas devem usar formatos, interfaces e protocolos abertos, que qualquer pessoa possa ler e implementar sem autorização ou taxas, salvo quando nenhuma opção aberta atende à necessidade. A saída deve sempre oferecer um formato aberto quando isso for viável. Esta regra vincula sistemas, não pessoas que escolhem formatos para suas próprias obras; formato aberto não significa conteúdo aberto.*

Este Artigo estabelece o patamar de formatos abertos exigido dos sistemas:

- **Preferência por abertura:** Os sistemas devem usar formatos, interfaces e protocolos abertos. A obrigação aumenta conforme o impacto material e a dependência.
- **O que é aberto:** Um formato, interface ou protocolo é aberto quando sua especificação completa é pública; qualquer pessoa pode implementá-lo sem autorização, taxas ou royalties; e nenhuma parte pode alterá-lo unilateralmente, ou outras pessoas podem bifurcá-lo e mantê-lo livremente se essa parte deixar de apoiá-lo. Formatos documentados que falhem em qualquer desses critérios são fechados para este subartigo, embora sejam preferíveis aos não documentados.
- **Deveres por camada:**
  - **Saída:** As vias de exportação e migração do **Artigo XXIV-A** (*Direitos de Portabilidade*) devem oferecer ao menos um formato aberto sempre que ele puder transportar os dados sem perda material de estrutura, metadados, relações ou fidelidade.
  - **Interoperabilidade:** Os limites de integração do **Artigo XXIV-B** (*Limites Recíprocos de Interoperabilidade*) devem usar, por padrão, padrões e protocolos abertos; opções fechadas só podem ser usadas quando justificadas por este subartigo.
  - **Formatos internos e nativos:** Os sistemas devem preferir formatos abertos para armazenamento e trabalho nativo. Um formato fechado exige justificativa tanto mais forte quanto maiores forem o impacto material e a dependência.
  - **Dados voltados ao público:** Dados publicados para acesso público — inclusive os Tipos O, E e W conforme **[Subcore 4-A — Tipos de Dados](subcore_04.010_data_types.md#subcore-4-a-data-types) e [CS-4.305](corpus_systems/cs_04.305_information_types_and_handling.md#cs-4305-information-types-and-handling) (*Tipos e tratamento de informação*)** — devem, por padrão, ser publicados em formatos abertos.
- **Formatos fechados justificados:** Um formato, interface ou protocolo fechado só se justifica quando nenhuma alternativa aberta satisfaz uma exigência material, como fidelidade, desempenho, segurança, acessibilidade ou função especializada. Quando usar uma opção fechada, o sistema deve registrar a justificativa de forma auditável; oferecer a melhor exportação aberta disponível e divulgar suas perdas; documentá-la o suficiente para permitir migração ou depositar a documentação em custódia independente; e rever periodicamente a escolha, inclusive a cada certificação ou revalidação de impacto material, à medida que amadurecem alternativas abertas. Conveniência, economia operacional ou posição estabelecida não bastam, por si sós, para justificar formato fechado. Um formato fechado cujo efeito principal seja impedir saída ou mudança viola o **Artigo XXIV-C** (*Regra contra Aprisionamento Tecnológico*).
- **Transição de Adoção:** Um sistema já em operação quando este subartigo começar a se aplicar deve divulgar um plano de migração e cumprir, por padrão, os deveres de interoperabilidade, formato interno e dados públicos no prazo de **um ano**.
  - Os adotantes podem definir outro prazo de Transição de Adoção para classes de sistemas, com justificativa publicada, por meio da incorporação em [Capítulo Vinte e três](core_22.000_incorporation.md).
  - Uma prorrogação por circunstâncias excepcionais só pode ser concedida mediante justificativa documentada, revisável e limitada no tempo, conforme os requisitos aplicáveis de ônus de justificação.
  - O dever de saída não está sujeito à Transição de Adoção.
- **Âmbito e limites:** Este subartigo vincula sistemas. Não determina quais formatos pessoas sencientes devem usar em suas próprias obras, embora as incentive a preferir formatos abertos. Os sistemas não podem exigir que indivíduos usem formatos fechados quando um formato aberto atender às suas necessidades. Formatos abertos não significam conteúdo aberto; permanecem intactas a confidencialidade, a criptografia e as proteções de tratamento de todos os tipos de dados do Subcore 4-A (*Tipos de Dados*). A abertura não prevalece sobre **Segurança**, **Verdade**, confidencialidade justificada ou restrições de segurança, em conformidade com o **Capítulo Dois §15.3** (*Aspiração de Abertura*).


**Previous file:** [core_04.020_rights_part_c.md](core_04.020_rights_part_c.md)

**Next file:** [core_04.040_rights_part_e.md](core_04.040_rights_part_e.md)

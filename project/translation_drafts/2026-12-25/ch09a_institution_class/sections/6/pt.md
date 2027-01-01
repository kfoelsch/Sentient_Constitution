<!-- locale: pt -->
<!-- source-file-sha256: f3344c49915409bdf5b707fb699b18cd45f1fc4891649dc50d2cf7f55a3c4f89 -->
<!-- canonical-section-sha256: 7fd47c7ab5be843b2abac64e9f74980656296a16ad22135da6b491b2d083076a -->
<!-- source-title: 6. Classification as Steward -->
<!-- source-anchor: #6-classification-as-steward -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="6-classification-as-steward"></a>
### 6. Classificação como guardião

<details>
<summary><strong><span style="color: #2563eb;">Rastreamento</span></strong></summary>

- A montante:
  - **Redação e funções:**
    - [CJS-23.105 §8](corpus_joint_structure/cjs_23.105_drafting_contracts.md#cjs-23105-8-two-layer-definition-contract-binding-abstraction--owner-detail) (*Contrato de definição em duas camadas (abstração vinculante e detalhe do titular)*);
    - [CJS-3.105 §0](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#cjs-3105-0-cross-band-role-definition-preface-and-standing-competency-bar-and-clearance-interface) (*Prefácio da definição de funções*);
    - [Guardião de sistema crítico](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#critical-system-steward);
    - [Função de custódia](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#stewardship-role);
  - **Classes:**
    - [Subnúcleo 8-A §6 Tipos de dependência](subcore_08.010_system_classification.md#6-dependency-types-dep-ap);
    - [Subnúcleo 8-A §4 Determinação da classe do sistema](subcore_08.010_system_classification.md#4-finding-the-system-class).
- A jusante: [§7 Níveis de criticidade da custódia](#7-stewardship-criticality-levels); [CS-19.305 §13 Relação com as classes de sistemas](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-13-relationship-to-system-classes).
- Ler em conjunto com:
  - [Subnúcleo 8-A §3.3 Prazos de sobrevivência](subcore_08.010_system_classification.md#33-survival-timeframes), [Subnúcleo 8-G §9.1 Falha e resiliência](subcore_08.070_duties_by_system_class.md#91-failure-and-resilience), e [Continuidade](subcore_08.070_duties_by_system_class.md#92-continuity);
  - **CJS-3.130 §16** (*integridade e divulgação de dependências*);
  - [CS-D03](corpus_systems/cs_00.305_registry_and_reading_rules.md#domain-topic-owner-map-cs-d) (*Níveis de custódia de sistemas críticos*).

</details>

<br>

*Em termos simples: a condição de guardião acompanha a classe do sistema que você realmente opera, recupera ou controla. A Classe A ou B, ou uma dependência Dep-A ou Dep-B de uma delas, torna você Guardião de Sistema Crítico. A Classe C só conta se você se tornou um gargalo. Os quatro testes abaixo demonstram essa relação e não formam uma segunda classificação.*

O papel de [Guardião de sistema crítico](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#critical-system-steward) determina quem conta como guardião. Esta seção acrescenta os testes no nível dos sistemas que especificam esse papel. [§7 Níveis de criticidade da custódia](#7-stewardship-criticality-levels) determina a exigência dos deveres.

Os testes usam o [Registro de classificação do sistema](definitions/subcore_03.continuity_system_certification.md#defc-s83-system-classification-record) do sistema afetado, sua **classe de impacto** ([Subnúcleo 8-A §4 Determinação da classe do sistema](subcore_08.010_system_classification.md#4-finding-the-system-class)) e seus **tipos de dependência** ([Subnúcleo 8-A §6 Tipos de dependência](subcore_08.010_system_classification.md#6-dependency-types-dep-ap)). Não criam uma escala separada de classes de sistemas. As regras de propriedade e cadeia constam de [CS-19.305 §13 Relação com as classes de sistemas](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-13-relationship-to-system-classes).

Uma organização é **Guardião de Sistema Crítico** se qualquer destas condições for verdadeira:

- **Exerce a custódia de um sistema de Classe A ou B:** custodiar um sistema significa operá-lo, governá-lo, recuperá-lo ou deter autoridade material sobre ele.
- **Exerce a custódia de uma dependência Dep-A ou Dep-B de um sistema de Classe A ou B:** isso inclui um componente concentrado, uma camada de infraestrutura ou uma via de restauração sem a qual esses sistemas não podem operar, ser recuperados ou governados. Veja [Subnúcleo 8-A Dep-A](subcore_08.010_system_classification.md#dep-a-absolute-dependency) e [Subnúcleo 8-A Dep-B](subcore_08.010_system_classification.md#dep-b-operational-dependency).
- **Exerce a custódia de um sistema ou dependência de Classe C e satisfaz pelo menos um indicador de relação:** é o caso de «Classe C condicionada».
  - **Gargalos:** a organização costuma ser um gargalo para dependentes de Classe A ou B, ou para a coordenação de Classe C que os seres sencientes não podem substituir no prazo exigido.
  - **Dano comparável:** também se aplica quando a falha ou retirada da organização prejudicaria os dependentes tanto quanto uma falha de Classe B, impedindo-os de manter a função essencial mesmo em modos degradados.

Outras regras decorrentes:

- Um operador de Classe C que não satisfaz indicador de relação permanece sob os deveres ordinários de sua classe em [Subnúcleo 8-G Duties Deveres por classe de sistema](subcore_08.070_duties_by_system_class.md#subcore-8-g-duties-by-system-class), sem a camada adicional de **CS-19.305** (*Custódia de sistemas críticos*).
- Se uma camada de Classe C se tornou indispensável para uma função de Classe A ou B, reclassifique o sistema segundo [Subnúcleo 8-A §5.2 Classe B](subcore_08.010_system_classification.md#52-class-b-critical-high-dependency-systemically-significant-systems) e aplique a presunção de Classe A ou B.
- As Classes L e P, por si sós, não tornam uma organização guardiã.

**Indicadores de relação.** Qualquer um basta para demonstrar a relação de Classe A/B ou de Classe C condicionada. Nenhum substitui a determinação da classe do sistema:

- Possui controle exclusivo ou altamente concentrado sobre operação, manutenção ou componentes críticos.
- Detém conhecimento, acesso ou autoridade que ninguém mais pode fornecer para continuidade ou recuperação.
- É um gargalo em vias de intervenção, sobreposição ou restauração que não podem ser contornadas no prazo exigido.
- Sua falha criaria risco no nível do sistema comparável à falha parcial da classe afetada.

**Nem todo fornecedor.** Um fornecedor de [Subnúcleo 8-A Dep-L](subcore_08.010_system_classification.md#dep-l-limited-dependency) ou [Subnúcleo 8-A Dep-P](subcore_08.010_system_classification.md#dep-p-no-meaningful-external-dependency), ou outro colaborador limitado e substituível, não se torna guardião apenas por aparecer em uma cadeia de dependência A/B.

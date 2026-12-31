<!-- locale: pt -->
<!-- source-file-sha256: 1a9d5309109de53295d682ad01188bca3edfd43fe4479a32021605f689f0066f -->
<!-- canonical-section-sha256: 510c8e147dd75d64fdbf5447182895a0d10263efe0a0dacf13c04936a7b57a07 -->
<!-- source-title: 7. Record Custody and Opening Authority -->
<!-- source-anchor: #7-record-custody-and-opening-authority -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="7-record-custody-and-opening-authority"></a>

### 7. Custódia e autoridade de abertura do registro

<details>
<summary><strong><span style="color: #2563eb;">Rastreabilidade</span></strong></summary>

- Fontes anteriores:
  - **Princípios:**
    - [Capítulo Seis §3 Requisito constitucional de quatro assentos](core_06.000_functional_independence_separation_of_duties.md#3-four-seat-constitutional-requirement) (6.000 §3) (*requisito de princípio aplicado aos Registros; não pode ser estreitado aqui*);
    - [Capítulo Dois §19.3 Detecção e revisão plural](core_02.050_governance_incentive_application.md#193-misalignment-detection) (2.050 §19.3);
  - **Este arquivo:**
    - [§4.2](#42-silence-is-the-default) (*gatilho verificado; aviso ao sujeito*);
    - [§6.1](#61-minimum-record-contents) (*conteúdo mínimo*);
    - [§6.4](#64-versioning) (*versões*);
    - [§4.7](#47-forum-boundary) (*fóruns podem abrir, atualizar, corrigir ou afastar*);
  - **Definições e provas:**
    - [Subnúcleos 3-A a 3-C](subcore_03.010_definition_structure.md) (*registro, verificação e rastreabilidade*);
    - [Preservação de provas](definitions/subcore_03.oversight_transparency_and_audit.md#defo13-evidence-preservation) (*cadeia de custódia de provas*).
- Componentes da Tétrade: **responsabilização** (agente nomeado responde por cada entrada); **supervisão** (ninguém verifica sua própria alegação). Fins: **Florescimento** e **Continuidade**.
- Ler com:
  - **Cartas de Sistemas e Instituições:**
    - [*Carta de Sistema*](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s911-system-charter) e
    - [*Carta Institucional*](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s96-institutional-charter) (*documentos de escopo publicados cujo Mapa nomeia autoridade e custodiante*);
    - [Capítulo Cinco §6 Mapa de Funções da Carta e custódia de Registros](core_05.000_charters.md#6-the-charter-role-map-and-standing-record-custody) (5.000 §6);
    - **CI-6.205 §6** (*Conteúdo, revisão e modelo de formação de Cartas*) — campo de custódia dos Registros.
  - **Assentos e mapas de funções:**
    - [Subnúcleo 6-A — **Subnúcleo 6-A §3** *Alocação de assentos e separação funcional*](subcore_06.010_constitutional_lanes.md#3-seat-placement-and-functional-separation) (*alocação exigida no Mapa; separação de deveres*);
    - **CI-6.205 §2** (*Separação funcional e alocação institucional*) ;
    - **CI-6.205 §3** (*cadeia de autoridade e controles de delegação*);
    - [Subnúcleo 6-A §7 Catálogo de assentos — arquétipos de funções e limites operacionais](subcore_06.010_constitutional_lanes.md#7-seat-catalog--process-role-archetypes-and-operational-boundaries) — os quatro assentos do registro como tipos 1–4, com regra de assento errado.
  - **Investigação e reserva:**
    - [Subnúcleo 6-A §9 Sem autoinvestigação](subcore_06.010_constitutional_lanes.md#9-no-self-investigation) e
    - **CF-15.435 §9** (*Registros, encaminhamentos e vias de reserva*) para transferência de constatações verificadas;
    - [Subnúcleo 15-A — §6 Limites de competência inicial padrão](subcore_15.010_forum_intake_default_venue.md#6-lead-default-limits) (S15-A §7) (*reserva contra autojulgamento*);
  - **Custódia:**
    - [CS-19.305 §10 Ação atribuível inspecionável](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-103-inspectable-attributable-action) (*quem autorizou; o log não é o Registro de Status*);
    - [Capítulo Dois §16.5](core_02.040_stewardship_capacity_principles.md#165-duty-to-resist) (2.040 §16.5) (*parar, recusar, documentar, encaminhar*).
- Depois: [§8](#8-handling-a-standing-record) (*trabalho dos titulares após definir a custódia*); [Subnúcleo 10-D §3 Questão 2 mede só Registros inseridos sob esta seção e §8](subcore_10.040_standing_measurement.md#3-question-2--how-good-or-bad-was-it); [Subnúcleo 10-F Integração do status](subcore_10.060_standing_integration.md#subcore-10-f-standing-integration--question-3-what-follows) (S10-F) (*efeitos da Questão 3 rastreáveis a registro atribuído*).

</details>

<br>

*Em termos simples: esta seção aplica aos Registros a regra de quatro assentos de [Capítulo Seis §3 Requisito constitucional de quatro assentos](core_06.000_functional_independence_separation_of_duties.md#3-four-seat-constitutional-requirement). Solicitar, verificar, escrever e guardar o Registro e ouvir contestação são funções separadas. A unidade que verifica nunca registra nem julga a contestação ([§7.1 Separação de deveres](#71-separation-of-duties)). A Carta do Sistema ou Institucional nomeia cada titular pelo Mapa de Funções de [Capítulo Cinco §6 Mapa de Funções da Carta e custódia de Registros](core_05.000_charters.md#6-the-charter-role-map-and-standing-record-custody). A seção especifica exclusão do sujeito ([§7.4 Sem autocustódia](#74-no-self-custody)), diferença para operadores e partes interessadas ([§7.5 Dois tipos de Registro por sujeito](#75-two-kinds-of-standing-record-by-subject)) e custodiante em conflito num só Registro ([§7.6 Custodiante em conflito num único Registro](#76-conflicted-custodian-on-a-single-standing-record)); rota sem assento nomeado ([§7.7 Quando uma Carta do Sistema ou Institucional deixa assento sem nome](#77-when-a-system-charter-or-institutional-charter-leaves-a-seat-unnamed)) ou sem Carta aplicável ([§7.8 Alternativa quando nenhuma Carta do Sistema ou Institucional alcança o Registro](#78-fallback-when-no-system-charter-or-institutional-charter-reaches-the-standing-record)); adaptação a trabalho informal e pequeno ([§7.9 Registros informais e de pequeno escopo](#79-informal-and-small-scope-records)); e quem pode ocupar assentos e seus testes ([§7.10 Quem pode ocupar assento de Registro](#710-who-may-hold-a-standing-record-seat)). [§8 Manuseio de um Registro de Status](#8-handling-a-standing-record) diz o que fazem após a custódia ser definida.*


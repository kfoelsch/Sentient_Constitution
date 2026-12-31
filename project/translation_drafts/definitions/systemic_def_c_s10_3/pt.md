# Def.C-S10.3 - pt

<!-- AI-assisted draft, unreviewed. Source: definitions/capture_and_resistance.md, definition SHA-256 80f984458253bf2b8d675c5d4bf30a284cc9890c713698979591e837e7ed8826. -->

<a id="systemic"></a>

#### Def.C-S10.3 Sistêmico

<details>
<summary><strong><span style="color: #2563eb;">Rastreabilidade</span></strong></summary>

- Componente do grupo: [Efeitos sistêmicos e captura](../../../../z_subcore_definitions/subcore_03.continuity_capture_and_resistance.md#defc-s10-systemic-effects-and-capture).
- Ler com:
  - [Materialidade sistêmica](../../../../z_subcore_definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality),
  - [Dependência](../../../../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency),
  - [Risco](../../../../z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk),
  - [Falha em cascata](../../../../z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure), [Materialidade](../../../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality).

</details>

<br>

*Em termos simples, efeitos que surgem de como os sistemas interagem e dependem uns dos outros, não de uma parte isolada.*

- **O que é**
  - **Dentro do escopo:**
    - **Abrange efeitos de interações de sistemas e relações de Dependência, inclusive os decorrentes de [Dependência](../../../../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency):**
      - interação entre dois ou mais componentes;
      - propagação entre sistemas ligada à dependência;
      - retroalimentação entre componentes e dependências;
      - acúmulo de efeitos individuais abaixo do limiar.
    - Regra: avaliar efeitos das interações e relações de dependência dos sistemas.
    - Não é defesa: um efeito isolado não estabelece interação sistêmica.
  - **Fora do escopo:**
    - efeitos de um componente sem interação;
    - efeitos sem propagação entre sistemas ligada à dependência.
<a id="systemic-a"></a>
- **Como medir e avaliar**
  - **Medida primária:** [Família de medição da Continuidade](../../../../z_subcore_definitions/subcore_03.apex_continuity_aim.md#measuring-continuity-preamble-measurement-family) — *Seres sencientes e sistemas podem durar, ecologicamente, com confiabilidade e através de falhas?*

    **Avaliação primária: rastrear efeitos de interação entre**
    - componentes;
    - relações de Dependência [Dependência](../../../../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency);
    - ciclos de retroalimentação entre eles.

    Aplicar o rastreio quando a análise isolada subestimar vias de interação materiais para:
    - [Materialidade](../../../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality);
    - [Risco](../../../../z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk);
    - [Materialidade sistêmica](../../../../z_subcore_definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality).
  - Medida secundária: comedidas que revelam interações ignoradas pela análise de um componente:
    - [Materialidade sistêmica](../../../../z_subcore_definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality);
    - [Dependência](../../../../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency);
    - [Falha em cascata](../../../../z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure);
    - [Materialidade](../../../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality).

    Avaliação secundária: ao verificar os achados primários, usar cada medida relevante e incorporar os achados de interação e propagação à revisão de materialidade e risco. Não parar quando cada parte parecer boa isoladamente.
<a id="systemic-c"></a>
- **O que deve valer**
  - Falha primária: excluir padrões sistêmicos apenas porque nenhum elemento cruza o limiar, incluindo:
    - avaliação por componente sem avaliar interação;
    - propagação ligada à dependência não avaliada;
    - efeitos individuais abaixo do limiar avaliados isoladamente quando o acúmulo é material.
  - Falha secundária: encerrar a avaliação em elementos isolados quando [Materialidade sistêmica](../../../../z_subcore_definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality) ou a disciplina do grupo conjunto exige avaliar interação e propagação.

---

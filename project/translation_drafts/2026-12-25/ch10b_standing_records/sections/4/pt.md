<!-- locale: pt -->
<!-- source-file-sha256: 05652f8f707baa893f8f01b5c2cc8a29b64c70b1083397da1412afc5234b03a7 -->
<!-- canonical-section-sha256: 14abcb15ce8da25128f620065bdebe3966e29b77d1ecb052c353cff0e67e7ac7 -->
<!-- source-title: 4. Question 1 — What Happened? -->
<!-- source-anchor: #4-question-1--what-happened -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="4-question-1--what-happened"></a>


### 4. Questão 1 — O que ocorreu?

<details>
<summary><strong><span style="color: #2563eb;">Rastreabilidade</span></strong></summary>

- Fontes anteriores: [§3](#3-the-three-questions) (*estrutura das três perguntas*); [Subnúcleos 3-A a 3-C](subcore_03.010_definition_structure.md) (*registro, verificação e rastreabilidade de definições a resultados*).
- Componentes da Tétrade: **participação**; **supervisão** (contestabilidade e vias de recurso). Fins principais: **Florescimento** e **Continuidade** (registros rastreáveis que preservam constatações separadas para medição posterior).
- Desenvolvimentos posteriores:
  - [§4.2](#42-silence-is-the-default) a [§4.7](#47-forum-boundary) (*the Questão 1 rules*);
  - [§5](#5-question-1-event-type-guide--what-kind-of-help-or-harm-occurred) a [§8](#8-handling-a-standing-record) (*tipos de eventos, requisitos, custódia e manuseio*);
  - [Subnúcleo 10-D §3](subcore_10.040_standing_measurement.md#3-question-2--how-good-or-bad-was-it) a [Subnúcleo 10-D §8 medição da Questão 2](subcore_10.040_standing_measurement.md#8-unified-proportional-lequ-scale--contribution-and-violation-axes); e
  - [Subnúcleo 10-F Integração do status](subcore_10.060_standing_integration.md#subcore-10-f-standing-integration--question-3-what-follows) (S10-F) (*Questão 3*).

</details>

<br>

*Em termos simples: a Questão 1 estabelece relato delimitado e contestável do ocorrido. Identifica sujeito, evento ou padrão, período, fatos verificados e estado do registro antes de notas ou consequências. Ajuda e violações verificadas usam Registros separados para que uma não apague a outra. Não são pontuações de popularidade ou rótulos vagos.*

Um **Registro de Status** é o registro delimitado usado para sujeito, escopo funcional, período, estado de revisão e contexto decisório específicos. Antes da medição deve estabelecer:

- **Sujeito e tempo:**
  - a quem ou ao que se refere o Registro;
  - se trata de evento delimitado ou padrão definido;
  - quando e onde ocorreram conduta e efeitos relevantes;
- **Fatos e estado:**
  - quais fatos foram verificados e quais seguem disputados;
  - que provas, atribuição e via de contestação sustentam as constatações; e
  - o estado atual de revisão, correção e substituição do Registro.

O gráfico segue um evento para ver se aciona um Registro e o que este contém; as subseções enunciam cada regra. A ramificação «não» sai à direita do caminho principal.

```mermaid
flowchart TB
    SP1["&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"]
    SP2["&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"]
    E(["Evento<br/><br/>Evento delimitado ou padrão definido<br/>de conduta repetida"])
    D{"§4.3, §4.5, §6<br/>Gatilho verificado?"}
    O["§7 Abrir o registro<br/><br/>A autoridade nomeada aprova.<br/>Custodiante separado registra.<br/>§4.2 O sujeito é avisado"]
    C["§4 O que cada registro indica<br/><br/>Sujeito, escopo e período<br/>Um evento delimitado ou padrão definido<br/>Fatos verificados e disputados<br/>Provas, atribuição e contestação<br/>Estado de revisão, correção e substituição"]
    subgraph K["§4.1 Dois tipos de registro, nunca fundidos em pontuação líquida"]
        Con["§4.1 Registro de contribuição<br/><br/>Ajuda verificada<br/>Subnúcleo 10-D §4.2 Medida no eixo de Contribuição"]
        Vio["§4.1 Registro de violação<br/><br/>Dano verificado, inclusive falhas de responsabilização<br/>Subnúcleo 10-D §4.2 Medido no eixo de Violação"]
        Con ~~~ Vio
    end
    L["§4.4 Registros vinculados<br/><br/>Um sujeito pode ter vários registros ao longo do tempo.<br/>Remetem uns aos outros sem compensação"]
    X[["Subnúcleo 10-F — Questão 3<br/><br/>Fora deste arquivo<br/><br/>Consequências derivam dos registros<br/>e nunca os reescrevem"]]
    N["§4.3 Não acionam<br/><br/>Alegação, popularidade<br/>ou dissenso protegido"]
    S(["§4.2 O silêncio é o padrão<br/><br/>Sem registro. É o estado normal<br/>e nada diz sobre ninguém"])
    E --> D
    D ~~~ SP1
    SP1 ~~~ SP2
    D -->|Sim| O
    D -->|Não| N
    N --> S
    O --> C
    C --> K
    K --> L
    L -.->|"§4.1 — toda consequência<br/>deve remeter a um registro"| X
    style E fill:#1e293b,stroke:#64748b,color:#ffffff
    style N fill:#1e293b,stroke:#ea580c,color:#ffffff
    style S fill:#1e293b,stroke:#64748b,color:#ffffff
    style D fill:#1e293b,stroke:#ea580c,color:#ffffff
    style O fill:#1e293b,stroke:#ea580c,color:#ffffff
    style C fill:#1e293b,stroke:#db2777,color:#ffffff
    style Con fill:#1e293b,stroke:#db2777,color:#ffffff
    style Vio fill:#1e293b,stroke:#db2777,color:#ffffff
    style K fill:#0f172a,stroke:#64748b,color:#ffffff,stroke-dasharray: 5 5
    style L fill:#1e293b,stroke:#db2777,color:#ffffff
    style X fill:#1e293b,stroke:#9333ea,color:#ffffff
    style SP1 fill:none,stroke:none,color:#111111
    style SP2 fill:none,stroke:none,color:#111111
```


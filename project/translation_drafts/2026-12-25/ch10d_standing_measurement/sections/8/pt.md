<!-- locale: pt -->
<!-- source-file-sha256: ea0ca0b79dfa47394eda875aa282c7e9e457e98ac85f36c69b6e38b8ea17ac8c -->
<!-- canonical-section-sha256: 9ca49a8038abfb0ecb9ea4ba02bf90e5fb097d599954be66c90e88278cbecbbc -->
<!-- source-title: 8. Unified Proportional LEQU Scale — Contribution and Violation Axes -->
<!-- source-anchor: #8-unified-proportional-lequ-scale--contribution-and-violation-axes -->
<!-- translation-status: AI-assisted, unreviewed -->

### 8. Escala LEQU proporcional unificada — Eixos de Contribuição e Violação

<details>
<summary><strong><span style="color: #2563eb;">Guia de leitura (não operacional) — progressão por cinco</span></strong></summary>

> A escala usa progressão por cinco ancorada em `s` = 7 = um LEQU. Para cada eixo, a magnitude mínima do nível `s` é `5^(s−7)` LEQU para níveis 2 a 9. O nível 1 começa em zero. A implementação adotada pode publicar os limiares numéricos e exemplos de calibração. O nível 1 inclui uma base constitucional verificada no Eixo de Contribuição e perda verificada abaixo do primeiro limiar positivo no Eixo de Violação. A ausência de contribuição ou violação não é por si só registro `s` = 1.
>
> **Referência legível.** Com uma vida humana de 80 anos como exemplo de calibração, leia a coluna central para cima como benefício equivalente a uma vida inteira, tempo útil ou recursos e capacidade compatíveis com direitos acrescentados. Para baixo, leia perda, privação, desperdício ou fechamento de opções equivalentes. A quantidade de recursos por si só não conta. O resultado constitucional produzido ou evitado é determinante.

</details>

<details>
<summary><strong><span style="color: #2563eb;">Rastreabilidade</span></strong></summary>

- Fontes anteriores: [§6 Gramática de posições e escala compartilhada](#6-slot-grammar-and-shared-scaling).
- Ler com: [§7 Entradas constitucionais para atribuição de eixo](#7-constitutional-inputs-to-axis-assignment).

</details>

<br>

*Em termos simples, a **Tabela 2** coloca contribuição e violação verificadas na mesma escala proporcional de impacto. Níveis superiores indicam maior benefício ou perda constitucional integrada. Registros e eixos permanecem separados. A escala compara magnitudes, não valor moral, e nunca permite compensar dano com ajuda.*

O diagrama acompanha uma atribuição do início ao fim. Mostra a ordem das etapas, diferente da ordem da lista abaixo, que enuncia cada regra.

```mermaid
flowchart TB
    subgraph PRE["Use a Tabela 2 só após concluir os três passos"]
        direction LR
        P1["Pergunta 1<br/><br/>Confirma o ocorrido"]
        P2["§3–§5, §6.2 Pergunta 2<br/><br/>Mede benefício ou perda verificados"]
        P3["§7 Fontes constitucionais<br/><br/>Fontes necessárias identificadas"]
        P1 ~~~ P2 ~~~ P3
    end
    Dm["Dimensões de escala<br/><br/>Profundidade, alcance senciente,<br/>vulnerabilidade, duração,<br/>durabilidade ou irreversibilidade,<br/>alcance e importância constitucional"]
    K["Consequências verificadas<br/><br/>Avaliadas integralmente pelas dimensões de escala<br/>Lesão física, trauma psicológico, efeitos coercivos, privação ou perigo à liberdade, dano cumulativo e outros benefícios ou perdas reconhecidos"]
    E["Aplique Proporcionalidade<br/><br/>Estime o impacto LEQU integrado<br/>As dimensões orientam a estimativa sem bônus independentes"]
    A["Atribua um nível<br/><br/>Pela estimativa integrada e Tabela 2<br/>Explique como cada dimensão material afetou a estimativa e por que as omitidas não determinaram"]
    M["Toda atribuição deve cumprir<br/><br/>Rastreabilidade, auditabilidade, contestabilidade e Piso de Direitos aplicável<br/>Contribuição exige ainda não externalização e alinhamento constitucional"]
    D["Registre o caráter da conduta<br/><br/>Como descritores rastreáveis separadamente<br/>Podem determinar atribuição, intensidade da revisão, salvaguardas, reparação ou designação do Capítulo Treze"]
    G["Não eleve nem reduza o nível<br/><br/>Só por dever, negligência, intenção, ocultação, repetição, agravamento, coerção, violência, perigo à liberdade, possibilidade de correção ou consequência preferida<br/>Não infira caráter da magnitude nem o substitua pela magnitude verificada"]
    Q{"As consequências verificadas mudam o impacto LEQU integrado?"}
    Y(["O nível só muda até onde a nova estimativa o move"])
    N(["O caráter da conduta não muda o nível"])
    PRE --> Dm
    PRE --> K
    Dm --> E
    K --> E
    E --> A --> M
    M --> D
    M --> G
    D --> Q
    G --> Q
    Q -->|Sim| Y
    Q -->|Não| N
    style PRE fill:#0f172a,stroke:#64748b,color:#ffffff,stroke-dasharray: 5 5
    style P1 fill:#1e293b,stroke:#64748b,color:#ffffff
    style P2 fill:#1e293b,stroke:#64748b,color:#ffffff
    style P3 fill:#1e293b,stroke:#64748b,color:#ffffff
    style Dm fill:#1e293b,stroke:#64748b,color:#ffffff
    style K fill:#1e293b,stroke:#64748b,color:#ffffff
    style E fill:#1e293b,stroke:#db2777,color:#ffffff
    style A fill:#1e293b,stroke:#db2777,color:#ffffff
    style M fill:#1e293b,stroke:#ea580c,color:#ffffff
    style D fill:#1e293b,stroke:#db2777,color:#ffffff
    style G fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Q fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Y fill:#1e293b,stroke:#64748b,color:#ffffff
    style N fill:#1e293b,stroke:#64748b,color:#ffffff
```

Aplique a **Proporcionalidade** para estimar o impacto LEQU integrado com base em profundidade, escopo senciente, vulnerabilidade, duração, durabilidade ou irreversibilidade, alcance e criticidade constitucional. Essas dimensões moldam a estimativa LEQU; não são bônus independentes de slot.

- **Ordem e nível:**
  - Use a **Tabela 2** após a Pergunta 1 confirmar o ocorrido, a Pergunta 2 medir o benefício ou perda verificados, as **seções 3–5 e 6.2** serem aplicadas e as fontes constitucionais da **seção 7** serem identificadas.
  - Atribua um slot com base na estimativa LEQU integrada.
    - Explique como cada dimensão material de escala afetou a estimativa e por que as dimensões omitidas não foram determinantes.
    - Toda atribuição deve satisfazer:
      - rastreabilidade;
      - auditabilidade;
      - impugnabilidade; e
      - o Piso de Direitos aplicável.
    - A contribuição também deve satisfazer a não externalização e o alinhamento constitucional.
- **Caráter e consequências:**
  - Registre fatos sobre o caráter da conduta como descritores rastreáveis separadamente, nunca como mudanças de nível. A regra está em [§4.2.2 Como se registra a forma de causar dano](#422-how-the-way-a-harm-was-caused-is-recorded).
  - Avalie integralmente as consequências verificadas da ação ou curso de conduta por meio das dimensões materiais de escala, incluindo:
    - **Corporal e mental:**
      - lesão física;
      - trauma psicológico;
    - **Coerção e liberdade:**
      - efeitos coercivos;
      - privação ou perigo à liberdade;
    - **Cumulativo e outros:**
      - dano cumulativo; e
      - outro benefício ou perda constitucionalmente reconhecível.
  - Não infira o caráter da conduta a partir da magnitude nem substitua a magnitude verificada pelo caráter da conduta.

A **Tabela 2** lista os nove níveis em ordem. Cada linha indica o número `s`, quanto benefício acrescentado ou perda imposta alcança esse nível (com vida humana de 80 anos como exemplo de calibração) e o nome em cada eixo. Os limiares são iguais, mas os nomes ficam separados. Níveis de contribuição e violação são registros distintos e nunca se compensam.

| `s` | Calibração de vida humana de 80 anos — benefício acrescentado / perda imposta | Eixo de Contribuição | Eixo de Violação |
| ---: | --- | --- | --- |
| 1 | Menos de aproximadamente **9 dias** | **Contribuição Baseline Menor** — satisfação verificada do baseline constitucional para o escopo avaliado; qualquer melhoria mensurável permanece abaixo de `s` = 2. | **Impacto Constitucional Menor** — perda verificada ou prejuízo operacional abaixo de `s` = 2, inclusive defeito formal sem dano substantivo comprovado. |
| 2 | Aproximadamente **9–47 dias** | **Contribuição Baseline Pequena** — desempenho confiável e delimitado acima do piso mínimo neste nível de impacto. | **Impacto Constitucional Pequeno** — perda delimitada verificada neste nível de impacto. |
| 3 | Aproximadamente **47 dias–8 meses** | **Contribuição Positiva Substancial** — benefício demonstrável além do baseline neste nível de impacto. | **Impacto Constitucional Substancial** — perda substancial verificada neste nível de impacto. |
| 4 | Aproximadamente **8 meses–3,2 anos** | **Contribuição Positiva Significativa** — benefício verificado mais profundo, duradouro, repetido, sensível à vulnerabilidade ou mais amplo. | **Impacto Constitucional Significativo** — perda constitucional significativa verificada. |
| 5 | Aproximadamente **3,2–16 anos** | **Contribuição Positiva Séria de Administração Responsável** — administração responsável, coordenação, manutenção ou reparação duradoura, ou benefício sustentado comparável. | **Impacto Constitucional Sério** — perda constitucional séria verificada. |
| 6 | Aproximadamente **16–80 anos** | **Contribuição Positiva Maior de Administração Responsável** — benefício verificado de grande dimensão, próximo de um LEQU. | **Impacto Constitucional Maior** — perda verificada de grande dimensão, próxima de um LEQU. |
| 7 | Aproximadamente **1–5 vidas** (**80–400 anos**) | **Campeão Reconhecido** — pelo menos um LEQU de benefício verificado e alinhado à Constituição. | **Impacto Constitucional Grave** — pelo menos um LEQU de perda constitucional verificada. |
| 8 | Aproximadamente **5–25 vidas** (**400–2.000 anos**) | **Campeão Distinto** — benefício verificado que excede materialmente `s` = 7. | **Impacto Constitucional Gravíssimo** — perda verificada que excede materialmente `s` = 7. |
| 9 | Pelo menos **25 vidas** (**2.000+ anos**) | **Campeão Exemplar** — benefício verificado que excede materialmente `s` = 8. | **Impacto Constitucional Catastrófico** — perda verificada que excede materialmente `s` = 8. |

<details>
<summary><strong><span style="color: #2563eb;">Nota de interoperabilidade da implementação</span></strong></summary>

> Este recurso contém material de interoperabilidade para implementação. Apoia as categorias operacionais do arquivo e não cria sistema paralelo.

Os campos legíveis por máquina para exibição do slot (`sub_tier`, `sub_tier_display` e campos de exibição relacionados) estão definidos em [CH06_NINE_SLOT_STANDING_SCALE.md](implementation/CH06_NINE_SLOT_STANDING_SCALE.md) e [ch06_nine_slot_constants.json](implementation/ch06_nine_slot_constants.json). O mapa de quatro faixas da implementação continua sendo um apoio de interoperabilidade e não acrescenta uma coluna de faixa principal à **Tabela 2** operativa.

Um método de referência e atribuições desenvolvidas, inclusive para seres sencientes com pesos, pontos de estado salvo e sem mortalidade fixa, constam de [LEQU_CALIBRATION_REFERENCE.md](implementation/LEQU_CALIBRATION_REFERENCE.md). Esses cálculos não substituem limiares e regra proporcional da **seção 8**, não atribuem registro ativo nem decidem quem conta.

A implementação adotada pode publicar estimativas LEQU e rótulos associados a chaves. Esses auxílios não substituem limiares e regra proporcional da **seção 8** nem salvaguardas de designação do Capítulo Quatorze, salvo por alteração de **documento conforme**.

</details>

<!-- locale: pt -->
<!-- source-file-sha256: 973c9455109ccbe6530c066ba40b2f33546b8447a9d468422828af3fd30c0a7e -->
<!-- canonical-section-sha256: a38727b4d3a430737a251801e72cfb370ed01c71598150acb1dd50143a26e38e -->
<!-- source-title: 3. Overview: The Five Pushes and the Phase-Gate Loop -->
<!-- source-anchor: #3-overview-the-five-pushes-and-the-phase-gate-loop -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="3-overview-the-five-pushes-and-the-phase-gate-loop"></a>
### 3. Visão geral: os cinco esforços e o ciclo de verificação das etapas

<details>
<summary><strong><span style="color: #2563eb;">Rastreabilidade</span></strong></summary>

- Origem: [Artigo XXXIII](core_04.060_rights_part_g.md#article-xxxiii-adoption-transition-governance-continuity-and-re-baselining) (*Governança, continuidade e redefinição de referência na transição de adoção*) e [Artigo XXV-E](core_04.040_rights_part_e.md#article-xxv-e-recognized-sentients-and-non-territorial-participation) (*Seres sencientes reconhecidos e participação não territorial*).
- Ler com: [Etapa da transição de adoção](definitions/subcore_03.continuity_adoption_and_transition.md#defo-i1-adoption-transition-gate).

</details>

<br>

*Em termos simples: toda transição de adoção começa no primeiro dia com deveres de contenção e medição inicial, realiza cinco esforços paralelos ajustados à realidade do adotante, verifica o progresso em etapas verificadas, usa vias de saída legais se uma etapa estagnar e termina quando a Carta de Adoção assume.*

As setas mostram de que depende cada esforço. Elas não significam que um termine antes de começar o seguinte: os cinco correm em paralelo. O círculo A marca onde a via de saída retorna ao **Esforço 1** (*Mapear o cenário legado*).

```mermaid
flowchart TB
    A2((A))
    Start(["Dia 1: o documento de adoção entra em vigor<br/><br/>Os deveres de contenção vinculam, o Registro da transição de adoção é aberto e as medidas iniciais são tomadas"])

    P1["§4 Esforço 1: Mapear o cenário legado<br/><br/>Inventariar instituições, sistemas, centros de poder, lacunas e interfaces externas existentes"]
    P2["§5 Esforço 2: Mapear e compatibilizar qualificações com funções constitucionais<br/><br/>Associar credenciais legadas a funções constitucionais com habilitações provisórias, adaptação e vias não legadas"]
    P3["§6 Esforço 3: Criar instituições públicas constitucionais<br/><br/>Estabelecer escritórios habilitadores do capítulo sete, fóruns, supervisão, auditoria e reparação"]
    P5["§8 Esforço 5: Alinhar novas instituições e sistemas desde o primeiro dia<br/><br/>Alinhar todas as novas instituições, sistemas e ampliações materiais desde o dia 1"]
    P4["§7 Esforço 4: Transicionar instituições e sistemas legados<br/><br/>Renovar suas cartas e migrá-los por ordem de prioridade sem ano de interrupção, com remediação de ativos irreparáveis"]

    Culture["§9 Capacidade, força de trabalho e preparo cívico<br/><br/>Treinamento de responsáveis, alfabetização pública e hábitos eficazes de contestação e relato"]
    Gate{"§10 Etapa verificada e verificação de prontidão para aplicação"}
    Offramp["Artigo XXXIII-F: Via de saída ou redefinição de referência<br/><br/>Reparar a verificação falha; ajustar datas ou responsáveis sem baixar o piso nem mudar a medida inicial"]
    End(["Estado estável: publicar a Carta de Adoção<br/><br/>Os poderes provisórios expiram e o Registro da transição de adoção é arquivado"])
    A1((A))

    M["&nbsp;"]
    A2 ~~~~~ P4
    A2 --> P1
    Start --> P1
    Start ~~~ M
    Start ~~~ M
    Start ~~~ M
    Start ~~~ M
    Start ~~~ M
    Start ~~~ M
    Start ~~~ M
    Start ~~~ M
    Start ~~~ M
    Start --> P2
    Start --> P5
    P1 --> P4
    P1 --> P3
    M ~~~ P3
    P2 --> P3
    P3 --> P4
    P3 --> Culture
    P3 --> P5
    P4 --> Gate
    P4 --> Culture
    P5 --> Culture
    P5 --> Gate
    Culture --> Gate
    Gate -- "Estagnado ou falho" --> Offramp
    Gate -- "Critérios atendidos" --> End
    Offramp --> A1

    style Start fill:#1e293b,stroke:#2563eb,color:#ffffff
    style P1 fill:#1e293b,stroke:#16a34a,color:#ffffff
    style P2 fill:#1e293b,stroke:#0f766e,color:#ffffff
    style P3 fill:#1e293b,stroke:#16a34a,color:#ffffff
    style P4 fill:#1e293b,stroke:#16a34a,color:#ffffff
    style P5 fill:#1e293b,stroke:#16a34a,color:#ffffff
    style Culture fill:#1e293b,stroke:#0f766e,color:#ffffff
    style Gate fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Offramp fill:#1e293b,stroke:#9333ea,color:#ffffff
    style End fill:#1e293b,stroke:#2563eb,color:#ffffff
    style A1 fill:#1e293b,stroke:#64748b,color:#ffffff
    style A2 fill:#1e293b,stroke:#64748b,color:#ffffff
    style M fill:none,stroke:none,color:#111111
```

**Escala por tipo de adotante:** os cinco esforços não formam uma sequência uniforme; seu peso depende da realidade inicial do adotante:

- **Adotantes de orientação virtual e não territoriais** ([Artigo XXV-E](core_04.040_rights_part_e.md#article-xxv-e-recognized-sentients-and-non-territorial-participation) (*Seres sencientes reconhecidos e participação não territorial*)): muitas vezes têm poucas instituições públicas legadas a migrar, então:
  - **Esforço 2** (*Mapear e compatibilizar qualificações com funções constitucionais*), **Esforço 3** (*Criar instituições públicas constitucionais*) e **Esforço 5** (*Alinhar novas instituições e sistemas desde o primeiro dia*) assumem a carga principal; e
  - **Esforço 1** (*Mapear o cenário legado*) concentra-se no mapeamento de interfaces e pontos de atrito com jurisdições externas que não adotaram a Constituição.
- **Adotantes territoriais:** órgãos adjudicativos, agências, serviços públicos e infraestrutura legada devem migrar sem interromper serviços essenciais à sobrevivência, então:
  - **Esforço 1** (*Mapear o cenário legado*) e **Esforço 4** (*Transicionar instituições e sistemas legados*) têm cargas de trabalho elevadas; e
  - **Esforço 2** (*Mapear e compatibilizar qualificações com funções constitucionais*), **Esforço 3** (*Criar instituições públicas constitucionais*) e **Esforço 5** (*Alinhar novas instituições e sistemas desde o primeiro dia*) operam junto a eles.
- **Adotantes federados e parciais:** os regimes membros compartilham parte do trabalho e fazem o restante por conta própria:
  - **coordenado entre regimes membros:** os padrões de qualificação compartilhados de **Esforço 2** (*Mapear e compatibilizar qualificações com funções constitucionais*) e as instituições públicas compartilhadas de **Esforço 3** (*Criar instituições públicas constitucionais*); e
  - **a cargo de cada membro:** sua própria migração sob **Esforço 1** (*Mapear o cenário legado*) e **Esforço 4** (*Transicionar instituições e sistemas legados*).

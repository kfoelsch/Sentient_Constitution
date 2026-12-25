<!-- locale: pt -->
<!-- source-file-sha256: 12b5f535466e3c1c5e2ebf2af9154889d3d47c89cfde218fdb504301e8c1000c -->
<!-- canonical-section-sha256: 437eade4d508ba33838b3a5709c04d491f139b8c40673647d874a98662d6afa0 -->
<!-- source-title: 3.7 The Process at a Glance -->
<!-- source-anchor: #37-the-process-at-a-glance -->
<!-- translation-status: AI-assisted, unreviewed -->

#### 3.7 O processo em visão geral

O diagrama acompanha uma Parte Operadora desde a pergunta sobre se ela é material para outros sencientes até a publicação e atualização correta de sua Carta do Sistema ou Carta Institucional. Se um problema não for corrigido dentro do prazo de resolução, o processo de elaboração da carta o encaminha para uma revisão regulada fora deste capítulo. As seções seguintes explicam cada etapa nessa mesma ordem.

<details>
<summary><strong><span style="color: #2563eb;">Orientação de leitura (não operativa): como ler o diagrama</span></strong></summary>

> Em termos simples: ninguém concede uma Carta do Sistema ou Carta Institucional e ninguém precisa de permissão para formar uma organização. Uma Parte Constituída cuja atividade seja material para outros publica o que declara ter autoridade para fazer e quem ocupa cada assento; os titulares de seus cargos principais são verificados. Se um titular não passar, ele é substituído ou a causa é corrigida, e a Parte Constituída continua. Se a falha ainda não for corrigida quando vencer o prazo de resolução, um fórum pode revisar a Parte Constituída, começando pela medida mais branda que proteja os demais. Reduzir a Parte Constituída para abaixo da Classe L ou dissolvê-la só ocorre se as medidas mais brandas falharem. Uma Parte Constituída dissolvida não pode voltar enquanto o bloqueio estiver vigente.
>
> As setas contínuas mostram o caminho principal. As setas pontilhadas mostram exceções e transferências, identificadas pela seção que as autoriza. As caixas com barras duplas laterais pertencem a outro capítulo ou ao texto de implementação incorporado. O diagrama não acrescenta dever, assento ou campo, e nenhuma etapa concede permissão.

</details>

<br>

```mermaid
flowchart TB
    Q{"§3 O que você faz pode afetar materialmente outros sencientes?<br/>(Classe L ou superior)"}
    C["§5, §6 Publique sua Carta do Sistema ou<br/>Carta Institucional<br/><br/>Finalidade, limites, quem depende dela,<br/>quem a altera, quem ocupa cada assento"]
    H["§7 Publique a declaração dos titulares de cargos<br/><br/>Quem ocupa os cargos principais, quem os controla<br/>e como essas pessoas são recompensadas"]
    K["§9 Mantenha-a fiel à realidade<br/><br/>Revise conforme o cronograma<br/>Corrija toda divergência de forma transparente"]
    X[["Capítulo Oito — Certificação de alinhamento<br/><br/>Compara o âmbito com a operação real<br/><br/>Fora deste capítulo"]]
    P["Classe P: a Carta do Sistema ou<br/>Carta Institucional é facultativa<br/><br/>Publicá-la não cria deveres<br/>neste capítulo<br/><br/>§4 Ninguém precisa de permissão para começar"]
    D{"§7 A verificação de formação foi aprovada?"}
    F["§8 Um titular não passou na verificação de formação<br/><br/>Corrija a falha, não a Parte Constituída:<br/>substitua o titular ou corrija a causa<br/>Um prazo curto para responder,<br/>um prazo maior para resolver"]
    W{"§8 O prazo de resolução ainda está correndo?"}
    R[["Subnúcleo 12-C — Revisão estrutural<br/><br/>Só o foro decide<br/>Medida mais leve que protege outros<br/><br/>Subnúcleo do capítulo doze"]]
    E[["Subnúcleo 12-C — Reduzir abaixo da Classe L ou dissolver<br/><br/>Dissolução como último recurso<br/>§8.5 Parte dissolvida não retorna enquanto a trava vigorar<br/><br/>Subnúcleo do capítulo doze"]]
    Q -->|"Sim"| C
    Q -->|"Não"| P
    P -.->|"Torna-se material ou declara conformidade — §3"| C
    C --> H
    H --> D
    D -->|"Sim"| K
    D -.->|"Não"| F
    F --> W
    W -.->|"Sim: corrigida, verifique novamente"| D
    W -.->|"Não: ainda não resolvida — §8.7"| R
    R -.->|"As medidas mais brandas falharam"| E
    K -.->|"§9"| X
    style Q fill:#1e293b,stroke:#2563eb,color:#ffffff
    style C fill:#1e293b,stroke:#2563eb,color:#ffffff
    style H fill:#1e293b,stroke:#db2777,color:#ffffff
    style K fill:#1e293b,stroke:#2563eb,color:#ffffff
    style X fill:#1e293b,stroke:#16a34a,color:#ffffff
    style P fill:#1e293b,stroke:#64748b,color:#ffffff
    style D fill:#1e293b,stroke:#db2777,color:#ffffff
    style F fill:#1e293b,stroke:#db2777,color:#ffffff
    style W fill:#1e293b,stroke:#db2777,color:#ffffff
    style R fill:#1e293b,stroke:#16a34a,color:#ffffff
    style E fill:#1e293b,stroke:#16a34a,color:#ffffff
```

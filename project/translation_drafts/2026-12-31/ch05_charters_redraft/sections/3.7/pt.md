<!-- locale: pt -->
<!-- source-file-sha256: 47e37bcba9b846239888f7457311d86ae850169f089ab54968e71675b0a4c4dd -->
<!-- canonical-section-sha256: 437eade4d508ba33838b3a5709c04d491f139b8c40673647d874a98662d6afa0 -->
<!-- source-title: 3.7 The Process at a Glance -->
<!-- source-anchor: #37-the-process-at-a-glance -->
<!-- translation-status: AI-assisted, unreviewed -->
<!-- translation-tool: Claude Sonnet, 2026-12-31; checked against the English by a separate Claude Sonnet pass -->

#### 3.7 O processo em resumo

O diagrama acompanha uma Parte Operadora desde a questão de saber se ela é substancial para outros, passando pela publicação de sua Carta do Sistema ou Carta Institucional, até a manutenção de sua exatidão. Se um problema não for corrigido dentro do prazo de resolução, o processo das cartas o encaminha a uma revisão tratada fora deste capítulo. As seções seguintes explicam cada etapa na mesma ordem.

<details>
<summary><strong><span style="color: #2563eb;">Orientação ao leitor (sem força vinculante): como ler o diagrama</span></strong></summary>

> Em termos simples: ninguém concede uma Carta do Sistema ou Carta Institucional, e ninguém precisa de permissão para se constituir. Uma Parte com Carta cuja atividade seja substancial para outros publica o que afirma ter autoridade para fazer e quem ocupa cada assento, e os titulares de seus principais cargos são verificados. Um titular reprovado é substituído, ou a causa é corrigida, e a Parte com Carta segue em frente. Se a falha ainda não estiver corrigida quando o prazo de resolução terminar, um fórum pode revisar a Parte com Carta, começando pela medida mais leve que proteja os outros. Obrigar a Parte com Carta a se reduzir abaixo da Classe L, ou dissolvê-la, só acontece se as medidas mais leves falharem. Uma Parte com Carta dissolvida não pode retornar enquanto a trava sobre ela estiver em vigor.
>
> As setas contínuas são o caminho principal. As setas pontilhadas são exceções e encaminhamentos, identificadas com a seção que os estabelece. As caixas com barras laterais duplas pertencem a outro capítulo ou ao texto de implementação incorporado. O diagrama não acrescenta nenhum dever, assento ou campo, e nenhuma etapa dele é uma concessão de permissão.

</details>

<br>

```mermaid
flowchart TB
    Q{"§3 O que você faz poderia afetar substancialmente outras pessoas?<br/>(Classe L ou superior)"}
    C["§5, §6 Publique sua Carta do Sistema ou<br/>Carta Institucional<br/><br/>Finalidade, limites, quem depende dela,<br/>quem a altera, quem ocupa cada assento"]
    H["§7 Publique a declaração sobre os titulares de cargos<br/><br/>Quem ocupa os principais cargos, quem os<br/>controla, como são recompensados"]
    K["§9 Mantenha-a fiel à realidade<br/><br/>Revise conforme o cronograma<br/>Corrija abertamente qualquer descompasso"]
    X[["Capítulo 8: certificação de alinhamento<br/><br/>Confronta o escopo com o funcionamento real<br/><br/>Fora deste capítulo"]]
    P["Classe P: uma Carta do Sistema ou<br/>Carta Institucional é voluntária<br/><br/>Publicar uma não cria nenhum dever<br/>neste capítulo<br/><br/>§4 Você não precisa da permissão de ninguém para começar"]
    D{"§7 A verificação de criação é aprovada?"}
    F["§8 Um titular é reprovado na verificação de criação<br/><br/>Corrija a falha, não a Parte com Carta:<br/>substitua o titular ou corrija a causa<br/>Um prazo curto para responder,<br/>um mais longo para resolver"]
    W{"§8 O prazo de resolução ainda está aberto?"}
    R[["Subcapítulo 12-C: revisão estrutural<br/><br/>Somente um fórum decide<br/>A medida mais leve que proteja os outros<br/><br/>Subcapítulo do Capítulo 12"]]
    E[["Subcapítulo 12-C: reduzir abaixo da Classe L ou dissolver<br/><br/>Dissolução somente como último recurso<br/>§7.5 Uma Parte com Carta dissolvida não pode<br/>retornar enquanto a trava estiver em vigor<br/><br/>Subcapítulo do Capítulo 12"]]
    Q -->|"Sim"| C
    Q -->|"Não"| P
    P -.->|"Torna-se substancial ou afirma conformidade: §3"| C
    C --> H
    H --> D
    D -->|"Sim"| K
    D -.->|"Não"| F
    F --> W
    W -.->|"Sim: resolvido, verificar de novo"| D
    W -.->|"Não: ainda sem solução: §8.7"| R
    R -.->|"Medidas mais leves falham"| E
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

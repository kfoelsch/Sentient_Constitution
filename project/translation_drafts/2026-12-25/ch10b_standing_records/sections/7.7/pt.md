<!-- locale: pt -->
<!-- source-file-sha256: 1a9d5309109de53295d682ad01188bca3edfd43fe4479a32021605f689f0066f -->
<!-- canonical-section-sha256: 4bc16aac5810869ea96b5121958120257b41f790a476d7e9f06ae9b4c271f7a1 -->
<!-- source-title: 7.7 When a System Charter or Institutional Charter Leaves a Seat Unnamed -->
<!-- source-anchor: #77-when-a-system-charter-or-institutional-charter-leaves-a-seat-unnamed -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="77-when-a-system-charter-or-institutional-charter-leaves-a-seat-unnamed"></a>

#### 7.7 Quando uma Carta do Sistema ou Institucional deixa assento sem nome

O destino do Registro sem rota nomeada depende de três perguntas em ordem. Esta seção cobre Carta que omite assento; [§7.8 Alternativa quando nenhuma Carta do Sistema ou Institucional alcança o Registro](#78-fallback-when-no-system-charter-or-institutional-charter-reaches-the-standing-record) cobre ausência de Carta aplicável.

<details>
<summary><strong><span style="color: #2563eb;">Guia do leitor (não operativo): como ler o gráfico</span></strong></summary>

> Em termos simples: órgãos nomeados pela Carta cuidam do Registro. Se omite assento, é inválida até correção e o Registro vai à Autoridade e ao Custodiante de Reserva ou a fórum. Sem Carta aplicável, decide a alocação publicada; sem ela, verificação independente ou, para trabalho informal pequeno, órgão que se apoia no Registro.
>
> Toda via termina no mesmo bloco: um órgão verifica e outro registra e guarda; [§8 Manuseio de um Registro de Status](#8-handling-a-standing-record) rege o trabalho seguinte. Setas sólidas indicam via principal, pontilhadas transferências com seção. Barras duplas indicam outro capítulo, o último extrai efeitos sem reescrever. O gráfico não adiciona deveres, assentos ou campos.

</details>

<br>

```mermaid
flowchart TB
    S(["§7.2, §7.3 Um Registro precisa<br/>de autoridade de abertura<br/>e custodiante"])
    Q1{"§7.7, §7.8<br/>Carta do Sistema ou<br/>Institucional alcança o Registro?"}
    Q2{"§7.7<br/>Todo assento exigido<br/>está nomeado e ocupado?"}
    Q3{"§7.8<br/>Há alocação<br/>publicada de assentos?"}
    G["§7.7 Assento sem nome ou vago<br/><br/>Carta inválida até correção.<br/>Autoridade de Reserva verifica e<br/>Custodiante de Reserva guarda, ou fórum<br/>sob §4.7 assume, Registro inteiro<br/>com um custodiante"]
    N["§7.2, §7.3 Titulares nomeados agem<br/><br/>Mapa de Funções os nomeia.<br/>Exclusões §7.4 a §7.6 aplicam-se"]
    L["§7.8 Alocação publicada decide<br/><br/>Verificação ou Autorização: verifica<br/>Assento de Registro: guarda<br/>Iniciador não faz nenhum"]
    I["§7.8 Sem alocação publicada também<br/><br/>Verificação independente sob §7.4<br/>ou órgão usuário sob §7.9<br/>para registros pequenos e informais"]
    X[["Capítulo Cinco §6.7<br/><br/>Fora deste arquivo<br/><br/>Registro de lacunas, prazos de resposta<br/>e retorno da custódia"]]
    E["§8 Registro inserido e guardado<br/><br/>Um órgão verifica, outro registra e guarda.<br/>Cada entrada identifica autor e autoridade.<br/>§8 rege o seguinte:<br/>entradas, contestações e correções"]
    T[["Subnúcleo 10-F — Questão 3<br/><br/>Fora deste arquivo<br/><br/>Efeitos de status derivam do<br/>Registro sem reescrevê-lo"]]
    S --> Q1
    Q1 -->|"Sim"| Q2
    Q1 -->|"Não"| Q3
    Q2 -->|"Não"| G
    Q2 -->|"Sim"| N
    Q3 -->|"Sim"| L
    Q3 -->|"Não"| I
    G -.->|"§7.7 processo de lacuna"| X
    G --> E
    N --> E
    L --> E
    I --> E
    E -.->|"§8 Todo efeito deve<br/>remeter a entrada atribuída"| T
    style S fill:#1e293b,stroke:#64748b,color:#ffffff
    style Q1 fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Q2 fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Q3 fill:#1e293b,stroke:#ea580c,color:#ffffff
    style G fill:#1e293b,stroke:#db2777,color:#ffffff
    style N fill:#1e293b,stroke:#2563eb,color:#ffffff
    style L fill:#1e293b,stroke:#2563eb,color:#ffffff
    style I fill:#1e293b,stroke:#ea580c,color:#ffffff
    style X fill:#1e293b,stroke:#9333ea,color:#ffffff
    style E fill:#1e293b,stroke:#db2777,color:#ffffff
    style T fill:#1e293b,stroke:#9333ea,color:#ffffff
```

As regras completas desses Registros sob Carta estão em [Subnúcleo 10-A §5 Assentos não nomeados em Carta do Sistema ou Institucional](subcore_10.010_standing_record_event_types_fields_custody.md#5-unnamed-seats-in-a-system-charter-or-institutional-charter). Garantias:

- **Inválida até correção:** Carta sem assento exigido ou via independente é inválida e tal mudança é vedada; [Capítulo Cinco §6.7 Lacunas no mapa de Registros de operador](core_05.000_charters.md#67-gaps-in-the-map-for-operator-standing-records) rege lacunas.
- **Ninguém preenche à parte:** Sem substituto válido, ninguém exerce a função. Registro vai à Autoridade e Custodiante de Reserva ou ao fórum sob [§4.7 Limite do fórum](#47-forum-boundary), inteiro com um custodiante.
- **Guardado na linha, sai:** Ao chegar aviso a fórum, registrador ou Autoridade de Reserva, Registro dentro da Linha de Controle Material passa ao Custodiante de Reserva com trilha completa.
- **Acesso não é autoridade:** Custodiante solicitado para assento não atribuído recusa, registra pedido e lacuna, encaminha Registro e mantém deveres de parar, registrar, preservar, avisar e encaminhar.


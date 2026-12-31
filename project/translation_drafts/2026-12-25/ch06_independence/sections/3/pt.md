<!-- locale: pt -->
<!-- source-file-sha256: 98d8ee26b96fa0925607c6109c8a1fd87e67d37e6685cd93db6e244364c81778 -->
<!-- canonical-section-sha256: 5c5bdf482880c3642b97f0cb7c99fb45a906f093f4f52214fec573c182b82634 -->
<!-- source-title: 3. Four-Seat Constitutional Requirement -->
<!-- source-anchor: #3-four-seat-constitutional-requirement -->
<!-- translation-status: AI-assisted, unreviewed -->

### 3. Requisito Constitucional de Quatro Assentos

<details>
<summary><strong><span style="color: #2563eb;">Rastreio</span></strong></summary>

- Anteriores: [§1](#1-purpose-role-and-scope); [2.050 §17.3](core_02.050_governance_incentive_application.md#173-separation-of-duties); [2.040 §16.1](core_02.040_stewardship_capacity_principles.md#161-shared-stewardship-standard).
- Posteriores: de [§4](#4-independence-conflict-and-control-lines) a [§10](#10-relationship-to-later-processes); [S6-A §6](subcore_06.010_constitutional_lanes.md#6-seat-catalog--process-role-archetypes-and-operational-boundaries) (*Catálogo de assentos — arquétipos de funções processuais e limites operacionais*).
- Ler em conjunto com [§7](#7-proportional-scaling-and-merged-hosting), para o único caminho permitido de hospedagem combinada.

</details>

<br>

*Em termos simples: todo ato materialmente vinculante tem quatro funções — solicitar ou agir, verificar, manter o registro oficial e ouvir a contestação. As funções permanecem distintas mesmo quando uma pequena organização pode colocar um par permitido em um único escritório.*

<details>
<summary><strong><span style="color: #2563eb;">Orientação ao leitor (não operativa): mapa dos quatro assentos</span></strong></summary>

> **Mapa do leitor (não operativo).** Este diagrama mostra os quatro assentos e um ciclo de vida típico de registro. Não acrescenta um quinto assento de implementação, não exige que a revisão termine antes de toda ação e não altera as regras operativas desta seção e dos §§3–6.

</details>

<br>

```mermaid
flowchart TB
    subgraph Scope["Escopo e materialidade"]
        direction LR
        A["Decisão importante<br/><br/>ou registro oficial"]
        H["Mesmas regras de separação<br/><br/>para guardiões sencientes e de IA"]
        M["Maior dano potencial, dependência<br/><br/>ou alcance exige separação mais forte"]
        A --> M
        H --> M
    end
    X["O assento iniciador não pode verificar o próprio ato;<br/><br/>o verificador também não pode manter o registro<br/>nem ouvir a contestação"]
    Map["Mapa de funções da Carta<br/><br/>atribui postos para este ato"]
    subgraph Seats["Quatro assentos centrais"]
        direction TB
        I["Assento iniciador<br/><br/>Solicitar, propor, operar,<br/>reivindicar ou iniciar o ato"]
        V["Assento de verificar ou autorizar<br/><br/>Verificar evidências e autoridade;<br/>autorizar, impor condições ou recusar"]
        E["Assento de registro<br/><br/>Inserir, versionar, preservar<br/>e publicar o registro oficial"]
        C["Assento de contestação<br/><br/>Receber e analisar uma contestação;<br/>corrigir, limitar ou encaminhar"]
        I -.->|ciclo de vida típico do registro| V
        V -.->|autorização| E
        E -.-> C
        Z["&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"]
    end
    Act["Implementar ou aplicar<br/><br/>a decisão autorizada"]
    M --> X
    X --> Map
    Map --> I
    Map --> V
    Map --> E
    Map --> C
    E -.->|escopo registrado| Act
    C -.->|resultado confirmado ou corrigido| Act
    style A fill:#1e293b,stroke:#64748b,color:#ffffff
    style H fill:#1e293b,stroke:#0f766e,color:#ffffff
    style M fill:#1e293b,stroke:#64748b,color:#ffffff
    style X fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Map fill:#1e293b,stroke:#2563eb,color:#ffffff
    style I fill:#1e293b,stroke:#64748b,color:#ffffff
    style V fill:#1e293b,stroke:#ea580c,color:#ffffff
    style E fill:#1e293b,stroke:#2563eb,color:#ffffff
    style C fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Act fill:#1e293b,stroke:#9333ea,color:#ffffff
    style Z fill:none,stroke:none
```

As setas pontilhadas dentro da caixa dos assentos mostram um ciclo de vida típico do registro. As setas para a implementação são ligações de rastreio, não uma sequência obrigatória de espera pela conclusão da revisão.

Todo ato materialmente vinculante tem quatro assentos funcionalmente distintos. O Capítulo Três fornece seus significados canônicos; esta seção estabelece as regras de alocação e incompatibilidade transversais aos processos:

1. **[Assento Iniciador](definitions/subcore_03.accountability_governance_architecture.md#defa-s32-initiating-seat)** — solicita, propõe, opera, reivindica ou de outro modo inicia o ato.
2. **[Assento de Verificar ou Autorizar](definitions/subcore_03.accountability_governance_architecture.md#defa-s39-verify-or-authorize-seat)** — verifica evidências e autoridade segundo o padrão aplicável e verifica, autoriza, recusa ou impõe condições ao ato.
3. **[Assento de Registro](definitions/subcore_03.accountability_governance_architecture.md#defa-s37-record-seat)** — insere, versiona, mantém, preserva e publica o [Registro do Ato](definitions/subcore_03.accountability_governance_architecture.md#defa-s34-materially-binding-act-record) do que foi determinado pelo Assento de Verificar ou Autorizar.
4. **[Assento de Contestação](definitions/subcore_03.accountability_governance_architecture.md#defa-s31-contest-seat)** — recebe e analisa uma contestação, ordena correções ou limites quando autorizado e encaminha qualquer questão fora de sua autoridade.

Esses assentos se aplicam igualmente a guardiões humanos e de IA. Se um sistema executa um ato, o aprova e depois usa seu próprio registro como prova, ele ocupa ao mesmo tempo os assentos iniciador, verificador e de registro. Automatizar o processo não torna a verificação independente.

As combinações a seguir são proibidas para o mesmo ato:

- o assento iniciador não deve verificar nem autorizar o próprio ato;
- o assento de verificar ou autorizar não deve ocupar o assento de registro;
- o assento de verificar ou autorizar não deve ocupar o assento de contestação; e
- O operador de um sistema não deve verificar nem autorizar um ato relativo a esse sistema, nem a autoridade de governança de uma instituição um ato relativo a essa instituição.

Capítulos posteriores ou textos de implementação incorporados podem proibir combinações adicionais para determinado processo. Eles não podem permitir uma combinação proibida aqui.

O piso funcional de quatro assentos se aplica a todas as classes. A questão escalonada por classe é se esses assentos podem ser combinados ou compartilhados por um único titular: para uma instituição ou sistema operando dentro do escopo da Classe C, recomenda-se sempre a separação plena dos quatro assentos; no escopo da Classe B, ela quase sempre deve ser exigida; e no escopo da Classe A, é sempre exigida. Quando o escopo for misto ou a classificação incerta, aplique a postura mais alta aplicável até que o registro sustente uma inferior.

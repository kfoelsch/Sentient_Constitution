<!-- locale: pt -->
<!-- source-file-sha256: 9b20f6ff0b63a0c5a7948d5ac2f5c2eabdf9ba553d1d91dcb2619d9d538be604 -->
<!-- canonical-section-sha256: 90b409206c7ecbd02e51d16c0b9e078f9cbf124fc92429573d98835f771618b5 -->
<!-- source-title: 7.1 Four-Seat Separation Map -->
<!-- source-anchor: #71-four-seat-separation-map -->
<!-- translation-status: AI-assisted, unreviewed -->
<!-- translation-tool: Claude Sonnet, 2027-01-01; checked against the English by a separate Claude Sonnet pass -->

#### 7.1 Mapa da separação em quatro assentos

Cada **Ato substancialmente vinculante** deve observar as seguintes salvaguardas em relação ao próprio ato:

- O assento de iniciação não deve verificar nem autorizar o seu próprio ato.
- O assento de verificação ou autorização não deve ter a guarda do registro oficial do ato.
- O assento de verificação ou autorização não deve revisar uma contestação ao ato.
- Os assentos de verificação ou autorização e de revisão de contestações devem estar fora da [Linha de Controle Substancial](z_subcore_definitions/subcore_03.accountability_governance_architecture.md#defa-s48-material-control-line) do assento de iniciação.

<details>
<summary><strong><span style="color: #2563eb;">Orientação ao leitor (sem força vinculante): mapa da separação em quatro assentos</span></strong></summary>

> Este mapa mostra as quatro funções e o percurso típico de um ato e do seu Registro de Ato. Não acrescenta um quinto assento, não prescreve uma sequência universal nem altera as regras do Capítulo 6 sobre independência, acumulação proporcional de assentos, ação de emergência ou encaminhamento de contestações.

</details>

<br>

```mermaid
flowchart TB
    I["Assento de iniciação<br/><br/>Solicita, propõe, opera,<br/>reivindica ou começa o ato"]
    V["Assento de verificação ou autorização<br/><br/>Examina provas e autoridade;<br/>verifica, autoriza, recusa ou impõe condições"]
    R["Assento de guarda do registro oficial<br/><br/>Inscreve, emenda, conserva<br/>e publica o Registro de Ato"]
    C["Assento de revisão de contestações<br/><br/>Recebe e revisa contestações;<br/>corrige, limita ou encaminha"]
    I -->|ato ou pedido| V
    V -->|determinação| R
    R -->|registro oficial serve de base| C
    C -->|resultado da revisão| R
    style I fill:#1e293b,stroke:#64748b,color:#ffffff
    style V fill:#1e293b,stroke:#ea580c,color:#ffffff
    style R fill:#1e293b,stroke:#2563eb,color:#ffffff
    style C fill:#1e293b,stroke:#9333ea,color:#ffffff
```

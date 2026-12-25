<!-- locale: pt -->
<!-- source-file-sha256: 219761e9eb86bd6e2fc867cff1ff771e3ab96fae22217383aff1b28ce62b6edc -->
<!-- canonical-section-sha256: aa86da9bf62a8f3d47683d0ebaa5b4a9983b9feaa93ed3b751b1796ebf3b701c -->
<!-- source-title: 3. Certification Sequence -->
<!-- source-anchor: #3-certification-sequence -->
<!-- translation-status: AI-assisted, unreviewed -->

### 3. Sequência de certificação

```mermaid
flowchart TB
  subgraph Sys["Sistema e operador"]
    direction TB
    S1["1. Classificar o sistema<br/>e apresentar evidências"]
    S2["2. Avaliar o risco e<br/>planejar salvaguardas"]
    S3["3. Concluir o aviso e os<br/>requisitos prévios à operação"]
    S4["4. Operar, monitorar<br/>e responder a incidentes"]
  end
  subgraph Con["Fóruns constitucionais e supervisão"]
    direction TB
    C1["A. Verificar a classe e a<br/>avaliação independente de risco"]
    C2["B. Avaliar domínios e<br/>verificar a divulgação de risco"]
    C3["C. Revisão independente do fórum<br/>e objeções das partes interessadas"]
    C4["D. Emitir a decisão e as<br/>condições de certificação"]
    C5["E. Verificar pré-requisitos e<br/>publicar o Registro de Certificação"]
    C6["F. Ouvir contestações,<br/>recertificar ou reabrir"]
    C4 ~~~ C5
    C5 ~~~ C6
  end
  ST[["Capítulo Dez: Registros de Posição<br/>(somente entradas verificadas)"]]

  S1 --> S2 --> C1 --> C2 --> C3 --> C4
  C4 -->|Certificado| S3 --> C5 --> S4 --> C6
  C4 -.->|Não certificado:<br/>suspender a operação e corrigir| S2
  C6 -.->|Recertificar ou reabrir| S2
  C5 -.->|Somente entradas verificadas| ST
```

A decisão pode ser de certificação plena, provisória ou de não certificação, conforme os padrões aplicáveis. As condições de certificação exigidas antes da entrada em operação devem ser cumpridas e verificadas de forma independente. O procedimento do fórum, os resultados e as regras de entrada em operação constam do [Subnúcleo 8-D](subcore_08.040_system_alignment_certification_forum_process_outcomes.md).

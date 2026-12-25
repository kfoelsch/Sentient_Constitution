<!-- locale: pt -->
<!-- source-file-sha256: a1e5d1a05fabfae5fdc56269311fa717c3824172ff372c2aafcfb59f567d37bf -->
<!-- canonical-section-sha256: 5bc642826b7f37e2f75b90d093de0661300729add970d05fc1e643fe15b9a70c -->
<!-- source-title: 3. Certification Sequence -->
<!-- source-anchor: #3-certification-sequence -->
<!-- translation-status: AI-assisted, unreviewed -->

### 3. Sequência de certificação

```mermaid
flowchart TB
  subgraph Inst["Instituição (pode se constituir e operar sem certificação)"]
    direction TB
    I1["1. Classificar a instituição<br/>e listar seus sistemas"]
    I2["2. Avaliar o risco e<br/>planejar salvaguardas"]
    I3["3. Operar dentro dos limites certificados<br/>e informar mudanças materiais"]
  end
  subgraph Con["Fóruns constitucionais e supervisão"]
    direction TB
    C1["A. Verificar a classe e<br/>a avaliação independente de risco"]
    C2["B. Avaliar os requisitos e<br/>verificar a divulgação de risco"]
    C3["C. Revisão independente do fórum<br/>e objeções das partes interessadas"]
    C4["D. Registrar o resultado e publicar<br/>o Registro de Certificação Institucional"]
    C5["E. Revisar a nova autoridade<br/>ou mudanças materiais"]
    C6["F. Reabrir a certificação do sistema<br/>afetado quando necessário"]
    C4 ~~~ C5
  end

  I1 --> I2 --> C1 --> C2 --> C3 --> C4
  C4 -->|Escopo certificado| I3 --> C5 --> C6
  C4 -.->|Não certificado:<br/>corrigir e reapresentar| I2
  C6 -.->|Reabrir a revisão| I2
```

O status da instituição, o escopo de qualquer autoridade certificada e a interação com a certificação de sistemas seguem as regras específicas de resultados. Este capítulo não torna a certificação institucional uma condição prévia para a constituição ou a continuidade da operação.

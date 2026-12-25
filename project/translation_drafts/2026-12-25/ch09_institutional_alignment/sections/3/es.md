<!-- locale: es -->
<!-- source-file-sha256: a1e5d1a05fabfae5fdc56269311fa717c3824172ff372c2aafcfb59f567d37bf -->
<!-- canonical-section-sha256: 5bc642826b7f37e2f75b90d093de0661300729add970d05fc1e643fe15b9a70c -->
<!-- source-title: 3. Certification Sequence -->
<!-- source-anchor: #3-certification-sequence -->
<!-- translation-status: AI-assisted, unreviewed -->

### 3. Secuencia de certificación

```mermaid
flowchart TB
  subgraph Inst["Institución (puede constituirse y operar sin certificación)"]
    direction TB
    I1["1. Clasificar la institución<br/>y enumerar sus sistemas"]
    I2["2. Evaluar el riesgo y<br/>planificar salvaguardas"]
    I3["3. Operar dentro de los límites certificados<br/>e informar de cambios materiales"]
  end
  subgraph Con["Foros constitucionales y supervisión"]
    direction TB
    C1["A. Verificar la clase y<br/>la evaluación independiente del riesgo"]
    C2["B. Evaluar los requisitos y<br/>verificar la divulgación del riesgo"]
    C3["C. Revisión independiente del foro<br/>y objeciones de las partes interesadas"]
    C4["D. Registrar el resultado y publicar<br/>el Registro de Certificación Institucional"]
    C5["E. Revisar la nueva autoridad<br/>o los cambios materiales"]
    C6["F. Reabrir la certificación del sistema<br/>afectado cuando sea necesario"]
    C4 ~~~ C5
  end

  I1 --> I2 --> C1 --> C2 --> C3 --> C4
  C4 -->|Alcance certificado| I3 --> C5 --> C6
  C4 -.->|Sin certificar:<br/>corregir y volver a presentar| I2
  C6 -.->|Reabrir la revisión| I2
```

El estado de la institución, el alcance de toda autoridad certificada y la interacción con la certificación de sistemas siguen las reglas específicas de resultados. Este capítulo no exige la certificación institucional como condición previa para constituirse o seguir operando.

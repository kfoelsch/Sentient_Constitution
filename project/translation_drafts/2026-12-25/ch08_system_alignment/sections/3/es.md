<!-- locale: es -->
<!-- source-file-sha256: 219761e9eb86bd6e2fc867cff1ff771e3ab96fae22217383aff1b28ce62b6edc -->
<!-- canonical-section-sha256: aa86da9bf62a8f3d47683d0ebaa5b4a9983b9feaa93ed3b751b1796ebf3b701c -->
<!-- source-title: 3. Certification Sequence -->
<!-- source-anchor: #3-certification-sequence -->
<!-- translation-status: AI-assisted, unreviewed -->

### 3. Secuencia de certificación

```mermaid
flowchart TB
  subgraph Sys["Sistema y operador"]
    direction TB
    S1["1. Clasificar el sistema<br/>y presentar pruebas"]
    S2["2. Evaluar el riesgo y<br/>planificar salvaguardias"]
    S3["3. Completar el aviso y los<br/>requisitos previos a la puesta en servicio"]
    S4["4. Operar, supervisar<br/>y responder a incidentes"]
  end
  subgraph Con["Foros constitucionales y supervisión"]
    direction TB
    C1["A. Verificar la clase y la<br/>evaluación independiente del riesgo"]
    C2["B. Evaluar ámbitos y<br/>verificar la divulgación del riesgo"]
    C3["C. Revisión independiente del foro<br/>y objeciones de interesados"]
    C4["D. Emitir la resolución y las<br/>condiciones de certificación"]
    C5["E. Verificar requisitos previos y<br/>publicar el Registro de Certificación"]
    C6["F. Oír impugnaciones,<br/>recertificar o reabrir"]
    C4 ~~~ C5
    C5 ~~~ C6
  end
  ST[["Capítulo Diez: Registros de Posición<br/>(solo entradas verificadas)"]]

  S1 --> S2 --> C1 --> C2 --> C3 --> C4
  C4 -->|Certificado| S3 --> C5 --> S4 --> C6
  C4 -.->|No certificado:<br/>detener la puesta en servicio y corregir| S2
  C6 -.->|Recertificar o reabrir| S2
  C5 -.->|Solo entradas verificadas| ST
```

La resolución puede ser de certificación plena, provisional o de no certificación según las normas aplicables. Las condiciones de certificación exigidas antes de la puesta en servicio deben cumplirse y verificarse independientemente. El procedimiento del foro, los resultados y las reglas de puesta en servicio figuran en [Subnúcleo 8-D](subcore_08.040_system_alignment_certification_forum_process_outcomes.md).

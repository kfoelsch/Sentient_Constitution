<!-- locale: es -->
<!-- source-file-sha256: 9b20f6ff0b63a0c5a7948d5ac2f5c2eabdf9ba553d1d91dcb2619d9d538be604 -->
<!-- canonical-section-sha256: 90b409206c7ecbd02e51d16c0b9e078f9cbf124fc92429573d98835f771618b5 -->
<!-- source-title: 7.1 Four-Seat Separation Map -->
<!-- source-anchor: #71-four-seat-separation-map -->
<!-- translation-status: AI-assisted, unreviewed -->
<!-- translation-tool: Claude Sonnet, 2027-01-01; checked against the English by a separate Claude Sonnet pass -->

#### 7.1 Mapa de separación en cuatro puestos

En cada **Acto sustancialmente vinculante** deben observarse estas salvaguardias dentro del mismo acto:

- El puesto de iniciación no debe verificar ni autorizar su propio acto.
- El puesto de verificación o autorización no debe conservar el registro oficial del acto.
- El puesto de verificación o autorización no debe revisar una impugnación del acto.
- Los puestos de verificación o autorización y de revisión de impugnaciones deben estar fuera de la [Línea de Control Sustancial](z_subcore_definitions/subcore_03.accountability_governance_architecture.md#defa-s48-material-control-line) del puesto de iniciación.

<details>
<summary><strong><span style="color: #2563eb;">Orientación para el lector (no vinculante): mapa de separación en cuatro puestos</span></strong></summary>

> Este mapa muestra las cuatro funciones y el recorrido típico de un acto y de su Registro del Acto. No añade un quinto puesto, no prescribe una secuencia universal ni altera las normas del capítulo 6 sobre independencia, acumulación proporcionada de puestos, actuación de emergencia o asignación de las impugnaciones.

</details>

<br>

```mermaid
flowchart TB
    I["Puesto de iniciación<br/><br/>Solicita, propone, opera,<br/>reclama o comienza el acto"]
    V["Puesto de verificación o autorización<br/><br/>Comprueba las pruebas y la autoridad;<br/>verifica, autoriza, rechaza o pone condiciones"]
    R["Puesto de conservación del registro oficial<br/><br/>Inscribe, enmienda, preserva<br/>y publica el Registro del Acto"]
    C["Puesto de revisión de impugnaciones<br/><br/>Recibe y revisa impugnaciones;<br/>corrige, limita o remite"]
    I -->|acto o solicitud| V
    V -->|decisión| R
    R -->|el registro oficial respalda| C
    C -->|resultado de la revisión| R
    style I fill:#1e293b,stroke:#64748b,color:#ffffff
    style V fill:#1e293b,stroke:#ea580c,color:#ffffff
    style R fill:#1e293b,stroke:#2563eb,color:#ffffff
    style C fill:#1e293b,stroke:#9333ea,color:#ffffff
```

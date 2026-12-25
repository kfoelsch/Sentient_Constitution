<!-- locale: es -->
<!-- source-file-sha256: 12b5f535466e3c1c5e2ebf2af9154889d3d47c89cfde218fdb504301e8c1000c -->
<!-- canonical-section-sha256: 437eade4d508ba33838b3a5709c04d491f139b8c40673647d874a98662d6afa0 -->
<!-- source-title: 3.7 The Process at a Glance -->
<!-- source-anchor: #37-the-process-at-a-glance -->
<!-- translation-status: AI-assisted, unreviewed -->

#### 3.7 El proceso de un vistazo

El diagrama sigue a una Parte operadora desde la pregunta de si afecta materialmente a otras personas hasta que publica su Carta de Sistema o Carta Institucional y la mantiene actualizada. Si un problema no se corrige dentro del plazo de resolución, el proceso de constitución de la carta lo remite a una revisión regulada fuera de este capítulo. Las secciones siguientes explican cada paso en el mismo orden.

<details>
<summary><strong><span style="color: #2563eb;">Orientación para quien lee (no operativa): cómo leer el diagrama</span></strong></summary>

> En términos sencillos: nadie concede una Carta de Sistema o una Carta Institucional, y nadie necesita permiso para constituirse. Una Parte constituida cuya actividad afecta materialmente a otras personas publica qué autoridad afirma tener y quién ocupa cada puesto; también se comprueba a quienes ocupan sus cargos clave. Si alguien no supera la comprobación, se le reemplaza o se corrige la causa, y la Parte constituida continúa. Si el problema sigue sin resolverse al vencer el plazo de resolución, un foro puede revisar a la Parte constituida, comenzando por la medida menos intensa que proteja a las demás personas. Reducir la Parte constituida por debajo de la Clase L o disolverla solo se plantea si fracasan las medidas menos intensas. Una Parte constituida disuelta no puede volver mientras siga vigente el bloqueo correspondiente.
>
> Las flechas continuas muestran la ruta principal. Las discontinuas muestran excepciones y derivaciones, e indican la sección que las establece. Los recuadros con doble borde lateral pertenecen a otro capítulo o al texto de implementación incorporado. El diagrama no añade deberes, puestos ni campos, y ninguno de sus pasos concede permiso.

</details>

<br>

```mermaid
flowchart TB
    Q{"§3 ¿Lo que haces podría afectar materialmente a otras personas?<br/>(Clase L o superior)"}
    C["§5, §6 Publicar la Carta de Sistema o<br/>la Carta Institucional<br/><br/>Propósito, límites, quién depende de ella,<br/>quién la modifica y quién ocupa cada puesto"]
    H["§7 Publicar la declaración sobre quienes ocupan cargos<br/><br/>Quién ocupa los cargos clave, quién los controla<br/>y cómo se les recompensa"]
    K["§9 Mantenerla fiel a la realidad<br/><br/>Revisar según el calendario<br/>Corregir abiertamente cualquier desajuste"]
    X[["Capítulo Ocho — Certificación de alineación<br/><br/>Contrasta el alcance con la operación real<br/><br/>Fuera de este capítulo"]]
    P["Clase P: la Carta de Sistema o<br/>la Carta Institucional es opcional<br/><br/>Publicarla no crea deberes<br/>conforme a este capítulo<br/><br/>§4 No necesitas permiso para empezar"]
    D{"§7 ¿Se supera la comprobación de formación?"}
    F["§8 Alguien no supera la comprobación de formación<br/><br/>Corregir el problema, no la Parte constituida:<br/>reemplazar a la persona titular o corregir la causa<br/>Plazo breve para responder,<br/>más amplio para resolver"]
    W{"§8 ¿Sigue abierto el plazo de resolución?"}
    R[["Subcore 12-C — Revisión estructural<br/><br/>Solo decide un foro<br/>La medida más leve que proteja a otros<br/><br/>Subcore del capítulo doce"]]
    E[["Subcore 12-C — Reducir por debajo de Clase L o disolver<br/><br/>Disolución solo como último recurso<br/>§8.5 Una Parte disuelta no puede volver mientras rija el bloqueo<br/><br/>Subcore del capítulo doce"]]
    Q -->|"Sí"| C
    Q -->|"No"| P
    P -.->|"Se vuelve material o afirma cumplir — §3"| C
    C --> H
    H --> D
    D -->|"Sí"| K
    D -.->|"No"| F
    F --> W
    W -.->|"Sí: se resolvió, volver a comprobar"| D
    W -.->|"No: sigue sin resolverse — §8.7"| R
    R -.->|"Fracasan las medidas menos intensas"| E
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

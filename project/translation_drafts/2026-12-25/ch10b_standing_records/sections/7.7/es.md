<!-- locale: es -->
<!-- source-file-sha256: 1a9d5309109de53295d682ad01188bca3edfd43fe4479a32021605f689f0066f -->
<!-- canonical-section-sha256: 4bc16aac5810869ea96b5121958120257b41f790a476d7e9f06ae9b4c271f7a1 -->
<!-- source-title: 7.7 When a System Charter or Institutional Charter Leaves a Seat Unnamed -->
<!-- source-anchor: #77-when-a-system-charter-or-institutional-charter-leaves-a-seat-unnamed -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="77-when-a-system-charter-or-institutional-charter-leaves-a-seat-unnamed"></a>

#### 7.7 Cuando una Carta del Sistema o Institucional no nombra un puesto

El destino del Registro sin ruta nombrada depende de tres preguntas que el gráfico toma en orden. Esta sección cubre una Carta que omite un puesto; [§7.8 Alternativa cuando ninguna Carta del Sistema o Institucional abarca el Registro](#78-fallback-when-no-system-charter-or-institutional-charter-reaches-the-standing-record) cubre el caso sin Carta aplicable.

<details>
<summary><strong><span style="color: #2563eb;">Guía del lector (no operativa): cómo leer el gráfico</span></strong></summary>

> En términos sencillos: las oficinas nombradas por la Carta gestionan el Registro. Si deja un puesto sin nombrar, es inválida hasta corregirse y el Registro va a la Autoridad y al Custodio de Respaldo, o a un foro. Si ninguna Carta lo abarca, decide la asignación publicada de puestos de la institución; sin ella va a verificación independiente o, para trabajo informal y pequeño, al órgano que se apoya en él.
>
> Toda ruta termina en la misma caja: una oficina verifica hechos y otra registra y custodia; [§8 Manejo de un Registro de Posición](#8-handling-a-standing-record) rige el trabajo posterior. Flechas sólidas indican ruta principal, punteadas las transferencias con su sección. Las cajas de barras dobles pertenecen a otro capítulo; la última deriva efectos sin reescribir el Registro. El gráfico no añade deberes, puestos ni campos.

</details>

<br>

```mermaid
flowchart TB
    S(["§7.2, §7.3 Un Registro necesita<br/>autoridad de apertura<br/>y custodio"])
    Q1{"§7.7, §7.8<br/>¿Una Carta del Sistema o<br/>Institucional abarca el Registro?"}
    Q2{"§7.7<br/>¿Todo puesto requerido<br/>está nombrado y ocupado?"}
    Q3{"§7.8<br/>¿Hay asignación<br/>publicada de puestos?"}
    G["§7.7 Puesto sin nombre o vacante<br/><br/>Carta inválida hasta corregirse.<br/>Autoridad de Respaldo verifica y el<br/>Custodio de Respaldo guarda, o un foro<br/>según §4.7 lo toma; el Registro queda<br/>íntegro con un custodio"]
    N["§7.2, §7.3 Actúan titulares nombrados<br/><br/>Los nombra el Mapa de Funciones.<br/>Rigen exclusiones §7.4 a §7.6"]
    L["§7.8 Decide asignación publicada<br/><br/>Verificación o Autorización: verifica<br/>Puesto de Registro: custodia<br/>Iniciador no hace ninguna"]
    I["§7.8 Tampoco hay asignación publicada<br/><br/>Verificación independiente según §7.4<br/>o órgano que se apoya en él según §7.9<br/>para registros pequeños e informales"]
    X[["Capítulo Cinco §6.7<br/><br/>Fuera de este archivo<br/><br/>Registro de lagunas, plazos de respuesta<br/>y retorno de custodia"]]
    E["§8 Registro inscrito y custodiado<br/><br/>Una oficina verifica y otra registra y custodia.<br/>Toda entrada identifica autor y autoridad.<br/>§8 rige lo siguiente:<br/>entradas, impugnaciones y correcciones"]
    T[["Subnúcleo 10-F — Pregunta 3<br/><br/>Fuera de este archivo<br/><br/>Los efectos de posición derivan del<br/>Registro y nunca lo reescriben"]]
    S --> Q1
    Q1 -->|"Sí"| Q2
    Q1 -->|"No"| Q3
    Q2 -->|"No"| G
    Q2 -->|"Sí"| N
    Q3 -->|"Sí"| L
    Q3 -->|"No"| I
    G -.->|"§7.7 proceso de laguna"| X
    G --> E
    N --> E
    L --> E
    I --> E
    E -.->|"§8 Todo efecto debe<br/>remitirse a una entrada atribuida"| T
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

Las reglas para estos Registros bajo Carta figuran completas en [Subnúcleo 10-A §5 Puestos sin nombrar en Carta del Sistema o Institucional](subcore_10.010_standing_record_event_types_fields_custody.md#5-unnamed-seats-in-a-system-charter-or-institutional-charter). Sus garantías son:

- **Inválida hasta corregirse:** Una Carta que omite un puesto requerido o ruta independiente es inválida y no se permite ese cambio; [Capítulo Cinco §6.7 Lagunas en el mapa de Registros de operador](core_05.000_charters.md#67-gaps-in-the-map-for-operator-standing-records) rige las lagunas.
- **Nadie ocupa el puesto por su cuenta:** Si falta reemplazo válido, nadie ejerce la función. El Registro va a la Autoridad y Custodio de Respaldo o a un foro según [§4.7 Límite de foro](#47-forum-boundary), y cada Registro sigue íntegro con un custodio.
- **Si está dentro de la línea, sale:** Al llegar el aviso a un foro, registrador o Autoridad de Respaldo, el Registro custodiado dentro de la Línea de Control Material pasa al Custodio de Respaldo con toda su pista.
- **Acceso no es autoridad:** Un custodio requerido para un puesto no asignado lo rechaza, registra solicitud y laguna, remite el Registro y mantiene deberes de detener, registrar, preservar, avisar y elevar.

